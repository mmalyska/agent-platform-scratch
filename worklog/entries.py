"""Entries of a work log, one per line: date, project, duration, optional note."""

from collections.abc import Iterable
from dataclasses import dataclass
from datetime import date

from worklog.duration import parse_duration


@dataclass(frozen=True)
class Entry:
    day: date
    project: str
    minutes: int
    note: str = ""


def parse_line(line: str) -> Entry:
    """Return the entry of one line."""
    parts = line.split(maxsplit=3)
    if len(parts) < 3:
        raise ValueError(f"not an entry: {line!r}")
    note = parts[3].strip() if len(parts) == 4 else ""
    try:
        day = date.fromisoformat(parts[0])
    except ValueError:
        raise ValueError(f"not a date: {parts[0]!r}") from None
    return Entry(day, parts[1], parse_duration(parts[2]), note)


def parse_lines(lines: Iterable[str]) -> list[Entry]:
    """Return all entries. Empty lines are skipped."""
    return [parse_line(line) for line in lines if line.strip()]


def total(entries: Iterable[Entry]) -> int:
    """Return the minutes of all entries together."""
    return sum(entry.minutes for entry in entries)


def totals_by_project(entries: Iterable[Entry]) -> dict[str, int]:
    """Return the minutes of each project, sorted by project name."""
    minutes: dict[str, int] = {}
    for entry in entries:
        minutes[entry.project] = minutes.get(entry.project, 0) + entry.minutes
    return dict(sorted(minutes.items()))
