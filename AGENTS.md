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
- This repository is public: no secrets, no private host names.
