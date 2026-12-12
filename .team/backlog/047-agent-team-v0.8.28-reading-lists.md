---
id: 047
title: "Upgrade agent-team to v0.8.28: a reading list per role"
---

Rulebook story.

## Outcome
tb-site runs agent-team v0.8.28 (26c1cb4). A cloud role reads its own list in `team/READING.md` (at most 2 000 words: its part and the walls) and not `TEAM.md`, a role file and all of `CLOUD.md` (about 5 700 words). `AGENTS.md` and `.team/team.md` send an agent there; no rule and no wall changes.

## Why
agent-team #59 (story AN, merged 2026-12-12 as 26c1cb4) on Conny's order 2026-12-05: "en regelbok som är sex gånger så lång. Detta behöver vi åtgärda." The pin moves b16e2a5 (v0.8.20) to 26c1cb4, so v0.8.21 to v0.8.27 come with it; none of them changes a file under `assets/root` except `AGENTS.md` (the template's startup line, one pointer in the Runner offline comment).

## Signal
The next cloud threads started here (Builder, Judge) read their list and nothing else in the rulebook; the weekly retro counts papercuts and Judge findings of the kind "followed a local-mode instruction in cloud mode" and finds none.

## Acceptance criteria
- [ ] `.claude/skills/agent-team` points at 26c1cb4 and the `.team/team.md` pin line reads `@ v0.8.28 (26c1cb4; tag not pushed, pinned by commit)`.
- [ ] `AGENTS.md`: the startup line is the one in agent-team's `assets/root/AGENTS.md` at 26c1cb4 (names `READING.md`); the cloud-mode paragraph no longer tells an agent to read `TEAM.md` and then `CLOUD.md`; a pointer to `CLOUD.md § Quota, Runner offline` (if there is one) names `§ Runner and minutes`. Nothing else in `AGENTS.md` changes.
- [ ] `.team/team.md`: the `mode:` line names `READING.md`. Nothing else but the pin line changes.
- [ ] No workflow, no Team settings key, no Human-only or Guard path changes.

## Out of scope
- Any rule change; the `CLOUD.md` word cap (agent-team keeps it until the Signal has been read once).

## Log
- 2026-12-12 Opened on the Coordinator's request after agent-team #59 merged. Story and plan ride in the PR, as for the earlier installs (one PR per repo).
