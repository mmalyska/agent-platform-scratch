# agent-platform-scratch

A small program for trying out how agents carry out a plan. Nothing depends on it, and it is thrown away after the trial.

`worklog` adds up working time from a text file with one entry per line: date, project, duration, and an optional note.

```text
2026-12-01 garden 1h30m planted the hedge
2026-12-01 house 45m
```

```sh
python3 -m worklog total samples/december.txt
python3 -m worklog total samples/december.txt --project garden   # one project only, exact name; 0m if none
python3 -m unittest discover -s tests
```

It needs Python 3.11 or newer and nothing else. Rules for agents: [AGENTS.md](AGENTS.md). The plan:
[docs/plans/trial/plan.md](docs/plans/trial/plan.md).
