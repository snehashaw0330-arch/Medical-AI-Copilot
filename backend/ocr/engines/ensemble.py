"""Local OCR ensemble disabled for lightweight Gemini deployment."""

from __future__ import annotations


def get_engines():
    """Local OCR engines are disabled."""
    return []


def available_engine_names() -> list[str]:
    """No local OCR engines are enabled."""
    return []


def run_ensemble(image_path: str, index):
    """Prevent accidental loading of heavy local OCR models."""
    raise RuntimeError(
        "Local OCR ensemble is disabled. "
        "Please configure OCR_PROVIDER=gemini and GEMINI_API_KEY."
    )