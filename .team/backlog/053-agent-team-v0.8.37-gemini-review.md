---
id: 053
title: "Upgrade agent-team to v0.8.37: a Gemini review stands in for Codex's"
---

Rulebook story.

## Outcome
tb-site runs agent-team v0.8.37 (715ae95). With the repo variable `GEMINI_REVIEWER` set, a clean Gemini Neon review (made on the host with `bin/model-review`, posted by `agent-team-model-review.yml` as `github-actions[bot]`) counts as Codex's review for merge on agreement, on PRs Gemini did not build. Codex stays valid for every PR. Without the variable nothing changes.

## Why
Codex quota is spent until 2026-12-26 22:49 and every merge on agreement waits for a Codex review, while Claude has quota to spare (Conny 2026-12-23: "lägg mycket last hit istället och låt gemini granska med sin bästa modell neon"). agent-team #90 (story AW, merged 2026-12-24 as 715ae95) is the rule. The pin moves 64cf9ce to 715ae95; v0.8.34 (the chain engine, `bin/codex-cli-chain`) comes with it.

## Signal
After the admin sets `GEMINI_REVIEWER`, a PR reviewed by `bin/model-review` shows `Merged by agent-team-merge (agreed)` while Codex's quota is out. Before that, nothing here changes.

## Acceptance criteria
- [ ] `.claude/skills/agent-team` points at 715ae95 and the `.team/team.md` pin line reads `@ v0.8.37 (715ae95; tag not pushed, pinned by commit)`.
- [ ] `.github/workflows/agent-team-merge.yml` is the asset at 715ae95 with this repo's local edits only (the `workflow_run` list, `runs-on`, and any board-PR guard that was here before); `.github/workflows/agent-team-model-review.yml` is the asset with this repo's `runs-on`.
- [ ] No Team settings key, no Human-only or Guard path changes.
- [ ] Operatör (not an agent, after a test run of `bin/model-review` on a test PR on the Mac mini): the repo variable `GEMINI_REVIEWER` = `github-actions[bot]`.

## Vad blir publikt?
**inget.** Interna workflows och regelbokens pin; ingen publik yta, inget innehåll, ingen kunddata.

## Out of scope
- Claude as a reviewer of Gemini builds (a Förslag in agent-team story AW); job `merge` keeps Codex or the card line.

## Log
- 2026-12-24 Opened on the Coordinator's request after agent-team #90 merged. Story and plan ride in the PR, as for the earlier installs (one PR per repo).
