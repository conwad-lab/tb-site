---
id: 054
title: "Upgrade agent-team to ca031ab: one push per round, Opus 5.6 and Sonnet 5.6 as defaults"
---

Rulebook story.

## Outcome
tb-site runs agent-team at ca031ab (agent-team #95, story BA, on top of v0.8.37). The Builder pushes once per round, the merge workflow's job `auto` asks by type whether a path exists (a directory such as `.team` no longer stops the run, agent-team #94), and the rulebook's default model ids are Opus 5.6, Sonnet 5.6 and Fable 5.2.

## Why
Vercel's free plan stopped deploying at 100 a day, caused by many pushes per PR, and Conny asked that every project move to Opus 5.6 (2026-12-24). The pin moves 715ae95 to ca031ab. #94's fix to `has()` is in the workflow port below.

## Signal
A PR of this repo shows one Builder push per round; `agent-team-merge` on a rulebook or agreed PR no longer stops with "could not tell whether .team exists".

## Acceptance criteria
- [ ] `.claude/skills/agent-team` points at ca031ab9a0cc1a8ccc60b7aec4b32906a1efebbe and the `.team/team.md` pin line says so.
- [ ] `.github/workflows/agent-team-merge.yml` is the asset at ca031ab with this repo's local edits only (the PR's change equals the asset diff 715ae95 to ca031ab); `agent-team-model-review.yml` is unchanged (the asset did not change).
- [ ] `.team/team.md` model rows: product-owner, architect and reviewer move from claude-fable-5-1 to claude-fable-5-2 (the rulebook default).
- [ ] No Team settings key, no Human-only or Guard path changes.

## Vad blir publikt?
**inget.** Interna workflows och regelbokens pin.

## Out of scope
- `GEMINI_REVIEWER` (Operatör step, unchanged); a Pushes-per-PR cap (optional Team-settings key, not set here).

## Log
- 2026-12-24 Opened on the Coordinator's request after agent-team #95 merged (ca031ab). Story and plan ride in the PR, one PR per repo.
