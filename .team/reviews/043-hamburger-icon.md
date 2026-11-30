---
id: 043
verdict: approve
---

# Review 043 — A hamburger icon for the mobile menu

PR: #128 · 2026-11-30 · head f209276 (code 8ffd2a4 + response file); branch holds master 1f9c56b

Merge route: `merge: auto`. No Human-merge path touched: the diff is the button line in `index.html`, `sv/index.html` and both archive headers in `_layouts/beyond-base.html`, three added lines in `assets/site.css`, `bin/test-mobile-menu.py` (button strings only), the new `bin/test-menu-icon.py` and the response file. `assets/menu.js`, price, Cal.com URL, contact address, founder claims, footers, `CNAME` and `_config.yml` unchanged. The Judge merges on its word (CLOUD.md § Judge 5, J9); in this project the merge line follows Conny's yes on a decision card.

## Must fix
- M1 sync gate (CLOUD.md § Judge 5, J8) — story 042 merged to master as b257668 (#125) after this branch was cut, and it changes `_layouts/beyond-base.html`, `beyond/index.html` and `beyond/en/index.html`, the same layout this PR edits. The head does not contain master (`git merge-base --is-ancestor origin/master df15366` fails). Fix: merge master into `feat/043-hamburger-icon`, rerun Test before commit, every `bin/test-*.py` and the 390/1440 Playwright pass on `/beyond/` and `/beyond/en/`, then ask for the Judge again. Everything else in this review stands; with M1 fixed and the checks green on the new head, this is an approve.

## Should fix
- none

## Nits
- Nit: in the open panel the SV and EN targets are 44 px wide with the text centred (041's rule), so "SV" starts about 10 px right of the nav links' left edge. The boxes themselves start at the aligned edge; only the glyphs are inset. Leave as is unless it bothers anyone.
- Nit: `agent-team-auto` has one cancelled duplicate run on f209276 next to a successful one; it is not the required check (`pr-check` is, and it is green).

## Evidence
| Acceptance criterion | Shown by (test, command + output, screenshot) | Result |
|---|---|---|
| Button content is `<span class="menu-ico" aria-hidden="true"></span><span class="vh">Menu/Meny</span>`, attributes unchanged | Diff of the four button lines; `bin/test-menu-icon.py` a–c and `bin/test-mobile-menu.py` ok | pass |
| Icon in CSS only: three 2 px × 20 px lines in `var(--on-blue)`, centred in a 44 × 44 button with the 1 px white border | Judge's Playwright on a Jekyll 4.4.1 build: button 44 × 44 at x=326, y=14 on all four pages; `.menu-ico` background `rgb(248, 246, 241)` (= `--on-blue`); header shot `home-390-closed` shows ☰ in the white frame; no new file under `assets/`, `assets/menu.js` unchanged (`bin/test-menu-icon.py` e–f) | pass |
| Cross when `aria-expanded="true"`, lines when `"false"`; animation off under reduced motion | Open: middle line transparent, `::before` `matrix(.707,.707,-.707,.707,0,6)`, `::after` `matrix(.707,-.707,.707,.707,0,-6)` (shot `sv-390-open` shows ×); Escape → `"false"`, focus on `.menu-btn`; outside tap closes; with `reducedMotion:'reduce'` the icon's `transition-duration` is `0s` | pass |
| Accessible name "Menu"/"Meny" | `getByRole('button', {name})` finds exactly one button: "Menu" on `/` and `/beyond/en/`, "Meny" on `/sv/` and `/beyond/` | pass |
| Panel side padding equals `.w`, first link lines up with the name at 390 px | First `#site-menu nav a` left = 20 px, `.top .name` left = 20 px, on all four pages (master: 16 vs 20) | pass |
| 1440 × 900 unchanged; no-JS at 390 shows the links | At 1440 `.menu-btn` computes `display:none` and the nav is visible on all four pages; every added rule sits under `max-width:860px` except `.vh`, which only styles a span inside the hidden button. No-JS at 390: button hidden, 5 nav links visible | pass |
| `bin/test-mobile-menu.py` follows the markup with no check removed; `bin/test-menu-icon.py` green; Test before commit and the other tests green | Diff of `bin/test-mobile-menu.py`: two string replacements, same checks and counts; `check_html.py` exit 0; all nine `bin/test-*.py` ok | pass |
| Price, Cal.com URL, contact address, founder claims, CNAME unchanged; no new script, font or host | Diff touches none of them; `bin/test-menu-icon.py` g; no `http` or `url(` added | pass |

## Codex findings
- Codex review on 8ffd2a4: "Didn't find any major issues". Review state on f209276: completed, no findings. Nothing to rule on.
- Builder: no disputes.

## What I checked
- tests run: `check_html.py` over every `*.html` (exit 0); `bin/test-*.py` ×9 ok; Jekyll 4.4.1 build; Playwright Chromium at 390 × 844 (closed, open, Escape, outside tap, accessible name, alignment, reduced motion, no JS) and 1440 × 900 on `/`, `/sv/`, `/beyond/`, `/beyond/en/`. External hosts not checked (session network); the same-origin link set is unchanged from 041, where all returned 200.
- tried to break: the hidden label must stay in the accessibility tree (clip, not `display:none`) — `getByRole` finds it; the padding override comes later at equal specificity, so 4 px top and 20 px bottom from 041 stay; `.vh` is a new global class with no other user on master; the cross depends only on the attribute `assets/menu.js` already sets, so no script change was needed.
- scope vs story: matches story 043 and its plan; the hero padding (nit 3 on 041) is out of scope as the story says.

## Round 2 — 2026-11-30, head 36d9f96
- M1 (sync gate): valid — fixed. The Builder merged master b257668 (042) into the branch; `git merge-base --is-ancestor origin/master 36d9f96` holds. The diff from my round-1 head 2291850 is exactly 042's files plus three lines in the response file; nothing of 043 changed.
- Rerun on 36d9f96: `check_html.py` exit 0; all nine `bin/test-*.py` ok; Jekyll 4.4.1 build; the same Playwright pass on all four pages: button 44 × 44 found by name, cross on open, panel link x=20 = name x=20, Escape returns focus, outside tap closes, reduced motion `0s`, 1440 button `display:none` with nav visible, no-JS shows 5 links. Codex review state on 36d9f96: completed, no findings. `pr-check` and `agent-team-auto` green.
- Verdict: approve.

## Papercuts

— Judge (Claude) on behalf of Conny Wadbro
