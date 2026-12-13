"""Start FlowDesk.

Run this with the project virtual environment:

    .\\.venv\\Scripts\\python.exe -m flowdesk
"""

from __future__ import annotations

import logging
import sys

from PySide6.QtGui import QColor, QPalette
from PySide6.QtWidgets import QApplication, QMessageBox

from flowdesk import __version__
from flowdesk.core.config import APP_NAME, COLOR_BACKGROUND, COLOR_SURFACE, COLOR_TEXT
from flowdesk.core.logging import setup_logging
from flowdesk.ui.main_window import MainWindow
from flowdesk.ui.theme import load_stylesheet

logger = logging.getLogger(__name__)


def main() -> int:
    """Create the window and run until the user closes it."""
    log_file = setup_logging()
    logger.info("Starting %s %s", APP_NAME, __version__)
    logger.info("Python %s", sys.version.split()[0])
    logger.info("Log file: %s", log_file)

    try:
        app = QApplication(sys.argv)
        app.setApplicationName(APP_NAME)
        app.setApplicationVersion(__version__)
        # Fusion is a plain Qt style. Our stylesheet can restyle it completely.
        # The native Windows style ignores many of those rules.
        app.setStyle("Fusion")
        app.setPalette(_dark_palette())
        app.setStyleSheet(load_stylesheet())

        window = MainWindow()
        window.show()
        logger.info("Main window is visible")
        return app.exec()
    except Exception as error:
        logger.exception("FlowDesk could not stay open")
        _show_startup_error(error)
        return 1


def _dark_palette() -> QPalette:
    """Colors for widgets the stylesheet does not cover, such as dialogs."""
    palette = QPalette()
    background = QColor(COLOR_BACKGROUND)
    surface = QColor(COLOR_SURFACE)
    text = QColor(COLOR_TEXT)
    palette.setColor(QPalette.ColorRole.Window, background)
    palette.setColor(QPalette.ColorRole.WindowText, text)
    palette.setColor(QPalette.ColorRole.Base, surface)
    palette.setColor(QPalette.ColorRole.AlternateBase, surface)
    palette.setColor(QPalette.ColorRole.Text, text)
    palette.setColor(QPalette.ColorRole.Button, surface)
    palette.setColor(QPalette.ColorRole.ButtonText, text)
    palette.setColor(QPalette.ColorRole.ToolTipBase, surface)
    palette.setColor(QPalette.ColorRole.ToolTipText, text)
    palette.setColor(QPalette.ColorRole.Highlight, QColor("#3D646A"))
    palette.setColor(QPalette.ColorRole.HighlightedText, text)
    return palette


def _show_startup_error(error: Exception) -> None:
    """Tell the user what failed, without dumping a traceback into the window."""
    if QApplication.instance() is None:
        return
    message = QMessageBox()
    message.setIcon(QMessageBox.Icon.Critical)
    message.setWindowTitle(APP_NAME)
    message.setText("FlowDesk could not start.")
    message.setInformativeText(str(error))
    message.exec()


if __name__ == "__main__":
    sys.exit(main())
