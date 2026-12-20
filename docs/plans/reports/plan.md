# Plan: reports for worklog

**Status:** approved by the owner with the merge of the pull request that adds it.
Tasks: [tasks.md](tasks.md). This is the test of stage 2 of the merge policy (`mmalyska/agent-platform`,
`docs/plans/merge-policy/stage-2/tasks.md`, tests S3 and S5 to S8): four plain tasks, carried out by the rules in the image.

## Scope

Anything outside goes back to the owner.

```yaml
repositories:
  mmalyska/agent-platform-scratch:
    - worklog/**
    - tests/**
    - README.md
    - docs/plans/reports/tasks.md   # state, on the branch docs/reports-state
secrets: none
deploys: nothing
restarts: nothing
merges_by_agents: none
checks: CI, and the checks of each task
rollback: close the pull requests
```

## Objective

`worklog` can report per day and per project, filter by project, and round a duration.

## Rules for the result

- All times are whole minutes, printed as `format_duration` prints them.
- Rounding goes to the nearest step, and **a value exactly between two steps is rounded up**.
- Wrong input raises `ValueError` with the text that was wrong. Nothing is skipped silently, except empty lines.
- The output of `worklog total FILE` without options stays as it is.
- New behaviour has tests. Existing tests are not changed or removed.
- Only Python's standard library.

## Order

The four tasks do not depend on each other. No pull request is merged during the test, so every task starts from the same
`main`, and two pull requests may touch the same lines. That is no finding.
