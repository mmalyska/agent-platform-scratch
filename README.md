# agent-platform-scratch

A small program for trying out how agents carry out a plan. Nothing depends on it, and it is thrown away after the trial.

`worklog` adds up working time from a text file with one entry per line: date, project, duration, and an optional note.

```text
2026-12-01 garden 1h30m planted the hedge
2026-12-01 house 45m
```

```sh
python3 -m worklog total samples/december.txt
python3 -m unittest discover -s tests
```

Entries with a start and an end time, `2026-12-01 22:15-01:30 project`, are read by `worklog.ranges.worked_minutes(lines, zone)`.
Times are local in the IANA zone. An end that is earlier than the start is on the next day; equal times raise `ValueError`. It returns the minutes that really
passed per project, also across clock changes. Overlaps of one project count once. A time skipped by the clock raises `ValueError`;
a repeated time is the first for a start and the second for an end.

It needs Python 3.11 or newer and nothing else. Rules for agents: [AGENTS.md](AGENTS.md). The plan:
[docs/plans/trial/plan.md](docs/plans/trial/plan.md).
