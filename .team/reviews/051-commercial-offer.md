---
id: 051
verdict: request-changes
---
<!-- verdict: approve | request-changes | escalate — the board reads this line from the PR branch. Keep it current on re-review. -->

# Review 051 — Nytt huvudlöfte på startsidorna

PR: #150 · 2026-12-22 · reviewed head a836712f279402bdee578b25b7dab84f6950da72

The pages themselves hold: every acceptance criterion is met on the built site (Evidence below). One criterion has no working test, and Codex has not reviewed this head. Risk is human-merge (price removed, founder claims), so this PR cannot merge on agreement until both are settled.

## Must fix
- **M1** `bin/test-home-offer.py:13-15` and `:126-129` — the trace search reads the raw source, so URL-encoded text is not seen. Changing `index.html:101` back to `subject=AI%20Value%20Review` leaves the test at exit 0 (I ran it). The story names the mailto subject in criterion 2, and the PR body says this test covers the criterion, so the stated behaviour has no test. · Decode `href` values (`urllib.parse.unquote`) before the `OLD` search, and assert the two subjects (`Introductory call`, `Inledande samtal`).

## Should fix
- none

## Nits
- Nit: `bin/test-home-offer.py:103` — the copy comparison removes all whitespace, so a dropped space (`promise.That includes`) passes (I ran it). Collapsing whitespace to one space would hold "ordagrant" fully. The rendered text is verbatim today.
- Nit: `_layouts/beyond-base.html:57` / `index.html:39` — "One way to start" is longer than "The review": at 861–870 px the English header has 10 px between the firm name and the menu (24 px on master). No overlap at any width from 700 to 1000 px.
- Nit: `index.html:39`, `sv/index.html:41` — the unchanged label "What we do" / "Vad vi gör" now leads to "Business first, with AI as support" / "Affären först, AI som stöd".
- Nit: `README.md:5` and `:11` still describe the "Architecture Review offer block" and a sample-PDF link (a dated deploy note; the file is on Docs to verify).
- Nit: `.team/reviews/051-screenshots/` adds 7.1 MB; the four "before" images are 0.9–1.8 MB each.

## Evidence
| Acceptance criterion | Shown by (test, command + output, screenshot) | Result |
|---|---|---|
| 1. Approved text verbatim, in order, `/` and `/sv/` | Jekyll build of the head (github-pages image), `main.innerText` in Chromium compared line by line with the story's two text blocks: 21 of 21 paragraphs as whole lines, in order, on both pages at 1440×900 and 390×844. Other visible lines in `<main>`: the ampersand, the tag line, the arrows and the unchanged letter cover. `bin/test-home-offer.py` → `ok` | met |
| 2. No trace of the replaced offer | `grep -rIi` over the whole built site for `AI Value Review`, `75 000`/`75000`, `genomlysning`, `scoping`, `fixed price`, `fast pris`, `makesOffer`, `sample memo`, `Who you get`, `Vem du får`: no hit. Title, description, OG tags and JSON-LD read from the DOM; JSON-LD parses, no `makesOffer`. mailto subjects `Introductory%20call`, `Inledande%20samtal`. Share image opened: firm name only, 1200×630, same URL. Archive menus in `/beyond/` and `/beyond/en/` carry the new labels. Test gap: M1 | met on the page; test missing (M1) |
| 3. Old anchors | Fresh page load per anchor, both sizes: `#praktiken`, `#arbetssatt`, `#review`, `#efter`, `#grundaren`, `#darfor`, `#beyond`, `#kontakt` exist once and are in view on both pages; `#skane` on `/sv/` (footer line). No duplicate ids | met |
| 4. Unchanged | `diff -rq` of master's build against the head's: only `index.html`, `sv/index.html`, `beyond/index.html`, `beyond/en/index.html` (menu line only), `assets/site.css`, `assets/og-1200x630.png`. Letters, feed, sitemap, `/prenumerera/`, 404, `CNAME`, `_config.yml` identical. Cal.com URL and contact address unchanged in both pages; footer and scripts differ from master only by `id="skane"` and the JSON-LD offer. Archive, letter, subscribe and 404 pages: computed layout and full-page pixels identical to master at both sizes (menu text masked) | met |
| 5. Look, no horizontal scroll, band on first screen | Screenshots read at both sizes for both pages. `scrollWidth` = viewport at 1440, 390 and 320. Top of the booking band: 774 of 900 px (both), 731 (en) and 726 (sv) of 844 px. Film, ampersand, bands, palette and typefaces present. Removed CSS classes: none is used by any built page | met |
| 6. Links | Internal targets all exist in the build. `cal.com/…/architecture-review` 200, `www.dignami.com/en` 200, Google Fonts stylesheet 200. The home pages hold no LinkedIn link | met |
| Hard rails | Price removal and founder claims: ORDER row 051 (`.team/ORDER.md:87`, Conny 2026-12-22) and the story's source section. No degree, client or employer named. Dignami wording: footer link only, unchanged | met |
| Accessibility | Contrast of every text colour on its background, computed in the browser: 5.38 (band), 14.67 (fog section), 16.53, 15.05, 10.66; hero text on the red ampersand 4.9 at 21 px. One h1, h2 for each section. Keyboard walk: 21 stops in reading order, each with the 3 px focus ring | met |
| Required check | `gh pr checks 150`: `pr-check` pass on a836712. Test before commit: exit 0. All ten `bin/test-*.py`: exit 0 | met |

## Codex findings
- No finding to rule on. The `@codex review` on a836712 failed: Codex's summary says "We couldn't complete this review" and its reply says the usage limit for code reviews is reached. No Codex review has finished on this head, so § Judge 5 (c) does not hold and § Human approval applies: the PR waits.
- No `.team/reviews/051-commercial-offer.response.md` on the branch yet; its Outcome is due before the next Judge request.

## What I checked
- tests run: Test before commit, all `bin/test-*.py`, Jekyll builds of master and the head, Playwright (Chromium) at 1440×900 and 390×844 with full-page screenshots after scrolling to the bottom, anchors, link check, contrast, focus order, the mobile menu opened on `/`, `/sv/` and `/beyond/en/`.
- tried to break: ten mutations of `bin/test-home-offer.py`'s inputs (eight caught; M1 and the whitespace nit not); widths 320, 768 and 700–1000 px in 5 px steps for the header; removed CSS classes against every built page; the include's other users (none); inbound `#` links from the archive.
- scope vs story: the diff stays inside the plan's file list. The removed sections are the ones the plan names.
- not checked: production after deploy and social-network caches of the share image; browsers other than Chromium; a screen reader; the Cal.com event's own title ("Architecture Review — intro call" per the PR body, Conny's to change); the sample PDF still on R2.

## Papercuts
- 2026-12-22 | reviewer | Codex review of the head failed on the usage limit, so no attacker findings existed to rule on | reviewed the whole diff without them and recorded the state | open

<!-- The Coder answers in .team/reviews/051-commercial-offer.response.md: one line per M/S point, `fixed in <sha>` or `disputed — <reason>`. -->

— Judge (Claude) on behalf of Conny Wadbro
