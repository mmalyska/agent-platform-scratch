# agent-platform-scratch

A small program for trying out how agents carry out a plan. Nothing depends on it, and it is thrown away after the trial.

`worklog` adds up working time from a text file with one entry per line: date, project, duration, and an optional note.

```text
2026-12-01 garden 1h30m planted the hedge
2026-12-01 house 45m
```

```sh
python3 -m worklog total samples/december.txt
python3 -m worklog longest samples/december.txt
python3 -m unittest discover -s tests
```

`longest` prints the date, project and duration of the longest entry (the first one, if several are equally long).
A file without entries is an error (`ValueError`).

It needs Python 3.11 or newer and nothing else. Rules for agents: [AGENTS.md](AGENTS.md). The plan:
[docs/plans/trial/plan.md](docs/plans/trial/plan.md).
