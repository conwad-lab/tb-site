---
id: 066
verdict: request-changes
---
<!-- verdict: approve | request-changes | escalate — the board reads this line from the PR branch. Keep it current on re-review.
     approve only with no Must or Should fix open. escalate: a Must or Should fix still disputed after the third round (add ## Escalation). -->

# Review 066 — Ramfri mobilmenyknapp

PR: #165 · 2026-12-31 · round 1, reviewed head 0f5ece0b74dc21ed7552ae019c9116b1e097832e (last commit outside `.team/reviews/**`: 2bee748c0178a3782bb2145e0dc2284b784ad5b5)

The product evidence is clear: every acceptance criterion is met and no Must fix is open. One Should fix on the team log (S1) keeps the verdict line at `request-changes`; it needs lines in `.team/PAPERCUTS.md` and no code change. This is not a merge request and not a statement that the PR is ready. Independently of S1, three things stop a merge today: the PR is still a draft, no Codex review has finished on any head (quota), and the repo variable `GEMINI_REVIEWER` is not set, so the Gemini receipt does not count under [J12] (`SETUP.md` § Model review: "Unset variable = off"). § Judge 5 (c) does not hold and § Human approval applies: the PR waits. I post no merge line, no `Judge approve` line and no agreement line.

## Must fix
- none

## Should fix
- **S1** — `.team/PAPERCUTS.md` (no 066 line; the last line is `:32`, dated 2026-12-30) — the Builder's commits 9745d90 and 0f5ece0 describe four steps that failed or needed a workaround (`.team/reviews/066-ramfri-mobilmenyknapp.response.md:2`, `:9`, `:10`, `:18`): the Codex review failed on the quota, the browser upload of screenshots failed and the images went into the repo instead, the bundler-lock build lacked gems and a direct offline Jekyll build was used, and `bin/test-import-beyond.py` could not run locally without PyYAML. `AGENTS.md` § Papercuts asks for one line each in `.team/PAPERCUTS.md` in the same commit as the work; the retro reads that file, not response files. · Append the lines (`2026-12-31 | Builder | what failed | workaround | open`). A `.team/`-only commit; the product diff and the review of 2bee748 are not affected.

## Nits
- Nit: PR body, fourth line, still says Playwright, the link check and the contrast check remain for the Builder and the Judge. The response file now records them as run; the body is behind, not wrong.
- Nit: `bin/test-menu-button-frameless.py:46-48` — the media-query check only looks at how the line starts. It holds for this one-line minified file, and check (a) pins the exact neighbours, so nothing is unguarded today.
- Nit: `.team/reviews/066-screenshots/` adds about 4.7 MB to the repo (twelve images).

## Evidence
| Acceptance criterion | Shown by (test, command + output, screenshot) | Result |
|---|---|---|
| 1. Exactly one line of `assets/site.css`, as ordered | `git diff bc47a2e..HEAD -- assets/site.css bin/` read in full: one line (35) changed. Read as words: `border:1px solid var(--on-blue)` → `border:0`, and the added rule `.js-menu .menu-btn:focus-visible{outline:3px solid var(--white);outline-offset:2px;box-shadow:0 0 0 8px var(--black)}`, the same text as lines 15 and 70. Nothing else on the line differs. Published files in the PR: `assets/site.css` only (`.team` and `bin` are in `_config.yml` `exclude`, lines 8 and 10). `git diff 2bee748..HEAD` on the two code files: 0 lines. Byte identity with the private candidate: **not checked** (the candidate is outside the repo); I compared against the story and the plan's work order text instead | met |
| 2. Unchanged behaviour | Chromium on a Jekyll build of the head, 147 of 147 checks, no page error: on all 20 routes at 390 the button measures 44 × 44 with computed border `0px`; pointer open sets `aria-expanded="true"`, shows the nav and turns the middle bar transparent (cross); pointer close, Enter and Escape pass on every route; language switch links present in the header markup. No JS at 390 and at 1440 pass. Boundary: 320 and 900 show the button, 901 and 1440 do not (0 × 0, nav visible). `.motion` rule pinned by the new test; `bin/test-hero-motion.py`, `bin/test-menu-icon.py`, `bin/test-mobile-menu.py` exit 0. `node bin/test-browser.js` → `ok (1270 checks)` | met |
| 3. Permanent regression test, red on master, green on the branch | `python3 bin/test-menu-button-frameless.py` → `ok` on the head. On a copy with master's declaration put back (`border:1px solid var(--on-blue)`, no focus rule) it exits non-zero; also non-zero with the focus rule removed and with the 44 px size changed to 32 px. Three of three mutations caught; the repo was not touched (`git status --short` empty afterwards) | met |
| 4. Test before commit by the Judge; screenshots at both widths; 1440 unchanged; contrast | HTML check exit 0. 40 full-page screenshots after scrolling (20 routes × 1440×900 and 390×844) from my own build; I opened `/` and `/beyond/en/` at 390 and the attached `home-sv-390.png` and `articles-en-1440.png`: three bars without a frame at 390, the full menu and no button at 1440. Twelve screenshots are attached to the PR in `.team/reviews/066-screenshots/` (the precedent of 051). 1440 against master: the only changed line sits inside `@media(max-width:900px)`, so nothing in the diff can apply from 901 px; the 901 and 1440 checks agree. A pixel comparison against a master build: **not run**. Links: 69 destinations fetched with GET, 64 returned 200; **not checked** (not a pass): LinkedIn 999, Economist 403, JMIR 202, OECD DOI 403, Taylor & Francis DOI 403. None of the five is touched by this diff. Contrast of the ring `#F8F6F1` on the header `#0C2233`: 15.05:1, computed by hand from the WCAG formula (≥ 3:1 required). Ring appears on keyboard focus (`box-shadow: rgb(20,24,27) 0 0 0 8px`, focus-visible true) and not after a pointer click or a touch | met |
| 5. No visible text, price, booking CTA, Cal.com URL, contact address or footer | The diff holds no HTML, script or copy. Header markup and link lists read from the built pages are the existing ones (`cal.com/conny-wadbro-impk9g/architecture-review`, `mailto:contact@transformationbeyond.se` present, unchanged files) | met |
| Hard rails | No claim, price, URL, `CNAME`, third-party host, workflow or rulebook file in the diff. ORDER row 066 (`.team/ORDER.md:96`, Conny 2026-12-31) orders exactly this change. No Human-merge, Guard or Adversarial path | met |
| Required check | `gh pr view 165`: head 0f5ece0b74dc21ed7552ae019c9116b1e097832e, `pr-check` COMPLETED / SUCCESS, `isDraft: true`, state OPEN, merge state CLEAN against base bc47a2e. Under [B12] green means "ran after ready"; the PR has not been marked ready, so the check is green on a draft head only | not yet (draft) |

## Codex findings
- No finding to rule on. The `@codex review` on 2bee748 failed: the summary says "We couldn't complete this review" and the reply says the usage limit for code reviews is reached (PR comments, 10:07–10:08Z). No Codex review has finished on any head.
- Gemini receipt (PR comment by `github-actions`, 10:15Z): reviewed commit `2bee748c0178a3782bb2145e0dc2284b784ad5b5`, run 52946356087, digest `72561050…2f6fc0`, three observations and no M/S or P0/P1 code, last line `VERDICT: CLEAN`. I read the text; its three points match what I measured. 2bee748 is the last commit outside `.team/reviews/**`. **Not checked by me:** the run's status, title and actor, and the digest against the text. `GEMINI_REVIEWER` is absent (`gh variable list` returned no such variable), so the merge job does not count the receipt. I rely on it for nothing; the ruling above is from my own run.
- The response file is on the branch with the Outcome filled. It claims no review finding and no approval.

## What I checked
- tests run: one prepared command on the exact head, in this order: head pin, `git diff --check`, Test before commit (HTML check), every `bin/test-*.py` (twelve exit 0; `bin/test-import-beyond.py` **not run locally**, PyYAML missing — it is unrelated to this diff and ran in CI's `pr-check`), `node bin/test-browser.js` (1270 checks), an offline Jekyll build, the 147 menu checks with 40 screenshots, three mutations on copies, the GET link check, the PR's status and the variable list.
- tried to break: master's border put back, the focus rule removed, the hit area shrunk (all caught); pointer and touch against keyboard focus; 320, 900 and 901 px; no JS at both widths; whether the ring fits the 72 px header (the 8 px shadow is the outermost part: 44 + 2 × 8 = 60 px; the overflow flag is false on every route).
- scope vs story: two code files, both in the plan's list. The rest of the PR is the response file and twelve screenshots under `.team/reviews/`.
- not checked: physical iPhone or Safari (out of scope in the story); browsers other than Chromium; a pixel comparison against master; the five link destinations above; byte identity with the private candidate; the Gemini run itself; production after deploy; whether `master` has moved past bc47a2e since the PR's merge state was read (sync gate [J8] to be run right before any merge line).

## Papercuts
- 2026-12-31 | reviewer | `gh run view` and a script to read the proof receipt were not permitted in this session | read the receipt comment and the receipt file directly, computed the contrast by hand, and listed the Gemini run as not checked | open
- 2026-12-31 | reviewer | the menu check script outside the repo could not be opened, so I could not read its assertions | judged from the measured values it wrote for each check (border, size, aria, focus, shadow), not from its pass flags alone | open
- 2026-12-31 | reviewer | Codex review failed on the usage limit and `GEMINI_REVIEWER` is unset, so no counted attacker review exists | reviewed the whole diff without one and recorded the state; no merge line | open

<!-- The Coder answers in .team/reviews/066-ramfri-mobilmenyknapp.response.md: one line per M/S point, `fixed in <sha>` or `disputed — <reason>`. -->

— Judge (Claude) on behalf of Conny Wadbro
