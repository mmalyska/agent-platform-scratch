"""Entries with a start and an end time, such as "2026-12-01 22:15-01:30 project".

The times are the local time of an IANA zone. Minutes are counted as they really pass, so a night in which the
clock is moved forward or back has fewer or more minutes than the clock shows.
"""

import re
from collections.abc import Iterable
from datetime import date, datetime, time, timedelta, timezone, tzinfo
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

_LINE = re.compile(
    r"([0-9]{4}-[0-9]{2}-[0-9]{2})\s+([0-9]{2}):([0-9]{2})-([0-9]{2}):([0-9]{2})\s+(\S+)",
    re.ASCII,
)


def _zone(zone: str | tzinfo) -> tzinfo:
    if isinstance(zone, tzinfo):
        return zone
    try:
        return ZoneInfo(zone)
    except (ZoneInfoNotFoundError, ValueError, TypeError) as error:
        raise ValueError(f"not a time zone: {zone!r}") from error


def _exists(local: datetime, zone: tzinfo) -> bool:
    """Tell whether a naive local time is shown by the clock of the zone on that day."""
    there_and_back = local.replace(tzinfo=zone).astimezone(timezone.utc).astimezone(zone)
    return there_and_back.replace(tzinfo=None) == local


def _instant(local: datetime, zone: tzinfo, fold: int, line: str) -> datetime:
    """Return the instant in UTC of a local time. Of a time that exists twice, fold 0 is the first, fold 1 the second."""
    if not _exists(local, zone):
        raise ValueError(f"the time {local:%Y-%m-%d %H:%M} does not exist in {zone}: {line!r}")
    return local.replace(tzinfo=zone, fold=fold).astimezone(timezone.utc)


def _parse(line: str, zone: tzinfo) -> tuple[str, datetime, datetime]:
    """Return the project, the start and the end in UTC of one line."""
    match = _LINE.fullmatch(line.strip())
    if match is None:
        raise ValueError(f"not an entry with start and end: {line!r}")
    day_text, start_h, start_m, end_h, end_m, project = match.groups()
    try:
        day = date.fromisoformat(day_text)
        start = time(int(start_h), int(start_m))
        end = time(int(end_h), int(end_m))
    except ValueError as error:
        raise ValueError(f"not an entry with start and end: {line!r}") from error
    if start == end:
        raise ValueError(f"the start and the end are the same: {line!r}")
    try:
        end_day = day if end > start else day + timedelta(days=1)
        begins = _instant(datetime.combine(day, start), zone, 0, line)
        ends = _instant(datetime.combine(end_day, end), zone, 1, line)
    except OverflowError as error:
        raise ValueError(f"the time is out of the range of dates: {line!r}") from error
    return project, begins, ends


def worked_minutes(lines: Iterable[str], zone: str | tzinfo) -> dict[str, int]:
    """Return the minutes that really passed for each project.

    An end that is not later than the start is on the next day. Overlapping ranges of one project count once.
    Empty lines are skipped; anything else that is wrong raises ValueError.
    """
    where = _zone(zone)
    ranges: dict[str, list[tuple[datetime, datetime]]] = {}
    for line in lines:
        if not line.strip():
            continue
        project, begins, ends = _parse(line, where)
        ranges.setdefault(project, []).append((begins, ends))

    result = {}
    for project, spans in ranges.items():
        spans.sort()
        seconds = 0
        current_start, current_end = spans[0]
        for begins, ends in spans[1:]:
            if begins <= current_end:
                current_end = max(current_end, ends)
            else:
                seconds += (current_end - current_start).total_seconds()
                current_start, current_end = begins, ends
        seconds += (current_end - current_start).total_seconds()
        # Offsets of whole minutes give whole minutes. Old offsets with seconds go to the nearest minute, half up.
        result[project] = int((seconds + 30) // 60)
    return result
