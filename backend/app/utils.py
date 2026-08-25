"""Small helpers shared across routers and services."""

from __future__ import annotations

from datetime import datetime


def iso_z(dt: datetime | None) -> str | None:
    """Serialise a UTC datetime to the contract's trailing-Z form."""
    return dt.isoformat().replace("+00:00", "Z") if dt else None


def normalise_text(text: str) -> str:
    """Collapse whitespace and lowercase, for spacing/case-insensitive matching."""
    return " ".join(str(text).split()).lower()
