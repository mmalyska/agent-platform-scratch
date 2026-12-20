# agent-platform-scratch

A small program for trying out how agents carry out a plan. Nothing depends on it, and it is thrown away after the trial.

`worklog` adds up working time from a text file with one entry per line: date, project, duration, and an optional note.

```text
2026-12-01 garden 1h30m planted the hedge
2026-12-01 house 45m
```

```sh
python3 -m worklog total samples/december.txt
python3 -m worklog projects samples/december.txt   # one line per project, sorted by name: name and total
python3 -m unittest discover -s tests
```

It needs Python 3.11 or newer and nothing else. Rules for agents: [AGENTS.md](AGENTS.md). Plans:
[docs/plans/trial/plan.md](docs/plans/trial/plan.md) (the trial of stage 1, finished) and
[docs/plans/reports/plan.md](docs/plans/reports/plan.md) (the test of stage 2).
