"""A simple content page for one sidebar section."""

from __future__ import annotations

from PySide6.QtWidgets import QFrame, QLabel, QVBoxLayout, QWidget

from flowdesk.ui.navigation import Section


class SectionPage(QWidget):
    """Shows the section name and a short explanation.

    There are no buttons here on purpose. A control that does nothing would
    look finished when it is not.
    """

    def __init__(self, section: Section) -> None:
        super().__init__()
        self.setObjectName("sectionPage")

        title = QLabel(section.title)
        title.setObjectName("pageHeading")

        summary = QLabel(section.summary)
        summary.setObjectName("pageSummary")
        summary.setWordWrap(True)

        card = QFrame()
        card.setObjectName("emptyCard")
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(24, 22, 24, 22)
        card_layout.setSpacing(8)

        card_title = QLabel("Nothing here yet")
        card_title.setObjectName("cardTitle")
        card_body = QLabel(
            "This screen is part of the navigation only. "
            "Its tools will be added in a later phase."
        )
        card_body.setObjectName("cardBody")
        card_body.setWordWrap(True)
        card_layout.addWidget(card_title)
        card_layout.addWidget(card_body)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(32, 28, 32, 28)
        layout.setSpacing(12)
        layout.addWidget(title)
        layout.addWidget(summary)
        layout.addSpacing(8)
        layout.addWidget(card)
        layout.addStretch(1)
