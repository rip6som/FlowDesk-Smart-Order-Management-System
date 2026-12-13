"""The fixed navigation column on the left of the window."""

from __future__ import annotations

from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QListWidget,
    QListWidgetItem,
    QVBoxLayout,
    QWidget,
)

from flowdesk.core.config import SIDEBAR_WIDTH
from flowdesk.ui.navigation import SECTIONS, Section


class Sidebar(QWidget):
    """Logo, section list, and a small integration status.

    `section_selected` emits the index of the section the user chose.
    The main window listens and shows the matching page.
    """

    section_selected = Signal(int)

    def __init__(self) -> None:
        super().__init__()
        self.setObjectName("sidebar")
        self.setFixedWidth(SIDEBAR_WIDTH)

        brand = self._build_brand()
        self._section_list = self._build_section_list()
        status = self._build_status()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 20, 16, 16)
        layout.setSpacing(16)
        layout.addWidget(brand)
        layout.addWidget(self._section_list, stretch=1)
        layout.addWidget(status)

        self._section_list.currentRowChanged.connect(self._on_row_changed)

    def show_section(self, index: int) -> None:
        """Select a section without the caller touching the list widget."""
        if index < 0 or index >= self._section_list.count():
            return
        self._section_list.setCurrentRow(index)

    def _build_brand(self) -> QWidget:
        mark = QLabel("FD")
        mark.setObjectName("logoMark")
        mark.setFixedSize(36, 36)
        mark.setAlignment(Qt.AlignmentFlag.AlignCenter)

        name = QLabel("FlowDesk")
        name.setObjectName("appName")
        tagline = QLabel("Customer requests")
        tagline.setObjectName("appTagline")

        text_column = QVBoxLayout()
        text_column.setContentsMargins(0, 0, 0, 0)
        text_column.setSpacing(2)
        text_column.addWidget(name)
        text_column.addWidget(tagline)

        row = QWidget()
        row_layout = QHBoxLayout(row)
        row_layout.setContentsMargins(4, 0, 4, 0)
        row_layout.setSpacing(12)
        row_layout.addWidget(mark)
        row_layout.addLayout(text_column)
        row_layout.addStretch(1)
        return row

    def _build_section_list(self) -> QListWidget:
        section_list = QListWidget()
        section_list.setObjectName("sectionList")
        section_list.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        # The keyboard can move through this list. Enter is not required:
        # changing the current row is enough to switch pages.
        for section in SECTIONS:
            self._add_section(section_list, section)
        return section_list

    def _add_section(self, section_list: QListWidget, section: Section) -> None:
        item = QListWidgetItem(section.title)
        item.setData(Qt.ItemDataRole.UserRole, section.key)
        section_list.addItem(item)

    def _build_status(self) -> QWidget:
        """Show that no channel is connected.

        This is a status label, not a button. Connecting Telegram and email
        happens in later phases.
        """
        dot = QLabel("●")
        dot.setObjectName("statusDot")
        label = QLabel("Not connected")
        label.setObjectName("statusLabel")
        label.setToolTip("Telegram and email are not set up yet.")

        row = QWidget()
        row.setObjectName("connectionStatus")
        row_layout = QHBoxLayout(row)
        row_layout.setContentsMargins(8, 8, 8, 8)
        row_layout.setSpacing(8)
        row_layout.addWidget(dot)
        row_layout.addWidget(label)
        row_layout.addStretch(1)
        return row

    def _on_row_changed(self, index: int) -> None:
        # Qt sends -1 when the selection is cleared. Ignore that.
        if index >= 0:
            self.section_selected.emit(index)
