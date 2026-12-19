"""Entries with a start and an end time: ``2026-12-01 22:15-01:30 project``."""

import re
from collections.abc import Iterable
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

_RANGE = re.compile(r"(\d{2}):(\d{2})-(\d{2}):(\d{2})")
_DATE = re.compile(r"\d{4}-\d{2}-\d{2}")


def _to_utc(day: date, hour: int, minute: int, zone: ZoneInfo, *, is_end: bool, line: str) -> datetime:
    """Return the instant of a local time. Gaps raise; a repeated time is the first (start) or second (end)."""
    try:
        naive = datetime(day.year, day.month, day.day, hour, minute)
    except ValueError:
        raise ValueError(f"not a time: {line!r}") from None
    first = naive.replace(tzinfo=zone, fold=0)
    second = naive.replace(tzinfo=zone, fold=1)
    chosen = second if is_end else first
    utc = chosen.astimezone(timezone.utc)
    if utc.astimezone(zone).replace(tzinfo=None) != naive:
        raise ValueError(f"time does not exist on that day: {line!r}")
    return utc


def _parse(line: str, zone: ZoneInfo) -> tuple[str, datetime, datetime]:
    parts = line.split()
    if len(parts) != 3 or not _DATE.fullmatch(parts[0]):
        raise ValueError(f"not an entry: {line!r}")
    match = _RANGE.fullmatch(parts[1])
    if not match:
        raise ValueError(f"not an entry: {line!r}")
    try:
        day = date.fromisoformat(parts[0])
    except ValueError:
        raise ValueError(f"not an entry: {line!r}") from None
    sh, sm, eh, em = (int(g) for g in match.groups())
    if (sh, sm) == (eh, em):
        raise ValueError(f"start and end are equal: {line!r}")
    if sh > 23 or eh > 23 or sm > 59 or em > 59:
        raise ValueError(f"not a time: {line!r}")
    try:
        end_day = day + timedelta(days=1) if (eh, em) < (sh, sm) else day
        start = _to_utc(day, sh, sm, zone, is_end=False, line=line)
        end = _to_utc(end_day, eh, em, zone, is_end=True, line=line)
    except OverflowError:
        raise ValueError(f"date out of range: {line!r}") from None
    if end <= start:
        raise ValueError(f"end is not after start: {line!r}")
    return parts[2], start, end


def worked_minutes(lines: Iterable[str], zone: str) -> dict[str, int]:
    """Return the minutes that really passed per project. Overlaps of one project count once."""
    try:
        tz = ZoneInfo(zone)
    except (ZoneInfoNotFoundError, ValueError, OSError):
        raise ValueError(f"unknown zone: {zone!r}") from None
    spans: dict[str, list[tuple[datetime, datetime]]] = {}
    for line in lines:
        if not line.strip():
            continue
        project, start, end = _parse(line, tz)
        spans.setdefault(project, []).append((start, end))
    result: dict[str, int] = {}
    for project, items in spans.items():
        items.sort()
        total = timedelta()
        cur_start, cur_end = items[0]
        for start, end in items[1:]:
            if start <= cur_end:
                cur_end = max(cur_end, end)
            else:
                total += cur_end - cur_start
                cur_start, cur_end = start, end
        total += cur_end - cur_start
        result[project] = int(total.total_seconds() // 60)
    return result
