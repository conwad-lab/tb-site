---
id: 064
verdict: request-changes
---

# Review 064 — Artiklar och & Beyond som två ingångar

PR: #155 · 2026-12-28 · code head ca456cd

**Not a merge request.** The PR stays a draft until Conny decides on the merge. One Should fix is open. The content that is published today renders correctly.

## Must fix
- none

## Should fix
- S1 `_includes/column-art.html:6-7` — a column without `illustration:` falls back to its whole cover image. · Column covers are made as title cards: they carry the & Beyond mark, the title and the lead. The next column would therefore show its title twice side by side, put the letter's mark on the articles page, and sit as a small card in the navy field (a third of its height at 1280). It is hidden today only because the ring motif is tied to one path (`contains "/kronika-leverera/"`), so the fault appears with the next column. Reproduced in a fixture build with a newer column that has a cover: `/sv/artiklar/` and the home page, 1280 and 390. · Suggested fix: drop the last branch, so that a column shows a picture only through `illustration:` or the ring motif, and otherwise uses the existing `no-art` layout. Say so in `README.md:36`, and add a column with a cover but no motif to `bin/test-home-editorial.py`.

## Nits
- N1 `_layouts/beyond-base.html`, `index.html`, `sv/index.html` — the sixth menu entry wraps the desktop menu to two rows from 861 px to about 880 px in Swedish and about 920 px in English. On master it is one row at every desktop width. Nothing is cut off. A smaller gap in that range, or a higher breakpoint for the mobile menu, solves it.
- N2 `_includes/letters-page.html` — a letter whose title has no "#N" gets an empty number cell. All eight letters have one today; a build test for it would keep it so.
- N3 `_includes/column-art.html:5` — the motif is chosen by a folder name inside a path. A key in the column's front matter would be clearer, but that changes a content file, so it is left for a later story.
- N4 the commit has no `Seat:` trailer.

## Evidence
| Acceptance criterion | Shown by (test, command + output, screenshot) | Result |
|---|---|---|
| Two menu entries, both languages | Menu read on every page type at 1440 and 1280, and the opened mobile menu at 390 on five pages; `aria-current` on the right entry | met |
| Newest published column leads, earlier ones below, no empty list | Built pages: 20 December leads in both languages; Swedish has no earlier list, English lists 6 December | met |
| & Beyond shows only numbered letters, number in its own column | Built pages: #4 leads, then #3, #2, #1, both languages | met |
| Newest text takes over; drafts stay hidden | Fixture build with a newer column, a letter #5 and a hidden draft #6: both newer texts lead on the home page and their own page, the draft's title is in no built file | met |
| The column's picture | Ring motif matches the published cover's geometry and colours. With another column the whole cover shows | **not met, S1** |
| Home page otherwise unchanged | Offer, cases, method, starting point: pixel-identical to master at 1440 and 390 in both languages. Contact and footer: same markup, only sub-pixel text rendering differs because they sit lower | met |
| Published texts unchanged | No file in `_beyond/` in the diff. Built letters differ from master only in the menu; columns also in the back link and topic links | met |
| Old addresses and anchors | No page and no `id` lost. `/beyond/#alla`, `#all` and all topic anchors land in view and filter correctly in both languages. Every internal link and anchor in the build resolves | met |
| Language switch, canonical, hreflang, RSS | New pages point to themselves, each other and x-default. `beyond/feed.xml` identical to master. The sitemap gains two addresses and loses none | met |
| Subscription and booking, nothing submitted | Form action, method, field name and label read in both languages; Cal.com address unchanged | met |
| Mobile order | 390: title, lead and link before the picture and before the form | met |
| Overflow, pictures, focus, contrast | No sideways scroll at 320, 390, 700, 768, 861, 900, 1000, 1100, 1280, 1440. No broken picture. 3 px focus outline on every stop. Text at least 5.38. The red ampersands in the & Beyond headings are 4.42 (48 px on beige) and 3.02 (128 px on navy), above the 3.0 that WCAG AA asks of large text | met |
| Required check | `pr-check` success on ca456cd; all twelve `bin/test-*.py` and `check_html.py` exit 0; the head contains `origin/master` (6cebadd) | met |
| No merge, no deploy | Draft; not marked ready; no workflow, permission, `_config.yml` or `CNAME` change | holds |

## Codex findings
- None. No Codex or Gemini review has been requested on this PR, so § Judge 5 (c) does not hold. Which review the merge needs is Conny's decision.

## What I checked
- tests run: all `bin/test-*.py`, Jekyll builds of master, the head and a fixture, Chromium at the widths above.
- tried to break: a newer column with a cover, a newer letter, a hidden draft, menu widths between the breakpoints.
- scope vs story: the diff stays inside the story. Removed from view, as the PR says: week numbers and topic labels in the lists, the always-visible topic filter, and the RSS link beside the Swedish form (it stays in the footer).
- not checked: browsers other than Chromium, a real phone, a screen reader, a real subscription or booking, production.
- for the merge step: with `Auto-merge: agreed`, marking this PR ready can lead to a merge without a further step. Nobody marks it ready before Conny's yes.

## Papercuts
-

— Judge (Claude) on behalf of Conny Wadbro
