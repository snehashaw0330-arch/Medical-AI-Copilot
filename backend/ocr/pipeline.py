"""Orchestrates the prescription OCR pipeline.

preprocess -> recognize -> medicine intelligence -> field extraction ->
structured parsing -> confidence + needs-review flags.
"""

from __future__ import annotations

import logging
import re

from backend.config import settings
from backend.ocr import field_extraction as fe
from backend.ocr import parser as rx_parser
from backend.ocr.engines.ensemble import run_ensemble
from backend.ocr.line_filter import is_medicine_line
from backend.ocr.medicine_intelligence import get_index
from backend.ocr.preprocess import prepare_for_deep_model
from backend.ocr.providers.base import OCRSegment, RawOCRResult
from backend.ocr.providers.factory import get_provider, resolve_provider_name
from backend.ocr.schemas import (
    ExtractedMedicine,
    MedicineCandidate,
    MedicineDetails,
    PrescriptionFields,
    PrescriptionResult,
)

logger = logging.getLogger("ocr.pipeline")

_FORM_WORD_RE = re.compile(
    r"\b(tab|tabs|tablet|tablets|cap|caps|capsule|capsules|syrup|susp|suspension|"
    r"drop|drops|cream|gel|ointment|lotion|inj|injection|solution|spray|inhaler|"
    r"sachet|powder|patch|suppository|eye drops|nasal drops)\b",
    re.IGNORECASE,
)

_SEX_NORMALISE = {
    "m": "Male",
    "male": "Male",
    "f": "Female",
    "female": "Female",
}

_PROSE_FIELDS = frozenset({
    "diagnosis",
    "advice",
    "follow_up",
    "investigations",
})

_MAX_IDENTITY = 200
_MAX_PROSE = 1000


def _merge_vlm_fields(fields: PrescriptionFields, raw: RawOCRResult) -> None:
    patient = raw.patient

    if patient.get("name"):
        fields.patient = patient["name"]

    if patient.get("age"):
        fields.age = patient["age"]

    sex = (patient.get("sex") or "").strip().lower()

    if sex in _SEX_NORMALISE:
        fields.gender = _SEX_NORMALISE[sex]

    if patient.get("weight"):
        m = re.search(r"\d{1,3}(?:\.\d+)?", patient["weight"])
        if m:
            fields.vitals["weight"] = f"{m.group(0)} kg"

    for key, value in raw.visit.items():
        if not value or not hasattr(fields, key):
            continue

        limit = _MAX_PROSE if key in _PROSE_FIELDS else _MAX_IDENTITY
        setattr(fields, key, value[:limit].strip())


def _row_confidence(match_score: float, seg_conf: float | None) -> float:
    dict_conf = match_score / 100.0

    if seg_conf is None:
        return round(dict_conf, 3)

    return round(0.7 * dict_conf + 0.3 * seg_conf, 3)


def _process_segment(
    seg: OCRSegment,
) -> tuple[ExtractedMedicine | None, str]:

    index = get_index()
    query = (seg.medicine_hint or seg.text).strip()

    ok, reason = is_medicine_line(query, seg.confidence)

    if not ok:
        logger.debug(
            "Skipping non-medicine line %r (%s)",
            query[:60],
            reason,
        )
        return None, reason

    matches = index.search(query, limit=3)

    candidates = [
        MedicineCandidate(name=m.name, score=m.score)
        for m in matches
    ]

    best = matches[0] if matches else None

    parsed = fe.extract_fields(seg.text)

    dosage = seg.dosage_hint or parsed["dosage"]
    freq_raw = seg.frequency_hint or parsed["frequency"]

    _, freq_expanded = fe.extract_frequency(freq_raw or "")
    freq_expanded = freq_expanded or parsed["frequency_expanded"]

    duration = seg.duration_hint or parsed["duration"]

    match_score = best.score if best else 0.0
    confidence = _row_confidence(match_score, seg.confidence)

    has_structure = bool(
        dosage
        or freq_raw
        or duration
        or _FORM_WORD_RE.search(seg.text)
    )

    confirmed = bool(best) and (
        best.confirm >= settings.MEDICINE_CONFIRM_STRONG
        or (
            best.confirm >= settings.MEDICINE_CONFIRM_THRESHOLD
            and has_structure
        )
    )

    needs_review = (
        match_score < settings.MEDICINE_MATCH_THRESHOLD
        or not confirmed
    )

    details = None
    name = None

    if best and not needs_review:
        name = best.name
        details = MedicineDetails(**index.details(best.name))

    return ExtractedMedicine(
        raw_text=seg.text,
        name=name,
        candidates=candidates,
        dosage=dosage or None,
        frequency=freq_raw or None,
        frequency_expanded=freq_expanded or None,
        duration=duration or None,
        confidence=confidence,
        needs_review=needs_review,
        details=details,
    ), ""


def _recognize(image_path: str, provider_name: str | None):
    """
    Cloud OCR is used without silently falling back to heavy local models.

    Local ensemble runs only when local OCR is explicitly selected.
    """

    resolved = resolve_provider_name(provider_name)

    # Cloud OCR: Gemini / OpenAI / Google Vision
    if resolved in {"gemini", "openai", "google_vision"}:

        provider = get_provider(provider_name)

        # Prevent factory fallback from silently loading local OCR.
        if provider.name != resolved:
            raise RuntimeError(
                f"Requested {resolved}, but provider initialized as "
                f"{provider.name}. Check API key and provider configuration."
            )

        # Cloud failure is reported instead of loading heavy local models.
        return provider.extract(image_path), {}, provider.name

    # Local OCR: only when explicitly selected.
    logger.info("Using local OCR ensemble.")

    index = get_index()
    best, table = run_ensemble(image_path, index)

    raw = RawOCRResult(
        provider=f"ensemble:{best.engine}",
        full_text=best.text,
        segments=[
            OCRSegment(
                text=line.text,
                confidence=line.confidence,
            )
            for line in best.lines
        ],
    )

    return raw, table, best.engine


def _preprocess_and_recognize(
    image_path: str,
    provider_name: str | None,
    preprocess: bool,
):
    processed = (
        prepare_for_deep_model(image_path, settings.UPLOAD_DIR)
        if preprocess and settings.ENABLE_PREPROCESSING
        else image_path
    )

    return _recognize(processed, provider_name)


def extract_raw_text(
    image_path: str,
    provider_name: str | None = None,
    preprocess: bool = True,
) -> tuple[str, dict, str]:

    raw, engine_table, best_engine = _preprocess_and_recognize(
        image_path,
        provider_name,
        preprocess,
    )

    return raw.full_text, engine_table, best_engine


def run_pipeline(
    image_path: str,
    provider_name: str | None = None,
    preprocess: bool = True,
) -> PrescriptionResult:

    # 1. Preprocessing and OCR recognition.
    raw, engine_table, best_engine = _preprocess_and_recognize(
        image_path,
        provider_name,
        preprocess,
    )

    # 2. Medicine intelligence and field extraction.
    medicines: list[ExtractedMedicine] = []

    unreadable = 0
    non_medicine = 0

    for seg in raw.segments:

        item, skip_reason = _process_segment(seg)

        if item is not None:
            medicines.append(item)

        elif skip_reason.startswith("OCR confidence"):
            unreadable += 1

        else:
            non_medicine += 1

    # 3. Remove duplicate medicines.
    deduped: dict[str, ExtractedMedicine] = {}
    passthrough: list[ExtractedMedicine] = []

    for medicine in medicines:

        if medicine.name:

            if (
                medicine.name not in deduped
                or medicine.confidence
                > deduped[medicine.name].confidence
            ):
                deduped[medicine.name] = medicine

        else:
            passthrough.append(medicine)

    final = list(deduped.values()) + passthrough

    # 4. Structured prescription fields.
    fields = PrescriptionFields(
        **rx_parser.parse_fields(raw.full_text)
    )

    _merge_vlm_fields(fields, raw)

    # 5. Confidence and warnings.
    confident = [
        medicine
        for medicine in final
        if not medicine.needs_review
    ]

    overall = (
        round(
            sum(m.confidence for m in confident) / len(confident),
            3,
        )
        if confident
        else 0.0
    )

    warnings: list[str] = []

    if not final:
        warnings.append(
            "No medicines could be read. Try a clearer photo."
        )

    if overall and overall < settings.MIN_CONFIDENCE:
        warnings.append(
            "Low overall confidence — please verify every item manually."
        )

    review_count = sum(
        1 for medicine in final if medicine.needs_review
    )

    if review_count:
        warnings.append(
            f"{review_count} item(s) need manual verification."
        )

    if unreadable:
        warnings.append(
            f"{unreadable} line(s) were too unclear to read and were "
            "excluded — check the prescription for items missing "
            "from this list."
        )

    if non_medicine:
        logger.debug(
            "Skipped %d non-medicine line(s)",
            non_medicine,
        )

    # 6. Final result.
    return PrescriptionResult(
        provider=raw.provider,
        medicines=final,
        fields=fields,
        doctor_notes=raw.notes,
        raw_text=raw.full_text,
        overall_confidence=overall,
        warnings=warnings,
        engines=engine_table,
        best_engine=best_engine,
    )