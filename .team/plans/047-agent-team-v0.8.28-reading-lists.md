---
id: 047
verdict: plan
---

# Plan 047: agent-team v0.8.28, a reading list per role

Story: `.team/backlog/047-agent-team-v0.8.28-reading-lists.md`. Branch `feat/047-agent-team-v0.8.28-reading-lists`. Title `047: Rulebook story. Upgrade agent-team to v0.8.28 (a reading list per role)`.

## Approach
1. Move the submodule to 26c1cb4; update the pin line in `.team/team.md`.
2. `AGENTS.md`: replace the startup line with the template's at 26c1cb4; shorten the cloud-mode paragraph so it no longer sends an agent to `TEAM.md` and `CLOUD.md` in turn; fix the Runner offline pointer if present.
3. `.team/team.md`: the `mode:` line names `READING.md`.

## Estimate
size: S
risk: human-merge
files: 5 (+ story and plan)
codex-rounds: 2
builder: claude, `Rulebook story.`; done by the Coordinator's install pass, no code
model: light

## Files
`.claude/skills/agent-team` (pin), `.team/team.md`, `AGENTS.md`, `.team/backlog/047-agent-team-v0.8.28-reading-lists.md`, `.team/plans/047-agent-team-v0.8.28-reading-lists.md`.

## Risks
- `AGENTS.md` and `.team/team.md` are rulebook files: a red change, one merge card.
- An old thread that still reads `TEAM.md` first finds the pointer at its top (agent-team `TEAM.md` line 3) and follows it.
