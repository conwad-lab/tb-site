---
id: 046
verdict: request-changes
---

# Review 046 — Svensk erbjudandetext i strukturerade data

PR: #133 · 2026-12-14 · reviewed head `bc4a588adf04172c0df231f6357c5336ec763f6f`

Route: `merge: auto`, outside Human-merge paths, so on the Judge's word (CLOUD.md § Judge 5 [J9]). The code is correct; the only blockers are mechanical.

## Must fix
- Sync gate [J8]: the head does not contain `master`. Master is `bb3f079` (#134, #135 merged after the branch was cut from `3802ac1`); `git merge-base --is-ancestor origin/master bc4a588` is false, and the strict ruleset would refuse the merge. Merge `master` into `feat/046-swedish-offer-description` and push.
- The PR is a draft; the merge workflow refuses drafts (`agent-team-merge.yml`: "the PR is a draft"). Mark it ready for review once master is merged in.

## Should fix
- none

## Nits
- Nit: the PR body links the work order with a local macOS worktree path; harmless.

## Evidence
| Acceptance criterion | Shown by | Result |
|---|---|---|
| `makesOffer.description` in `sv/index.html` is the decided Swedish text, verbatim | `python3 bin/test-sv-offer-description.py` on the head prints `ok`; the expected string in the test equals the plan's "Nytt JSON-LD-värde" | pass |
| Only that string changed | `git diff origin/master...HEAD -- sv/index.html`: one line, the `description` value; other fields (name, price 75000, priceCurrency, areaServed, founder) identical; files are `sv/index.html` and `bin/test-sv-offer-description.py` only | pass |
| Regression test fails on the old text | test run against master's `sv/index.html`: exit 1, "differs from the expected Swedish text", found the English string | pass |
| Repo HTML check | `find . -name '*.html' … | xargs python3 .github/scripts/check_html.py`: exit 0 | pass |
| Required check on head | `pr-check` completed, success on bc4a588 | pass |
| No visible copy, price, booking CTA or footer change | diff above: change is inside a `<script type="application/ld+json">` block, parsed by `json.loads` in the test | pass |
| Playwright screenshots / link check at both widths | not run: no visible or link change (JSON-LD string only); the plan's baseline covers the links. Listed as **not checked**, not as passed | not checked |

## Codex findings
- Codex on bc4a588: finished, "Didn't find any major issues", no findings to rule on (PR comment 2026-12-14 21:33Z).

## What I checked
- tests run: as in Evidence.
- tried to break: the test requires exactly one `ProfessionalService` with `inLanguage` "sv", handles invalid JSON-LD, and fails on a differing description; the Swedish text keeps "upp till sex intervjuer" apart from "sex frågor" as the plan asks.
- scope vs story: no creep. Re-review after master is merged in: expect approve if the diff is still these two files.

## Papercuts
2026-12-14 | reviewer | submodule not checked out in the fresh clone, `CLOUD.md` missing | `git submodule update --init --depth 1` | open

— Judge (Claude) on behalf of Conny
