---
id: 053
verdict: approve
---

# Review 053 — Upgrade agent-team to v0.8.37

PR: #152 · 2026-12-24 · head reviewed 8aa83b725e32420875b743bbf2cf50fc8df8b380

## Must fix
- none

## Should fix
- none

## Nits
- N1 The Codex round is missing (quota out until 2026-12-26) and no Gemini receipt exists (`GEMINI_REVIEWER` is unset until an admin sets it). Merge on agreement therefore cannot fire; a decision card's yes is the only route. Stated on the card.
- N2 The story's text still says "v0.8.37 … `GEMINI_REVIEWER`" as a later Operatör step; fine, nothing here depends on it.

## Evidence
| Acceptance criterion | Shown by | Result |
|---|---|---|
| Submodule at 715ae95 and the team.md pin line reads v0.8.37 | `git diff origin/master...HEAD -- .claude/skills/agent-team` shows 64cf9ce → 715ae9535557e8c298fe3d4a9c7d03a4dd05be13; team.md diff is that one line | met |
| agent-team-merge.yml is the asset at 715ae95 with this repo's local edits only | Changed lines of this PR's workflow diff against main equal, line for line, the diff between the asset at 64cf9ce and at 715ae95 (162 diff lines each, diff of the two diffs is empty); YAML parses | met |
| agent-team-model-review.yml is the asset with this repo's runs-on | `diff` against assets/root/.github/workflows/agent-team-model-review.yml at 715ae95: only the runs-on line | met |
| No Team settings key, Human-only or Guard path changes | PR touches .claude/skills/agent-team, two workflows, .team/team.md (pin line), ORDER.md, story, plan, response file | met |
| Operatör: set `GEMINI_REVIEWER` | human step after a test run, not part of this PR | not for this PR |

## Codex findings
- No Codex review exists on this head (quota out). No findings to rule on.

## What I checked
- tests run: workflow YAML parse (python yaml), diff of the PR's workflow change against the asset delta between the old and new pin, `gh api` check runs on the head
- tried to break: looked for local edits lost in the port (board-PR guard, workflow_run list, runs-on, Human-only lists): all present as on main; looked for pin/title mismatch with the workflow: none
- scope vs story: matches; a rulebook install, no code

## Papercuts
- 
