"""Names, window size, colors, and the log folder.

This module only stores values. It does not start the window or open files.
"""

from __future__ import annotations

import os
from pathlib import Path

APP_NAME = "FlowDesk"
APP_VERSION = "0.1.0"

# The specification asks for a resizable window of at least 1100 x 700.
MIN_WINDOW_WIDTH = 1100
MIN_WINDOW_HEIGHT = 700
DEFAULT_WINDOW_WIDTH = 1280
DEFAULT_WINDOW_HEIGHT = 800

SIDEBAR_WIDTH = 248

# Palette from the specification. Widgets read these through the stylesheet.
COLOR_BACKGROUND = "#141313"
COLOR_SURFACE = "#242322"
COLOR_ACCENT = "#90C6A7"
COLOR_ACCENT_DEEP = "#3D646A"
COLOR_WARNING = "#D6A85F"
COLOR_DANGER = "#C96C73"
COLOR_TEXT = "#E2E1E4"
COLOR_TEXT_MUTED = "#A49FB8"


def log_directory() -> Path:
    """Return the folder where FlowDesk writes its log file.

    On Windows this is %LOCALAPPDATA%\\FlowDesk\\logs. The folder is created
    when logging starts, not when this function is imported.
    """
    local_app_data = os.environ.get("LOCALAPPDATA")
    if local_app_data:
        return Path(local_app_data) / APP_NAME / "logs"
    return Path.home() / ".flowdesk" / "logs"
