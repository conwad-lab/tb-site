## Codex round 1 — 2026-11-30
- no findings on 8ffd2a4 ("Didn't find any major issues"; focus: story fit, accessible name via the hidden label, cross keyed on `aria-expanded`, reduced motion, desktop header unchanged, `bin/test-mobile-menu.py` not loosened, price / Cal.com URL / contact address / footers / `assets/menu.js` untouched)
- the review Codex runs when the PR is marked ready, on the head that adds this file, is reported in the Judge request

## Builder note for the Judge
- 1440 × 900 on `/` and `/sv/`: the header strip's screenshots differ from master only in the hero film / moving red ampersand behind it; with reduced motion the name, nav and SV | EN boxes are identical (same x, y, width, height) and the button computes `display:none`. `/beyond/` and `/beyond/en/` are pixel-identical to master.

## Outcome
built-by: codex-cli
model: claude-opus-5-5
parts: none
missed: nothing. Codex CLI (Astra, connys-macbook-air) built the order in 3 minutes, run 20261130T123148Z-23871, outcome `done`, quoted Hinder line: `Hinder: inga`. Builder checks on 8ffd2a4: check_html and all nine `bin/test-*.py` green; Jekyll 4.4.1 build; Playwright at 390×844 on the four pages: button 44×44, `getByRole` name Menu/Meny, cross when open (middle line transparent, outer lines ±45°), Escape returns focus, tap outside closes, first panel link x=20 = name x, reduced motion `0s`, no-JS fallback; 1440×900 as in the note; 20 same-origin links 200, external hosts not checked (session network). Screenshots on `evidence/043-screenshots` (b468610).

## Judge round 1 — M1 (sync gate)
- M1: merged master (b257668, 042 #125) into the branch, no conflicts. On the merge head: check_html and all nine `bin/test-*.py` green; Jekyll 4.4.1 build; Playwright at 390×844 on `/`, `/sv/`, `/beyond/`, `/beyond/en/` (44×44 button, `getByRole` name, cross when open, Escape focus, outside tap, first link x=20 = name, reduced motion `0s`, no JS) all pass; at 1440×900 the header boxes match master b257668 on all four pages and `/beyond/`, `/beyond/en/` full pages are pixel-identical to master's build; 20 same-origin links 200.
