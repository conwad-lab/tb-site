---
id: pr138
verdict: approve
---

# Review pr138 — Install agent-team v0.8.33 (story AU)

PR: #138 · 2026-12-17 · head reviewed 54e96eef4c00

## Must fix

## Should fix

## Nits

- The PR body describes the policy change; the story itself lives in conwad-lab/agent-team#81, so there is no local story file.

## Evidence

| Acceptance criterion | Shown by | Result |
|---|---|---|
| Submodule pinned to agent-team 64cf9ce (v0.8.33) | `git diff` of the gitlink: 66a826b → 64cf9ce; .team/team.md line matches | ok |
| `agent-team-merge.yml` equals the v0.8.33 asset except this repo's own lines | `diff` against agent-team assets/root/.github/workflows/agent-team-merge.yml: only workflows name, `pages: write` and the Pages-build step (tb-site's own, added for M1) and the board guard differ | ok |
| `agreed` added to Auto-merge and Human-only paths set as Conny chose 2026-12-17 | AGENTS.md Team settings diff read line by line: Human-only paths: none (unchanged), Human-merge paths unchanged, Auto-merge: release, rules, agreed | ok |
| Required checks | check-runs on the head: pr-check green | ok |

## Codex findings

- M1 (P1, Pages build missing after an `agreed` auto-merge): valid — fixed in 9a18091, Codex re-reviewed.
- Last review of 54e96eef: no major issues.

## What I checked

- tests run: none locally (no code); the repo's CI checks on the head are listed above.
- tried to break: read the Human-only list against the repo's walls (what a named human must still approve) and the Guard/Human-merge lists left in place.
- scope vs story: four files only (submodule pin, merge workflow, .team/team.md, AGENTS.md Team settings); nothing else touched.

## Papercuts
