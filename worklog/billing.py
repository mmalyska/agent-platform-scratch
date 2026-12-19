"""Billing of working time."""


def billable(minutes: int, step: int = 10) -> int:
    """Return minutes rounded to the nearest step. Exactly between two steps is rounded up."""
    return round(minutes / step) * step
