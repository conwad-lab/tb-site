# Response 064 — Artiklar och & Beyond som två ingångar

## Judge round 1 — 2026-12-28
- S1 — fixed. `_includes/column-art.html` no longer falls back to the cover. A column shows `illustration:` or its motif, and otherwise uses the `no-art` layout on the articles page and the home page. `README.md` says so. The fixture columns in `bin/test-home-editorial.py` now have a cover but no motif; with the old include the test fails on all four pages.
- N1 — fixed. The gap between menu entries is 16 px from 861 to 960 px. One row, nothing broken, at 861, 870, 900, 930, 960, 961, 1000 and 1280 in both languages.
- N2 — fixed. The build test fails when a letter's title does not end with its number. Tried with "#4" removed from a copy.
- N3 — not changed. A key in the column's front matter means changing a content file, which this story leaves alone.
- N4 — the commit with these fixes carries the trailer. The first commit keeps its message, since the branch is not force-pushed.

All twelve `bin/test-*.py` and `check_html.py` pass again. No text in `_beyond/` changes.
