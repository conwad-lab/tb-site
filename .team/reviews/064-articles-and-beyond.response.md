# Response 064 — Artiklar och & Beyond som två ingångar

## Judge round 1 — 2026-12-28
- S1 — fixed. `_includes/column-art.html` no longer falls back to the cover. A column shows `illustration:` or its motif, and otherwise uses the `no-art` layout on the articles page and the home page. `README.md` says so. The fixture columns in `bin/test-home-editorial.py` now have a cover but no motif; with the old include the test fails on all four pages.
- N1 — fixed. The gap between menu entries is 16 px from 861 to 960 px. One row, nothing broken, at 861, 870, 900, 930, 960, 961, 1000 and 1280 in both languages.
- N2 — fixed. The build test fails when a letter's title does not end with its number. Tried with "#4" removed from a copy.
- N3 — not changed. A key in the column's front matter means changing a content file, which this story leaves alone.
- N4 — the commit with these fixes carries the trailer. The first commit keeps its message, since the branch is not force-pushed.

All twelve `bin/test-*.py` and `check_html.py` pass again. No text in `_beyond/` changes.

## External review of 1c5f5a2 (NO-GO, two findings) — 2026-12-28
- M1 — fixed. Every topic anchor on `/insights/` and `/sv/artiklar/` sat in the newest column. `_includes/column-anchors.html` now puts each anchor in the newest column that has the topic; a topic without a column gets none. `/insights/#ai-in-practice` lands at "When does my second brain become ours?", also by way of `/beyond/en/#ai-in-practice`. All anchors are kept.
- M2 — fixed. `assets/menu.js` closes the open menu when focus lands outside the menu and its button, and does not move the focus.
- S1 — `bin/test-home-editorial.py` (in `pr-check`) checks which column each anchor sits in, for the real texts and with made-up newer columns. `bin/test-browser.js` is new: it follows every topic link and tries the menu in Chromium. Both fail on the code before the fixes. The browser test also fails when the menu takes the focus back; the build test also fails when a topic without a column gets an anchor.
- Limits: on a wide screen the articles page is too short for an article far down to reach the top, so the newest column stays partly in view above it. The browser test is not in `pr-check`, since no workflow changes here.
