"""Entries of a work log, one per line: date, project, duration, optional note."""

from collections.abc import Iterable
from dataclasses import dataclass
from datetime import date

from worklog.duration import parse_duration


@dataclass(frozen=True, slots=True)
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
    fromiso = date.fromisoformat
    parse = parse_duration
    entries = []
    add = entries.append
    for line in lines:
        if not line.strip():
            continue
        parts = line.split(None, 3)
        if len(parts) < 3:
            raise ValueError(f"not an entry: {line!r}")
        note = parts[3].strip() if len(parts) == 4 else ""
        add(Entry(fromiso(parts[0]), parts[1], parse(parts[2]), note))
    return entries


def total(entries: Iterable[Entry]) -> int:
    """Return the minutes of all entries together."""
    return sum(entry.minutes for entry in entries)
