"""Disabled local OCR provider.

This deployment uses Gemini Cloud OCR to avoid loading
memory-intensive local OCR models on Render Free.
"""

from __future__ import annotations

from backend.ocr.providers.base import OCRProvider, OCRSegment, RawOCRResult


class LocalProvider(OCRProvider):
    name = "local"

    def __init__(self) -> None:
        raise RuntimeError(
            "Local OCR is disabled in this deployment. "
            "Please configure GEMINI_API_KEY and OCR_PROVIDER=gemini."
        )

    def extract(self, image_path: str) -> RawOCRResult:
        raise RuntimeError(
            "Local OCR is disabled. Use Gemini Cloud OCR instead."
        )