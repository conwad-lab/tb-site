---
id: 064
verdict: approve
---

# Review 064 — Artiklar och & Beyond som två ingångar

PR: #155 · 2026-12-28 · round 2 · code head 5dc2133 (round 1: ca456cd, request-changes)

**Not a merge request.** The PR stays a draft until Conny decides on the merge. No Must or Should fix is open.

## Must fix
- none

## Should fix
- none open
- S1 (round 1) `_includes/column-art.html` — a column without `illustration:` showed its whole cover. Fixed in 5dc2133: the fallback is gone, and such a column uses the `no-art` layout. Rendered with a newer column that has a cover, on `/sv/artiklar/` and the home page at 1280 and 390: no picture, no empty field. The new test fails with the old include.

## Nits
- N1 `assets/site.css:32` — the menu is on one row from 864 px. In English it still wraps at 861 to 863 px, together with the name; Swedish does not. The response says one row at 861 in both languages; that does not hold in my render. Three pixels, nothing cut off.
- N2 — fixed in 5dc2133: the build test fails when a letter's title does not end with its number.
- N3 `_includes/column-art.html:4` — the motif is still chosen by a folder name. Left for a later story, since a front matter key changes a content file.
- N4 — the new commit has the trailer; the first one keeps its message, which is right without a force-push.

## Evidence
| Acceptance criterion | Shown by (test, command + output, screenshot) | Result |
|---|---|---|
| Two menu entries, both languages | Menu read on every page type at 1440 and 1280, and the opened mobile menu at 390 on five pages; `aria-current` on the right entry | met |
| Newest published column leads, earlier ones below, no empty list | Built pages: 20 December leads in both languages; Swedish has no earlier list, English lists 6 December | met |
| & Beyond shows only numbered letters, number in its own column | Built pages: #4 leads, then #3, #2, #1, both languages | met |
| Newest text takes over; drafts stay hidden | Fixture build with a newer column, a letter #5 and a hidden draft #6: both newer texts lead on the home page and their own page, the draft's title is in no built file | met |
| The column's picture | Ring motif matches the published cover's geometry and colours. Another column shows no picture unless it has `illustration:` | met |
| Home page otherwise unchanged | Offer, cases, method, starting point: pixel-identical to master at 1440 and 390 in both languages. Contact and footer: same markup, only sub-pixel text rendering differs because they sit lower | met |
| Published texts unchanged | No file in `_beyond/` in the diff. Built letters differ from master only in the menu; columns also in the back link and topic links | met |
| Old addresses and anchors | No page and no `id` lost. `/beyond/#alla`, `#all` and all topic anchors land in view and filter correctly in both languages. Every internal link and anchor in the build resolves | met |
| Language switch, canonical, hreflang, RSS | New pages point to themselves, each other and x-default. `beyond/feed.xml` identical to master. The sitemap gains two addresses and loses none | met |
| Subscription and booking, nothing submitted | Form action, method, field name and label read in both languages; Cal.com address unchanged | met |
| Mobile order | 390: title, lead and link before the picture and before the form | met |
| Overflow, pictures, focus, contrast | No sideways scroll at 320, 390, 700, 768, 861, 900, 1000, 1100, 1280, 1440. No broken picture. 3 px focus outline on every stop. Text at least 5.38. The red ampersands in the & Beyond headings are 4.42 (48 px on beige) and 3.02 (128 px on navy), above the 3.0 that WCAG AA asks of large text | met |
| Required check | `pr-check` success on 5dc2133; all twelve `bin/test-*.py` and `check_html.py` exit 0; the head contains `origin/master` (6cebadd) | met |
| No merge, no deploy | Draft; not marked ready; no workflow, permission, `_config.yml` or `CNAME` change | holds |

## Codex findings
- None. No Codex or Gemini review has been requested on this PR, so § Judge 5 (c) does not hold. Which review the merge needs is Conny's decision.

## What I checked
- round 2: read the whole difference from round 1. The built site differs from round 1 only in `assets/site.css` and the build time in the feed, so the evidence above from round 1 still holds. Re-run on 5dc2133: all tests, both builds, the menu from 861 to 1280 on six pages, and the case behind S1.
- tests run: all `bin/test-*.py`, Jekyll builds of master, the head and a fixture, Chromium at the widths above.
- tried to break: a newer column with a cover, a newer letter, a hidden draft, menu widths between the breakpoints.
- scope vs story: the diff stays inside the story. Removed from view, as the PR says: week numbers and topic labels in the lists, the always-visible topic filter, and the RSS link beside the Swedish form (it stays in the footer).
- not checked: browsers other than Chromium, a real phone, a screen reader, a real subscription or booking, production.
- for the merge step: with `Auto-merge: agreed`, marking this PR ready can lead to a merge without a further step. Nobody marks it ready before Conny's yes.

## Papercuts
-

— Judge (Claude) on behalf of Conny Wadbro
