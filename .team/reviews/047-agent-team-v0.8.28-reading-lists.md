---
id: 047
verdict: approve
---
<!-- verdict: approve | request-changes | escalate — the board reads this line from the PR branch. Keep it current on re-review.
     approve only with no Must or Should fix open. escalate: a Must or Should fix still disputed after the third round (add ## Escalation). -->

# Review 047 — Upgrade agent-team to v0.8.29: a reading list per role

PR: #136 · 2026-12-14 · reviewed head 1cf18c7 · `Rulebook story.`, pin b16e2a5 (v0.8.20) → 66a826b (v0.8.29, agent-team #59 + #61)

## Must fix
- none

## Should fix
- none

## Nits
- N1 The story and plan files are named `…v0.8.28…`, but their text and the plan's own "Story:" and "Branch" lines say `…v0.8.29…`. Names only; nothing reads them.
- N2 Story AC 1 writes the pin line with `;` (`(66a826b; tag not pushed…`), the file uses `:` like the previous pin line. Intended, harmless.
- N3 The AC about "a pointer to `CLOUD.md § Quota, Runner offline`" has nothing to fix here: `grep -n "Quota\|Runner offline" AGENTS.md` finds nothing.

## Evidence
| Acceptance criterion | Shown by (test, command + output, screenshot) | Result |
|---|---|---|
| Submodule points at 66a826b; pin line in `.team/team.md` says v0.8.29 (66a826b) | `git ls-tree HEAD .claude/skills/agent-team` → `160000 commit 66a826b1755be651d25cb0f91a69b5c985ed87a9` (agent-team main after #61); `team.md` pin line | pass |
| `AGENTS.md` startup line is the template's at 66a826b | line 5 of this repo's `AGENTS.md` equals line 5 of agent-team `assets/root/AGENTS.md` at 66a826b, byte for byte; the cloud-mode paragraph no longer sends an agent to `TEAM.md` then `CLOUD.md`; 2 lines changed | pass |
| `team.md` `mode:` line names `READING.md`, nothing else but the pin changes | diff: 2 lines changed (mode, team) | pass |
| No workflow, Team settings key, Human-only or Guard path changes | `pulls/136/files`: 5 files = submodule pin, `.team/team.md`, `AGENTS.md` (lines 5 and 7), story, plan; nothing under `.github/`; no `## Team settings` line touched | pass |
| Head contains `master` | `git merge-base --is-ancestor origin/master HEAD` → ok | pass |

## Codex findings
- Round on 4ef3430: "Didn't find any major issues". After the pin moved to 66a826b, round on 1cf18c7: "Didn't find any major issues", completed on the head. Nothing to rule on.

## What I checked
- tests run: nothing to build here (pin, two rulebook files, story, plan). agent-team `bin/reading` and `tests/*.test.sh` were run on 66a826b when judging agent-team #61 (all ok). The repo's only check, `pr-check`, is green on the head.
- tried to break: a leftover instruction to read `TEAM.md` then `CLOUD.md` as the startup order (none; remaining `CLOUD.md` mentions are § Walls/§ Judge pointers); a Team settings key or Guard path edited in passing (none); head behind `master` (no).
- scope vs story: exactly the story's five files.

## Papercuts
2026-12-14 | judge | `gh pr checkout` and `gh pr review` fail in a cloud thread | `git fetch` of the branch, REST `pulls/N/reviews` | open

## Merge
Approved. `AGENTS.md` is a Guard path and the rulebook, and the change is not a green rule class here, so the merge workflow's `auto` job will not take it: merge only on Conny's decision card naming this PR and its head, once `pr-check` is green on that head. The PR is still a draft: it must be marked ready for review before the merge.
