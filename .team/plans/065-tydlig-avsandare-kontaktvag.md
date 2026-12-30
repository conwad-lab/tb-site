---
id: 065
verdict: plan
---

# Plan 065 — Tydlig avsändare och befintlig kontaktväg

Story: `.team/backlog/065-tydlig-avsandare-kontaktvag.md`

## Approach
Retrospektiv plan för exakt redan byggd draft #157, master vid avläsning adb300e34baa8ba88f4e2f74284ce1b8edd904cc och kod-head e2b60d01ff5f3ee568e62e6d5cbef4b2613180ab. Ingen ny implementation. Bevara visuell struktur, redaktionellt innehåll, nuvarande Cal-adress och kontaktuppgifter. Kontrollera ändringen i isolerad checkout och sammanför med formell storyprocess först efter separat mandat; ingen parallell Builder/poller för denna redan befintliga branch. Inget plan attack påstås vara slutfört i efterhand.

Touches price block: no. Booking CTA: yes, existing destinations and no-JS fallback retained. Footer: booking band only, not shared footer. Founder claim: name/founder and public identity only (Human-merge risk; plan attack required by F5). No rules change.

## Estimate
size: S
risk: human-merge
files: 8
codex-rounds: 2
builder: codex — existing draft, no new build order to dispatch; Coordinator must link existing branch before any formal continuation
codex-model: sol — bounded existing diff and regression, no new plan implementation
model: standard — independent review needed, actual recorded Sol Medel corrections not formal Judge

## Files
- `index.html`, `sv/index.html` — stable founder identity, heading/name order, 3 current booking entry points each, visible new-tab label.
- `_layouts/beyond-letter.html` — byline target, post-body sender aside in SV/EN.
- `assets/site.css`, `assets/beyond.css` — local styling within existing frame, no new colours/hosts.
- `bin/test-home-offer.py`, `bin/test-browser.js` — exact copy/semantic and booking-path regression checks.
- `.team/PAPERCUTS.md` — mandatory documentation of isolated tooling obstacles.

## Work order
```text
Goal: attest the existing, narrowly scoped PR #157; do not rebuild or dispatch duplicate task.
May touch: no product files under this documentation-only order; existing approved diff listed above.
Steps:
1. Read exact pinned head and base, compare entire product diff with criteria; keep draft.
2. Verify evidence; perform separate plan attack for Human-merge risk and legitimate receipt on last non-review commit after any future sync; obtain distinct Judge evidence before release.
Proof: bin/test-browser.js — node bin/test-browser.js
Must not: merge, publish, ready, post approval, change permissions, workflows, rulebook, links, copy beyond approved diff, start a duplicate Builder or alter another story.
```

## Copy strings (existing reviewed draft, no new copy proposed)
| Place | Before | After EN / SV |
|---|---|---|
| Founder line | absent | Conny Wadbro, founder · LinkedIn / Conny Wadbro, grundare · LinkedIn |
| First booking band | existing text, internal anchor | same visible text; existing Cal address with mailto fallback |
| Offer contact | absent | Book an introductory call → or contact@transformationbeyond.se. / Boka ett inledande samtal → eller contact@transformationbeyond.se. |
| Booking note (JS home, static sender) | absent | (Opens in a new tab) / (Öppnas i ny flik) |
| Article byline | Conny Wadbro, not linked | same name with localized founder anchor |
| Sender block | absent | Conny Wadbro, founder · LinkedIn / Conny Wadbro, grundare · LinkedIn; “Transformation & Beyond helps leadership teams change how their business sells and delivers.” / “Transformation & Beyond hjälper ledningar att förändra hur verksamheten säljer och levererar.”; same introductory call and email copy plus note |

## Tests and existing evidence
- Builder HTML check and 12/12 Python tests, Chromium 577/577 incl 60 new checks (SV/EN 1440/390/320), 576/576 targeted regression, 32 full screenshots on current head (private evidence; not formally attached), 14 article bodies identical, 42 actual keyboard anchor navigations, min article link contrast 5.94:1. LinkedIn profile exact URL verified through authenticated read-only browser. Cal endpoint HTTP 200 without booking. 49 internal targets, zero failures; 4 existing sources returned 403/202 and LinkedIn 999 anonymously, do not report all external links passed. Outstanding Operatör link verification as needed.
- pr-check run 52528914113 SUCCESS; separate pull_request_target run 52528910339 startup_failure with GitHub public-repo policy annotation. Alternate workflow_run 52529057903 success specifically stops #157 because it is a draft. Do not change Actions policy or assume auto-merge disabled.
- Independent bounded Sol review after corrections reported private GO for corrected draft, not formal release. Formal GitHub receipt not verified on current head. Judge not performed. Before ready check scope/head, formal screenshots, acknowledged M/S, and required fresh checks after ready; explicit owner publication decision necessary because agreed auto-merge may publish automatically. No release approval now.

## Plan attack
Pending formal review of this documented plan by independent role. Historic implementation pre-dates story and plan; do not treat documentation as evidence it was done in order. Coordinator must resolve the existing draft branch vs normal `feat/065-...` naming, without new implementation or concurrent duplicate story, before board merge.

## Risks / watch out for
- Board-only master merge may trigger a Pages build despite excluded .team paths. No board merge authorized by this draft.
- HEAD changes after later board publication and sync; legitimate receipt must match latest non-review head, not copied from private old review. Screenshots need formal attachment and Judge verification.
- Ready and Judge approval are potentially production-affecting actions under agreed; keep draft until explicit publication mandate.

## Out of scope
Guide, landing page, tracking (#144), full accessibility audit, production booking, workflow permissions, price or contact changes, archive content, publication.
