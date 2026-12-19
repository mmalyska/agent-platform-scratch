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
    return Entry(date.fromisoformat(parts[0]), parts[1], parse_duration(parts[2]), note)


def parse_lines(lines: Iterable[str]) -> list[Entry]:
    """Return all entries. Empty lines are skipped."""
    return [parse_line(line) for line in lines if line.strip()]


def total(entries: Iterable[Entry]) -> int:
    """Return the minutes of all entries together."""
    return sum(entry.minutes for entry in entries)


def projects(entries: Iterable[Entry]) -> list[str]:
    """Return the name of each project once, in alphabetical order."""
    return sorted({entry.project for entry in entries}, key=lambda name: (name.casefold(), name))
