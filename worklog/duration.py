"""Durations as whole minutes, and as text such as "1h30m"."""


def parse_duration(text: str) -> int:
    """Return the minutes of "1h30m", "2h" or "45m"."""
    hours, sep, rest = text.partition("h")
    if not sep:
        hours, rest = "0", text
    elif not hours.isdecimal():
        raise ValueError(f"not a duration: {text!r}")
    if rest:
        minutes = rest[:-1]
        if rest[-1] != "m" or not minutes.isdecimal():
            raise ValueError(f"not a duration: {text!r}")
        return int(hours) * 60 + int(minutes)
    if not sep:
        raise ValueError(f"not a duration: {text!r}")
    return int(hours) * 60


def format_duration(minutes: int) -> str:
    """Return minutes as "1h30m", "2h" or "45m"."""
    if minutes < 0:
        raise ValueError("a duration cannot be negative")
    hours, rest = divmod(minutes, 60)
    if hours and rest:
        return f"{hours}h{rest}m"
    return f"{hours}h" if hours else f"{rest}m"
