"""The main window: sidebar on the left, one section page on the right."""

from __future__ import annotations

import logging

from PySide6.QtWidgets import (
    QHBoxLayout,
    QMainWindow,
    QStackedWidget,
    QStatusBar,
    QVBoxLayout,
    QWidget,
)

from flowdesk.core.config import (
    APP_NAME,
    DEFAULT_WINDOW_HEIGHT,
    DEFAULT_WINDOW_WIDTH,
    MIN_WINDOW_HEIGHT,
    MIN_WINDOW_WIDTH,
)
from flowdesk.ui.components.sidebar import Sidebar
from flowdesk.ui.navigation import SECTIONS
from flowdesk.ui.pages.section_page import SectionPage

logger = logging.getLogger(__name__)


class MainWindow(QMainWindow):
    """Application shell. It does not talk to a database or to external APIs."""

    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle(APP_NAME)
        self.setMinimumSize(MIN_WINDOW_WIDTH, MIN_WINDOW_HEIGHT)
        self.resize(DEFAULT_WINDOW_WIDTH, DEFAULT_WINDOW_HEIGHT)

        self._pages = QStackedWidget()
        self._pages.setObjectName("contentStack")
        for section in SECTIONS:
            self._pages.addWidget(SectionPage(section))

        self._sidebar = Sidebar()
        self._sidebar.section_selected.connect(self.show_section)

        content = QWidget()
        content.setObjectName("contentPane")
        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(0, 0, 0, 0)
        content_layout.setSpacing(0)
        content_layout.addWidget(self._pages)

        root = QWidget()
        root.setObjectName("centralRoot")
        root_layout = QHBoxLayout(root)
        root_layout.setContentsMargins(0, 0, 0, 0)
        root_layout.setSpacing(0)
        root_layout.addWidget(self._sidebar)
        root_layout.addWidget(content, stretch=1)
        self.setCentralWidget(root)

        status = QStatusBar()
        status.showMessage("Ready")
        self.setStatusBar(status)

        # Selecting the first row also emits section_selected, which fills
        # the status bar and writes the first navigation line to the log.
        self._sidebar.show_section(0)

    def show_section(self, index: int) -> None:
        """Show the page that matches a sidebar row."""
        if index < 0 or index >= len(SECTIONS):
            logger.warning("Ignored unknown section index: %s", index)
            return
        self._pages.setCurrentIndex(index)
        section = SECTIONS[index]
        self.statusBar().showMessage(section.title)
        logger.info("Opened section: %s", section.key)
