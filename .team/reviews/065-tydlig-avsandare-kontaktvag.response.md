<!-- .team/reviews/065-tydlig-avsandare-kontaktvag.response.md: the Builder's answers (CLOUD.md § Builder 4). -->

## Builder takeover — 2026-12-30
No formal Codex or Judge round has run on this PR yet, so there are no findings to answer here. M4 and M5 are the plan's own numbers (`.team/plans/065-tydlig-avsandare-kontaktvag.md` § Plan attack), from a private review that is neither the formal F5 attack nor a Judge verdict.

Why Claude wrote the test change (CLOUD B4). The plan names `builder: codex`. Both fix orders on this PR were refused by the Codex connector, not by a review:
- M4: [request](https://github.com/conwad-lab/tb-site/pull/157#issuecomment-8232075772), 19:24:04Z → [reply](https://github.com/conwad-lab/tb-site/pull/157#issuecomment-8232078878), 19:24:11Z.
- M5: [request](https://github.com/conwad-lab/tb-site/pull/157#issuecomment-8232095890), 19:24:51Z → [reply](https://github.com/conwad-lab/tb-site/pull/157#issuecomment-8232098617), 19:24:58Z.

Both replies read "Starting coding tasks from PR comments is currently unavailable. To request a code review, comment `@codex review`." They are one refusal for each of two orders, not two refusals of the same order; the human read both and counted them as the two failures B4 asks for. The formal F5 plan attack was refused twice too (issue #160); the plan records that and the Coordinator's go.

What changed, in `bin/test-browser.js` only, nothing removed:
- M4 — `surfaceFaults`: on `/` and `/sv/`, with and without JavaScript, the first band, the offer and the closing band each hold exactly one `[data-booking]` link; the first band comes before `#praktiken`; the closing link is the `#book-cta` band.
- M5 — `anchorFaults`: on the same four views, exactly one element has the id `conny-wadbro`, and it is the founder line.

`bin/test-home-offer.py` was not needed and is unchanged. No product file changed.

Shown on the tree of this commit, before the push: HTML check and 12 of 12 Python scripts pass; `node bin/test-browser.js` passes 1270 of 1270 (1246 before, plus 24: two checks × two modes × two pages × three widths, 1440, 390 and 320 px). Six synthetic faults, each in a copy of the tree, fail the new test with only the new checks red, and pass the test as it stood at `af82f01` (1246 of 1246), which is the gap:
- offer empty, closing section holds two (`/`); first band empty, offer holds two (`/sv/`); closing band empty, offer holds two (`/`): three links in total each time.
- anchor missing (`/sv/`); anchor duplicated (`/`); anchor once but on another element (`/sv/`).

Not run in this change: screenshots are not attached to the PR; the external links were not re-checked (the plan's five Operatör links stand as recorded for `af82f01`); Safari and iOS. The Codex connector refusals are a papercut, but the work order stops at any file beyond the two test files, so no line was added to `.team/PAPERCUTS.md`; it is reported to the Coordinator instead.

## Outcome
built-by: codex->claude
model: claude-fable-5-2
parts: none
missed: the Estimate named Codex as builder while the connector takes no coding tasks from issues or PR comments
