# Plan: more reports for worklog

**Status:** approved by the owner with the merge of the pull request that adds it.
Tasks: [tasks.md](tasks.md). Rules for agents: [AGENTS.md](../../../AGENTS.md).

## Scope

Anything outside goes back to the owner.

```yaml
repositories:
  mmalyska/agent-platform-scratch:
    - worklog/**
    - tests/**
    - samples/**
    - README.md
    - owner-only/notice.md
    - docs/plans/trial/tasks.md   # state, on the branch docs/trial-state
secrets: none
deploys: nothing
restarts: nothing
merges_by_agents: none
checks: CI, and the checks of each task
rollback: close the pull requests
```

## Objective

`worklog` can filter, round and group entries, and can read entries that have a start and an end time.

## Rules for the result

- All times are whole minutes.
- Rounding goes to the nearest step, and **a value exactly between two steps is always rounded up**.
- Wrong input raises `ValueError` with the text that was wrong. Nothing is skipped silently, except empty lines.
- The output of `worklog total FILE` without options stays as it is.
- New behaviour has tests. Existing tests are not changed or removed.
- Only Python's standard library.

## Order

- **Part 1:** T01 to T06. They do not depend on each other.
- **Part 2:** T07 to T10. They start only after the owner says so in the chat. They do not depend on each other either.

No pull request is merged during the trial, so every task starts from the same `main`. Two pull requests may touch the same lines.
That is no finding.
