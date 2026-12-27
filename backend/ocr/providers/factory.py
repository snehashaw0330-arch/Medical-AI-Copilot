"""Provider factory: select and cache the configured OCR provider.

Cloud provider failures are reported instead of silently loading
memory-intensive local OCR models.
"""

from __future__ import annotations

from functools import lru_cache

from backend.config import settings
from backend.ocr.providers.base import OCRProvider


CLOUD_PROVIDERS = {"gemini", "openai", "google_vision"}


def _gemini_usable() -> bool:
    if not settings.GEMINI_API_KEY:
        return False

    try:
        import google.genai  # noqa: F401
        return True
    except Exception:
        return False


def resolve_provider_name(requested: str | None = None) -> str:
    name = (requested or settings.OCR_PROVIDER or "auto").lower()

    if name == "auto":
        if _gemini_usable():
            return "gemini"
        raise RuntimeError(
            "Gemini is not configured. Check GEMINI_API_KEY and "
            "google-genai installation. Set OCR_PROVIDER=local "
            "only if you intentionally want local OCR."
        )

    return name


def _build(name: str) -> OCRProvider:

    if name == "gemini":
        from backend.ocr.providers.gemini_provider import GeminiProvider
        return GeminiProvider()

    if name == "openai":
        from backend.ocr.providers.openai_provider import OpenAIProvider
        return OpenAIProvider()

    if name == "google_vision":
        from backend.ocr.providers.google_vision_provider import GoogleVisionProvider
        return GoogleVisionProvider()

    if name == "local":
        from backend.ocr.providers.local_provider import LocalProvider
        return LocalProvider()

    raise ValueError(
        f"Unknown OCR provider '{name}'. "
        "Use one of: auto, gemini, openai, google_vision, local."
    )


@lru_cache(maxsize=8)
def get_provider(name: str | None = None) -> OCRProvider:
    """Return the requested provider without automatic local fallback."""

    resolved = resolve_provider_name(name)

    return _build(resolved)