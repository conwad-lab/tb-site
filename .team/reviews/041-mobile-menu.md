---
id: 041
verdict: approve
---

# Review 041 — A menu button on mobile

PR: #124 · 2026-11-30 · code head fe8e4ab, response file f38fcd9; branch holds master 037eb86

Merge route: `merge: auto`. No Human-merge path touched: the diff is `index.html`, `sv/index.html`, `_layouts/beyond-base.html`, `assets/menu.js` (new), `assets/site.css`, `bin/test-mobile-menu.py` (new) and the response file. Price, Cal.com URL, contact address, founder claims, footers, `CNAME`, `_config.yml`, `.github/` and `.claude/` unchanged. The Judge merges on its word (CLOUD.md § Judge 5, J9); in this project the merge line follows Conny's yes on a decision card.

## Must fix
- none

## Should fix
- none

## Nits
- Nit: `assets/site.css:33` — the open panel has `padding:4px 16px 20px`, while the header's `.w` inset is wider, so the stacked links sit a few pixels left of the name at 390 px (visible in `home-390-open`). Cosmetic; align the panel's side padding with `.w` in a later row if it bothers anyone.
- Nit: the button keeps the label "Menu"/"Meny" when open. `aria-expanded` carries the state for screen readers, so this is fine; a "Close"/"Stäng" label is optional polish.
- Nit (plan risk 1, accepted in the plan): with a one-row header the hero keeps its old ≤ 860 px top padding, so there is more space above the headline on phones.

## Evidence
| Acceptance criterion | Shown by (test, command + output, screenshot) | Result |
|---|---|---|
| 390×844: name and button on one line; 1440×900 as before | Judge's Playwright on a Jekyll 4.4.1 build of fe8e4ab..f38fcd9: header height 72 px and button 44 px high at y=14 on `/`, `/sv/`, `/beyond/`, `/beyond/en/`; at 1440 the button is hidden, the nav visible, header 72 px (shots `*-1440`). Builder's pixel compare against master's build (PR body) | pass |
| Button toggles `aria-expanded` and the panel; Escape closes, focus back; Tab reaches every link | Same run: click → `aria-expanded="true"`, panel visible; Tab from the button walks `What we do\|How we work\|The review\|Who you get\|& Beyond\|SV\|EN` (Swedish labels on `/sv/` and `/beyond/`); Escape → `"false"`, focus on `.menu-btn`; a link tap closes; a tap on the hero closes; a tap in the panel's empty area keeps it open — on all four pages | pass |
| Without JavaScript the links show as today | `javaScriptEnabled:false` at 390: button hidden, 5 nav links and SV \| EN visible on all four pages (shots `*-390-nojs`) | pass |
| One same-origin script, no third-party script or font; AA contrast | `assets/menu.js`, deferred, no `http`; no new host in the diff; `#F8F6F1` on `#0C2233` computed 15.0:1 (button text, border and panel) | pass |
| Screenshots 390 closed/open on four pages, 1440; Test before commit green | `check_html.py` exit 0; all eight `bin/test-*.py` ok; Builder's 24 shots on `evidence/041-screenshots` (84d2524) and the Judge's own 16 shots | pass |
| Judge N2 on 040: English issue's "& Beyond" → `/beyond/en/` | Built `/beyond/2026-48-anthropic-interviewed-58-companies/`: `<a href="/beyond/en/">`; Swedish issue keeps `/beyond/` | pass |
| Price, Cal.com URL, contact address, founder claims, CNAME unchanged | `git diff origin/master...pr124` touches none of them; `bin/test-mobile-menu.py` check f pins the first three | pass |
| Judge N3 on 040 (folded in via the plan): larger tap targets on phones | Panel links measured 52 px high, SV and EN 44×44, button 44 px high | pass |

## Codex findings
- Codex review on fe8e4ab: "Didn't find any major issues". Review state on f38fcd9 (the response-file commit): completed, no findings. Nothing to rule on.
- Builder: no disputes.

## What I checked
- tests run: `check_html.py` over every `*.html` (exit 0); `bin/test-*.py` ×8 ok; Jekyll 4.4.1 build; Playwright Chromium at 390×844 (closed, open, keyboard, outside tap, inside tap, link tap, no JS) and 1440×900 on the four pages; same-origin link check on the six built pages: 14 distinct URLs plus `/assets/menu.js`, all 200. External hosts (cal.com, dignami.com, mondmodel.com, r2.dev, substack, Google Fonts) **not checked**: this session's network blocks them.
- tried to break: tap inside the open panel's padding (stays open — the outside-close guard uses `menu.contains`); Escape with the panel closed (no focus jump: guarded by `aria-expanded`); pages that load `site.css` but not the script (`404.html`, `/prenumerera/`, issue pages): `.menu-btn{display:none}` keeps them as before and `js-menu` is never set; duplicate `id="site-menu"` in the layout (two blocks, but only one renders per page, via `{% if en %}`); desktop `display:contents` keeps the `nav` landmark.
- scope vs story: matches the story and plan; the outside-tap close is the Judge's note on plan 041, done by a second Codex CLI order and pinned by `bin/test-mobile-menu.py` check d. No change outside May touch.

## Papercuts
2026-11-30 | reviewer | Jekyll not installed in the Judge container | `gem install jekyll -v 4.4.1` | open

— Judge (Claude) on behalf of Conny Wadbro
