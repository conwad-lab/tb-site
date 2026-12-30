---
id: 065
verdict: approve
---
<!-- verdict: approve | request-changes | escalate — the board reads this line from the PR branch. Keep it current on re-review.
     approve only with no Must or Should fix open. escalate: a Must or Should fix still disputed after the third round (add ## Escalation). -->

# Review 065 — Tydlig avsändare och befintlig kontaktväg

PR: #157 · 2026-12-30

Reviewed head: `3d6567797eefdd5d6c775ce9993eeb95b63743bf` (tree `88ec9c2aeb93f5a1a597083fea1e768eef2d7aea`), base and master `27d5bc927d6b1986c9707b9eca7cbf16c6e92f3a`. The commit that adds this file changes nothing outside `.team/reviews/`. Judge on `claude-fable-5-2`, effort medium, the model `.team/team.md` names for the reviewer, read from the session's own record before writing.

## Must fix
- None.

## Should fix
- None.

## Nits
- Nit N1: `index.html:92`, `sv/index.html:94` — the offer link's arrow `→` is part of the link text, so it is read as part of the accessible name; the two bands hide theirs with `aria-hidden`. Wrap it the same way in a later change.
- Nit N2: `sv/index.html:148` — the Person `@id` and `url` on `/sv/` point at `https://transformationbeyond.se/#conny-wadbro`, the English page's anchor. Fine as one stable identity for both pages; say so in a comment if it is touched again.
- Nit N3: the PR body's first line still says that no merge is approved. The owner's later decision (below) supersedes it; text only.
- Nit N4, not this PR: `AGENTS.md` § Team settings calls `pr-check` the ruleset's required check. The repo's ruleset holds no required status check today; the merge workflow's own check on green runs is what gates this merge.

## Process deviations, recorded and not waved through
- **No F5 plan attack.** The plan's risk is human-merge, so Flow 3a asks for a Codex attack on the plan. The Codex connector refused both requests on issue #160 ("Starting coding tasks by mentioning `@codex` on GitHub issues is currently unavailable"), read by me on GitHub. B1 then has the Builder build the plan as it stands, and the plan records that. No plan attack exists and none is claimed. What stood in for it in this review: the whole product diff read against the plan's copy table and the hard rails, and the tests rerun and attacked (below).
- **B4 is not met by its wording.** B4 says "a task that fails twice"; `AGENTS.md` says "the same task twice". The two `@codex fix` orders (M4, M5) were different tasks, each refused once, with the same connector message. Claude then wrote the test change. The response file says this plainly. The owner accepted this specific deviation (reported to me as decided 2026-12-30 21:37 CET); the rule itself is unchanged and B4 is not claimed as met. Why I do not hold it as a finding: the change is 33 added lines in `bin/test-browser.js`, nothing removed, no product file; Codex reviewed that exact commit with no finding; my own counter-tests below show the new checks catch what the old ones let through.
- **The implementation predates the plan** (the plan says so). Nothing here treats the sequence as ex ante.
- The owner's go-ahead to finish and merge #157 to live, for exactly this head and base, was passed to me as the owner's own message of 2026-12-30 21:42 CET. Human-only paths are `none`, so the rulebook asks for no card; the decision is noted because a merge to `master` deploys.

## Evidence
| Acceptance criterion | Shown by (test, command + output, screenshot) | Result |
|---|---|---|
| Founder line and existing LinkedIn link on both home pages, after the heading in DOM and visual order; stable Person id and anchor | Diff read: `index.html:49`, `sv/index.html:51`, JSON-LD `founder` with `@id`. `node bin/test-browser.js` → `ok (1270 checks)`, incl. exact LinkedIn href and `anchorFaults`. Own crops at 1440 and 390 px show the line under the heading. Counter-tests B and C below. | shown |
| First red band, offer link and lower CTA reach the unchanged Cal.com address; mailto fallback without JS; localized visible new-tab note only when a new tab opens | Diff read: `CALCOM_URL` unchanged, three `[data-booking]` links with mailto in markup. Own run of the built site: all three links on `/` and `/sv/` resolve to `https://cal.com/conny-wadbro-impk9g/architecture-review` with `target=_blank` and the localized note; the test's no-JS pass keeps the mailto and no note. Counter-tests A and D. The Cal.com address answered 200 from this environment. | shown |
| Article byline links to the right language's sender anchor; short sender block after unchanged body; 14 articles, two home pages, no content or archive change | `_layouts/beyond-letter.html` diff read (byline href by `page.lang`, aside after `.prose`). Diff touches no file under `_beyond/` or the archives. Own link check on the built site: 269 internal links and anchors on 15 pages, 0 broken, the `#conny-wadbro` targets included. The PR's attachment: 32 full-page screenshots, 16 routes. | shown |
| Targeted regression tests, HTML check, ordinary tests, screenshots at 1440×900 and 390×844, 320 px counter-check; no overflow or invisible booking link; verified link or stated unchecked deviation; independent verification on the last code head | HTML check exit 0; 12 of 12 Python tests `ok`; 1270 of 1270 browser checks (1440, 390, 320 px). `scrollWidth == innerWidth` on every page I opened at 1440 and 390. Screenshot attachment on this head: 32 images, 32 distinct SHA-256, no private identifiers in the comment. This review is the independent verification. Links: see What I checked. | shown, with the stated limits |
| #157 stays draft until the owner explicitly approves ready and merge/publication on the current head; no new tracking, guide or publication in the story | Ready and CI approved by the owner 21:37 CET, merge to live 21:42 CET, both for `3d65677` (reported to me as the owner's own messages). The diff adds no script, tracker, host, page or guide. | shown |

Required checks: `pr-check` run 52825673907, attempt 2, completed success on `3d65677` after ready. The run on the head that carries this file is read before the review is posted.

## Codex findings
- Codex review of `3d65677` (receipt comment 8232521550, summary comment 8232500627: completed, no findings): nothing to rule on. No P0/P1, no M/S, no inline comment.
- No Builder dispute. M4 and M5 are the plan's own numbers from a private review, not Codex findings on this PR; both are closed by `surfaceFaults` and `anchorFaults` (counter-tests below).
- The review that started when the PR was marked ready came from Copilot and ended in a quota error. It is not a Codex review and carries no weight here.

## What I checked
- tests run: `check_html.py` on every `*.html` (exit 0); all 12 `bin/test-*.py` (ok); `node bin/test-browser.js` with Jekyll 3.10 from `.github/pages/Gemfile` → `ok (1270 checks)`.
- tried to break, each in a separate copy of the tree, new test against the test as it stood at `af82f01`:
  - A, `/sv/`: first band loses its booking link, the closing section gets a second one, three in total → new test fails ("first band: 0 booking links; closing band: 2"), old test passes 1246 of 1246.
  - B, `/`: the id `conny-wadbro` moved from the founder line to the `h2` → new fails ("is on <h2>"), old passes.
  - C, `/sv/`: a second element with the id → new fails ("2 elements"), old passes.
  - D, `/`: the offer link removed, a second band link added before `#praktiken` → new fails ("first band: 2; offer: 0"), old passes.
- the test diff since `af82f01`: additions only; no existing check weakened or removed.
- hard rails: price block untouched; the Cal.com URL and the contact address are the same strings as on master, now reachable from two more places, which the ORDER row for 065 covers; `CNAME`, `_config.yml`, workflows and the rulebook untouched; no new host, script or font. "Conny Wadbro, founder/grundare" repeats the founder already named in the page's JSON-LD on master; the sender sentence repeats the page's existing description. No new credential, client, figure or Dignami claim.
- colours: none changed; no contrast check needed beyond the existing palette.
- published output: `bin/`, `.team/` and the review files are excluded by `_config.yml`; the built site has 72 files and none of them.
- scope vs story: within it. Nine files, all named in the plan.
- links: internal 0 broken (above). External: the diff adds two destinations, Cal.com (200 here) and the LinkedIn profile (anonymous requests are refused; checked by the owner in an ordinary logged-in browser). The other external addresses are unchanged by this PR; from the Builder's environment 15 of 42 answered 200, 27 were **not checked** from there. Five known restricted ones were opened by the owner in an ordinary browser on 2026-12-30: four showed the right destination, the Economist page showed the right title at 19:34 CET and an access block later. That is a documented access restriction, not a pass and not a confirmed broken link. I ran no broad external round and bypassed no block.
- not checked: Safari and iOS, a physical phone, a real booking, a full accessibility audit, my own crops at 320 px (the test covers 320), the live site before merge.

Operatör after merge (Team settings): the owner checks the live page; this review's author reads `/` and `/sv/` and one article in each language live once Pages has built.

## Papercuts
2026-12-30 | reviewer | the merge workflow's `pull_request_target` runs end in startup_failure on every PR, so ready or a push alone never starts job `auto` | job `auto` runs on `pr-check`'s completion and on comments instead | open
2026-12-30 | reviewer | `pr-check` has no `ready_for_review` trigger, so B12's "ran after ready" needs a manual rerun | rerun attempt 2 was started by hand before this review | open

— Judge (claude-fable-5-2) on behalf of Conny Wadbro
