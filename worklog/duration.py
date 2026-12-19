"""Durations as whole minutes, and as text such as "1h30m"."""

import re

_DURATION = re.compile(r"(?:(\d+)h)?(?:(\d+)m)?")


def parse_duration(text: str) -> int:
    """Return the minutes of "1h30m", "2h" or "45m"."""
    match = _DURATION.fullmatch(text)
    if not text or match is None:
        raise ValueError(f"not a duration: {text!r}")
    hours, minutes = match.groups()
    return int(hours or 0) * 60 + int(minutes or 0)


def format_duration(minutes: int) -> str:
    """Return minutes as "1h30m", "2h" or "45m"."""
    if minutes < 0:
        raise ValueError("a duration cannot be negative")
    hours, rest = divmod(minutes, 60)
    if hours and rest:
        return f"{hours}h{rest}m"
    return f"{hours}h" if hours else f"{rest}m"


def round_to(minutes: int, step: int) -> int:
    """Return minutes rounded to the nearest step; exactly halfway rounds up."""
    if step < 1:
        raise ValueError(f"step must be at least 1: {step!r}")
    if minutes < 0:
        raise ValueError(f"a duration cannot be negative: {minutes!r}")
    return (2 * minutes + step) // (2 * step) * step
