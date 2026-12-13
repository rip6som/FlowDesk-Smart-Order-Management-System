"""Load the dark theme stylesheet that ships with the app."""

from __future__ import annotations

from pathlib import Path

STYLESHEET_PATH = Path(__file__).resolve().parent / "styles" / "theme.qss"


def load_stylesheet() -> str:
    """Read theme.qss. Raise FileNotFoundError if the file was not packaged."""
    if not STYLESHEET_PATH.is_file():
        raise FileNotFoundError(f"Theme stylesheet was not found: {STYLESHEET_PATH}")
    return STYLESHEET_PATH.read_text(encoding="utf-8")
