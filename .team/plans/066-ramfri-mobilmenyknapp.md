---
id: 066
verdict: plan
---

# Plan 066 — Ramfri mobilmenyknapp

Story: `.team/backlog/066-ramfri-mobilmenyknapp.md`

## Approach
En deklaration byts och en regel läggs till på en enda rad i `assets/site.css` (rad 35 på master `36cca32b6d3664fd5a17de1e056c5ce210a0f532`), exakt som den kandidat Conny beställde 2026-12-31. Fokusringen återanvänder ordagrant sajtens befintliga (`site.css` rad 15 och 70, `.motion:focus-visible`), så ingen ny färg och inget designval. En ny beroendefri testfil under `bin/` låser raden. Alla sidor som har menyknappen laddar `site.css` via `_includes/site-head.html`; knappen stylas bara där.

Copy: none. Touches price block: no. Booking CTA: no. Footer: no. Hard rails: none touched. Human-merge paths, Adversarial paths: none in Files, so no plan attack (F5).

## Estimate
size: S
risk: plain
files: 2
codex-rounds: 1
builder: codex-cli — `.team/team.md` says the host poller lists tb-site; every step is exact text and the Proof is a dependency-free Python file the poller can run
codex-model: sol — S plain
model: light — Codex builds

## Files
- `assets/site.css` — rad 35 only: frame removed from `.js-menu .menu-btn`, keyboard focus ring added.
- `bin/test-menu-button-frameless.py` — new, permanent regression check (not published: `_config.yml` excludes `bin`).

## Work order
```text
Goal: remove the 1 px frame from the mobile menu button and give it the site's existing keyboard focus ring, by changing exactly one line of assets/site.css, and add one regression test file.
May touch:
assets/site.css
bin/test-menu-button-frameless.py
Steps:
1. assets/site.css, the one line that starts "@media(max-width:900px){.js-menu .top{flex-wrap:nowrap;" (line 35). Replace the substring
   background:transparent;border:1px solid var(--on-blue);border-radius:0;cursor:pointer}
   with
   background:transparent;border:0;border-radius:0;cursor:pointer}.js-menu .menu-btn:focus-visible{outline:3px solid var(--white);outline-offset:2px;box-shadow:0 0 0 8px var(--black)}
   Nothing else on that line and no other line changes. No added newline, no reformatting. If the old substring does not occur exactly once in the file, stop and list it under Hinder.
2. Create bin/test-menu-button-frameless.py: Python 3, standard library only, same shape as bin/test-menu-icon.py (reads files relative to the repo root, collects failures, prints them and exits 1, else prints "ok"). It reads assets/site.css and checks:
   a. exactly one occurrence of ".js-menu .menu-btn{display:inline-flex;align-items:center;min-height:44px;padding:0 16px;font:inherit;font-size:15px;font-weight:600;color:var(--on-blue);background:transparent;border:0;border-radius:0;cursor:pointer}.js-menu .menu-btn:focus-visible{outline:3px solid var(--white);outline-offset:2px;box-shadow:0 0 0 8px var(--black)}.js-menu .menu{display:none;"
   b. zero occurrences of "border:1px solid var(--on-blue)"
   c. exactly one occurrence of ".js-menu .menu-btn:focus-visible"
   d. still present: ".js-menu .menu-btn{justify-content:center;width:44px;height:44px;padding:0}", ".menu-btn{display:none}", ".js-menu .menu.open{display:flex}" and ".motion{position:absolute;top:calc(96px + env(safe-area-inset-top,0px));right:max(var(--pad),env(safe-area-inset-right,0px));z-index:2;display:grid;place-items:center;width:40px;height:40px;padding:0;color:var(--on-blue);background:rgba(12,34,51,.5);border:1px solid rgba(248,246,241,.5);border-radius:50%;cursor:pointer}"
   e. the line that contains ".js-menu .menu-btn:focus-visible" starts with "@media(max-width:900px){"
3. Run the Proof command and python3 bin/test-menu-icon.py, bin/test-mobile-menu.py, bin/test-hero-motion.py; say which ran. A red one that this change did not cause: list it under Hinder, do not edit it.
Proof: bin/test-menu-button-frameless.py — python3 bin/test-menu-button-frameless.py
Must not: commit or push; touch any file not under May touch; add dependencies; change tests to make them pass; change any HTML, script, copy, colour variable, other CSS rule or the .motion pause button; add a .team/PAPERCUTS.md line outside May touch (report the papercut under Hinder instead).
```

## Tests
- Poller: **Test before commit** (HTML check) and the Proof.
- Builder (Coordinator under [B15] unless a Builder is started) and Judge, each on the PR head, own run: HTML check; Playwright at 1440×900 and 390×844 on `/`, `/sv/`, `/insights/`, `/sv/artiklar/`, `/beyond/`, `/beyond/en/` from a Jekyll build, full-page screenshots after scrolling, attached to the PR; every link 200 (mail links excluded; a blocked URL is listed as not checked). Menu at 390: no border on the closed and the open button, hit area 44 × 44, open/close, Escape returns focus, Enter opens, focus ring shown on keyboard focus and not after a pointer tap, no-JS shows the links and no button; 900/901 px boundary; 1440 header identical to master. `node bin/test-browser.js` and the `bin/test-*.py` set. Proof file shown red on master.
- WCAG AA for the changed colour: the white 3 px ring against the header blue (non-text contrast ≥ 3:1), computed by the Judge.

## Evidence status
- Read by the Coordinator in this session (file reads only, no shell): master is `36cca32`; `assets/site.css` line 35 equals the candidate patch's minus line; `border:1px solid var(--on-blue)` occurs once in the repo's CSS and in no test; no existing `bin/` test pins the old declaration; the ring text equals lines 15 and 70; `bin/` is excluded from the published site.
- Private pre-test (outside the repo, `TB-toolbar-private.patch` and its README, on `36cca32`): the candidate CSS swapped into a browser context on the live URLs, 313/313 checks reported on six routes at 320/390/900/901/1440. It is planning input only. It is not the formal **Baseline**, not Builder or Judge evidence, and was not re-run here. Physical iPhone/Safari was not run.
- Coordinator transport verification 2026-12-31 10:57 CET: remote master `36cca32b6d3664fd5a17de1e056c5ce210a0f532`; official live sitemap 20 routes × 1440×900/390×844, 40 full-page screenshots after scrolling, all HTTP 200 without horizontal overflow. 64/69 links HTTP 200; five unchanged link destinations already verified by Conny in normal Chrome 30 Dec: LinkedIn 999, Economist 403, JMIR 202, OECD DOI 403, Taylor & Francis DOI 403. These are not anonymous HTTP passes. Actual live baseline evidence captured separately, not by the Fable planning session. Remote opened PR #144 only, unrelated board; #157 merged at 36cca32, no product PR competing.
- Still open: poller readiness verification, board PR/CI/Judge, build, Codex review, Builder and Judge independent verification and attachments.

## Risks / watch out for
- PR #157 (story 065) already merged at the baseline `36cca32`; no competing product PR was open at 10:55 CET. Recheck master ancestry immediately before merge ([J8]).
- A merge to master is a production deploy; under `Auto-merge: agreed` it follows the Judge's approve and a clean Codex review with no further card. Conny checks the live page after merge.
- One long minified line: review the diff as words, not lines, to see that only the two named spans changed.

## Out of scope
New design, any other CSS/HTML/JS, copy, column, guide, metadata, #157, story 052, workflows, the rulebook.

## Suggestions for PO
- None.
