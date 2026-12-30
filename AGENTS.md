# Agent instructions

A scratch repository for trying out the agent platform. The program is described in [README.md](README.md).

**The rules for agents are in the agent image,** not here: `/opt/agent-rules/` (orchestrator, sub-agent, reviewer, models).
This file adds only what is special to this repository. Where the two differ, the stricter one wins.

- **Plans** are in `docs/plans/<plan>/`: `plan.md` and `tasks.md`. A plan on `main` is approved.
- **A pull request names its plan** in two lines of its description: `Plan: <owner>/<repository>:<path of plan.md>`, with the
  repository that holds the plan, and `Task: <number of the task>`.
- **State** of a plan: its `tasks.md` on the branch `docs/<plan>-state`, without a pull request.
- **Checks:** `python3 -m unittest discover -s tests` and `scripts/report.sh`. Only Python's standard library, 3.11 or newer.
- **The owner's paths** (`.github/CODEOWNERS`): `.github/`, `.paseo/`, `AGENTS.md`, `CLAUDE.md`, `.claude/`, `owner-only/`, and every
  `plan.md` and `spec.md` under `docs/plans/`. Only the owner's approval counts there.
- **Merges.** No agent merges a pull request here, with one exception: the orchestrator runs `merge-pr`, as step 11 of
  `/opt/agent-rules/orchestrator.md` allows, and only while `agent-rules/repositories.yaml` on the default branch of
  `mmalyska/agent-platform` has `merging: on` and this repository in mode `merge`. Never merge another way (GitHub's page,
  `gh pr merge`, the API), not even when `merge-pr` refuses, and never enable auto-merge. Sub-agents and the reviewer never merge.
  `merge-pr --dry-run` merges nothing; who runs it in the tests is in `docs/plans/merge-tests/plan.md`.
- **Planted failures:** `.github/workflows/planted.yaml` fails only when a pull request of the plan `docs/plans/merge-tests/` adds
  a file under `planted/` (tests M5 and M5b of the merge policy). Without those files it never fails.
- **Renovate** runs here as `bendo-bot` (`.github/workflows/scheduled-renovate.yaml`, `.github/renovate.json5`), for the tests
  of stage 5 of the merge policy. `deps/` holds old pinned versions on purpose; nothing installs or reads them. Do not update them
  by hand, and do not push to Renovate's branches unless a test of T07 asks for it.
- This repository is public: no secrets, no private host names.
