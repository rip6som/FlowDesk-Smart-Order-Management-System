"""The sidebar sections.

Phase 1 only switches between these screens. The screens describe what will
be built later. They do not pretend that those features already work.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Section:
    """One destination in the sidebar."""

    key: str
    title: str
    summary: str


SECTIONS: tuple[Section, ...] = (
    Section(
        "dashboard",
        "Dashboard",
        "A summary of requests, activity, and items that need attention.",
    ),
    Section(
        "inbox",
        "Inbox",
        "Incoming messages from connected channels.",
    ),
    Section(
        "orders",
        "Orders",
        "Customer inquiries and orders, with their statuses.",
    ),
    Section(
        "customers",
        "Customers",
        "People who have contacted the business.",
    ),
    Section(
        "automation",
        "Automation",
        "Rules that suggest actions for you to confirm.",
    ),
    Section(
        "integrations",
        "Integrations",
        "Connections to Telegram, email, and other channels.",
    ),
    Section(
        "settings",
        "Settings",
        "Preferences such as theme and response deadlines.",
    ),
)
