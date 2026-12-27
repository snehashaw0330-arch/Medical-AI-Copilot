"""Lightweight image preprocessing for Gemini Cloud OCR.

Heavy OpenCV operations are disabled to reduce Render memory usage.
Gemini receives the original prescription image directly.
"""

from __future__ import annotations


def prepare_for_deep_model(image_path: str, out_dir: str) -> str:
    """Pass the original image directly to Gemini."""
    return image_path


def prepare_for_classic(image_path: str, out_dir: str) -> str:
    """Local classic OCR is disabled."""
    return image_path