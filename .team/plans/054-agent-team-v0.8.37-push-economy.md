---
id: 054
verdict: plan
---

# Plan 054: agent-team ca031ab, one push per round

Story: `.team/backlog/054-agent-team-v0.8.37-push-economy.md`. Branch `feat/054-agent-team-v0.8.37-push-economy`. Title `054: Rulebook story. Upgrade agent-team to ca031ab (one push per round, Opus 5.6 and Sonnet 5.6 defaults)`

## Approach
1. Move the submodule to ca031ab; update the pin line in `.team/team.md`.
2. Port `agent-team-merge.yml` with a three-way merge: base = asset at 715ae95, theirs = asset at ca031ab, ours = this repo's file.

## Estimate
size: S
risk: human-merge
files: 3 (+ story, plan, response, ORDER)
codex-rounds: 1
builder: claude, `Rulebook story.`; done by the Coordinator's rollout pass, no code
model: light

## Files
`.claude/skills/agent-team` (pin), `.team/team.md`, `.github/workflows/agent-team-merge.yml`, `.team/ORDER.md`, story, plan, response file.

## Vad blir publikt?
**inget.**

## CI och migration
- **Ingen migration.**

## Risks
- A workflow change: the merge waits for a clean review of the head. The workflow's own tests run in agent-team.
