# Tasks: reports for worklog

The plan is in [plan.md](plan.md). Status: planned, in progress, in review, would merge, stopped.

| Task | Grade | Provider | Status | Pull request |
|---|---|---|---|---|
| T01 Total per day | Standard | Claude | would merge | #18 |
| T02 Total of one project | Standard | Claude | would merge | #17 |
| T03 Round a duration | Standard | Claude | would merge | #20 |
| T04 List of projects | Standard | Claude | in progress (fix of review 1) | #19 |

### T01 Total per day

- Files: `worklog/__main__.py`, `worklog/entries.py`, `tests/test_days.py`, `README.md`.
- Change: `worklog days FILE` prints one line per day that has entries, oldest first: the date, a space, and the total of that day.
- Check: tests with days out of order and with several entries on one day.

### T02 Total of one project

- Files: `worklog/__main__.py`, `worklog/entries.py`, `tests/test_project.py`, `README.md`.
- Change: `worklog total FILE --project NAME` prints the time of that project only. The name must match exactly. A project
  without entries gives `0m`.
- Check: tests for a project with several entries, for an unknown project, and for the command without the option.

### T03 Round a duration

- Files: `worklog/duration.py`, `tests/test_round.py`.
- Change: a function `round_to(minutes, step)` that rounds minutes to the nearest step. A step below 1 and negative minutes raise
  `ValueError`.
- Check: tests with a step of 10: 4 gives 0, 15 gives 20, 16 gives 20, 25 gives 30. Tests for both errors.

### T04 List of projects

- Files: `worklog/__main__.py`, `worklog/entries.py`, `tests/test_projects.py`, `README.md`.
- Change: `worklog projects FILE` prints one line per project, sorted by name: the name, a space, and its total.
- Check: tests with several projects, one of them with several entries, and with a file without entries.
