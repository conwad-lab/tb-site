---
id: 053
verdict: plan
---

# Plan 053: agent-team v0.8.37, a Gemini review stands in for Codex's

Story: `.team/backlog/053-agent-team-v0.8.37-gemini-review.md`. Branch `feat/053-agent-team-v0.8.37-gemini-review`. Title `053: Rulebook story. Upgrade agent-team to v0.8.37 (a Gemini review stands in for Codex's)`

## Approach
1. Move the submodule to 715ae95; update the pin line in `.team/team.md`.
2. Port `agent-team-merge.yml`: the asset at 715ae95 with this repo's local edits carried over by a patch from the asset at 64cf9ce.
3. Add `agent-team-model-review.yml` (asset, this repo's `runs-on`).

## Estimate
size: S
risk: human-merge
files: 6 (+ story and plan)
codex-rounds: 1
builder: claude, `Rulebook story.`; done by the Coordinator's rollout pass, no code
model: light

## Files
`.claude/skills/agent-team` (pin), `.team/team.md`, `.github/workflows/agent-team-merge.yml`, `.github/workflows/agent-team-model-review.yml`, `.team/ORDER.md`, story, plan, response file.

## Vad blir publikt?
**inget.**

## CI och migration
- **Ingen migration.** Inga filer under `supabase/migrations/**` rörs.

## Risks
- A workflow change, so the merge waits for a clean review of the head and, in repos with a Human-only list, is checked against it. The workflow's own tests run in agent-team (264 cases).
- Until the variable is set the Gemini path is off.
