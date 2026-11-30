## Codex round 1 — 2026-11-30
- no findings on fe8e4ab ("Didn't find any major issues"; focus: story fit, `assets/menu.js` outside-tap and Escape behaviour, no-JS fallback, desktop header unchanged, price / Cal.com URL / contact address / footers / `404.html` / `prenumerera/` untouched)
- the review Codex runs when the PR is marked ready, on the head that adds this file, is reported in the Judge request

## Builder note for the Judge
- Judge note on plan 041 (the open panel did not close on a tap outside it) is fixed by a second Codex CLI order on #123 (comment 7274700190): a document click listener in `assets/menu.js` closes the panel when the click is outside both the panel and the button, and `bin/test-mobile-menu.py` check d requires it. Builder's Playwright run on fe8e4ab: a click on the hero closes the panel on all four pages; a click on the panel's empty area keeps it open.

## Outcome
built-by: codex-cli
model: claude-opus-5-5
parts: none
missed: the outside-tap close was not in the plan's work order (it came as the Judge's note when the plan merged), so it took a second order. Codex CLI (Astra, connys-macbook-air) built the order in 3 minutes (run 20261130T093539Z-48853) and the fix in 2 minutes (run 20261130T094855Z-62281), both `done`, quoted Hinder line both times: `Hinder: inga`. Builder checks on fe8e4ab: check_html and all eight `bin/test-*.py` green; Jekyll 4.4.1 build; Playwright at 390×844 on `/`, `/sv/`, `/beyond/`, `/beyond/en/` (closed, open, `aria-expanded`, Enter/Space, Escape with focus back on the button, Tab through all seven panel links, tap outside, no JS) and 1440×900 (header identical to master's build); panel links 52 px high, SV and EN 44×44; contrast 15.0:1; English #1 issue "& Beyond" → `/beyond/en/`; 20 same-origin links 200, external hosts not checked (session network). Screenshots on `evidence/041-screenshots` (84d2524).
