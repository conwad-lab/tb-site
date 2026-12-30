---
id: 065
verdict: plan
---

# Plan 065 — Tydlig avsändare och befintlig kontaktväg

Story: `.team/backlog/065-tydlig-avsandare-kontaktvag.md`

## Approach
Retrospektiv plan för exakt redan byggd draft #157. Vid denna privata Board-korrigering: produktkandidat `af82f01c6d6e063df8e8f7418bfa308d6b67dfa4`, jämförelsebas `65fd75c3adab0073942e1793f4f14dbb2fc305c1` (board #158 registrerad separat). Ursprunglig privat testbas `adb300e34baa8ba88f4e2f74284ce1b8edd904cc`, ursprunglig produktrevision `e2b60d01ff5f3ee568e62e6d5cbef4b2613180ab`, efter board-synk `829fa49d2e850baa530d251d74b7d3b8bbc6dd7c` (granskning M1–M3/S1). Revisionerna 95db67c, 5c9c96f och af82f01 rättar M3 endast i test och en obligatorisk papercut; oförändrade produktbytes. Bevara visuell struktur, redaktionellt innehåll, nuvarande Cal-adress och kontaktuppgifter. Ingen parallell Builder/poller för denna redan befintliga branch. Inget plan attack påstås slutfört i efterhand.

Touches price block: no. Booking CTA: yes, existing destinations and no-JS fallback retained. Footer: booking band only, not shared footer. Founder claim: name/founder and public identity only (Human-merge risk; plan attack required by F5). No rules change.

## Estimate
size: S
risk: human-merge
files: 8
codex-rounds: 2
builder: codex — existing draft, no new build order to dispatch; Coordinator must link existing branch before any formal continuation
codex-model: sol — bounded existing diff and regression, no new plan implementation
model: standard — distinct formal Judge and F5 still required; private Sol passes are not formal approval

## Files
- `index.html`, `sv/index.html` — stable founder identity, heading/name order, 3 current booking entry points each, visible new-tab label.
- `_layouts/beyond-letter.html` — byline target, post-body sender aside in SV/EN.
- `assets/site.css`, `assets/beyond.css` — local styling within existing frame, no new colours/hosts.
- `bin/test-home-offer.py`, `bin/test-browser.js` — exact copy/semantic and booking-path regression checks; M3 permanent test pins 14 baseline article routes, tests all current rendered articles, both home routes, exact destinations/fallbacks, accessible names, unclipped text and real keyboard popup (offline Cal stub).
- `.team/PAPERCUTS.md` — mandatory documentation of isolated tooling obstacles.

## Work order
```text
Goal: attest the existing, narrowly scoped PR #157; do not rebuild or dispatch duplicate task.
May touch: this Coordinator board correction only changes the one plan file; M3 was separately corrected in the authorized product draft, no new product code or duplicate build order. Existing approved product diff listed above.
Steps:
1. Coordinator re-verifies exact current head/base and all evidence; keep product #157 draft. If a board PR changes master and product branch is synchronized, the resulting new head is not the previously reviewed head: rerun necessary exact-head tests and review.
2. Verify evidence; perform separate plan attack for Human-merge risk and legitimate receipt on last non-review commit after any future sync; obtain distinct Judge evidence before release.
Proof: bin/test-browser.js — node bin/test-browser.js
Must not: merge, publish, ready, post approval, change permissions, workflows, rulebook, links, copy beyond approved diff, start a duplicate Builder or alter another story.
```

## Copy strings (existing reviewed draft, no new product copy proposed)
| Place | Before | After EN / SV |
|---|---|---|
| Founder line | absent | Conny Wadbro, founder · LinkedIn / Conny Wadbro, grundare · LinkedIn |
| First booking band | “Book an introductory call” / “Boka ett inledande samtal”, internal anchor #kontakt | same wording and arrow; existing Cal address with localized mailto fallback; added visible localized new-context note when JS sets target |
| Offer contact | absent | Book an introductory call → or contact@transformationbeyond.se. / Boka ett inledande samtal → eller contact@transformationbeyond.se. (with new-context note on JS booking link) |
| Lower booking band (separate surface) | “Book an introductory call” / “Boka ett inledande samtal”, existing Cal via JS or localized mailto | same button wording and exact destinations; added visible localized new-context note only with JS; retained #book-cta and #kontakt |
| Booking note (three JS home paths and static article sender) | absent | (Opens in a new tab) / (Öppnas i ny flik). Included in accessible booking link name; not present on home mailto without JS. |
| Article byline | Conny Wadbro, not linked | same name with localized founder anchor |
| Sender aside accessible region label | absent | About the author / Om avsändaren |
| Sender name | absent | Conny Wadbro, founder · LinkedIn / Conny Wadbro, grundare · LinkedIn |
| Sender description | absent | Transformation & Beyond helps leadership teams change how their business sells and delivers. / Transformation & Beyond hjälper ledningar att förändra hur verksamheten säljer och levererar. |
| Sender booking/contact | absent | Book an introductory call → (Opens in a new tab) or contact@transformationbeyond.se. / Boka ett inledande samtal → (Öppnas i ny flik) eller contact@transformationbeyond.se. |

Non-visible metadata: existing founder Person name retained; add canonical Person @id/url `https://transformationbeyond.se/#conny-wadbro` and existing LinkedIn sameAs on both pages. No changed price, booking destination, mailbox, shared footer copy, hero, article body, archives or new factual credentials. Lower CTA wording stays unchanged; new text is note only. Arrows retain their existing aria-hidden status in the home bands.

## Tests and existing evidence
- Earlier private head `e2b60d01ff5f3ee568e62e6d5cbef4b2613180ab`, historical test base `adb300e34baa8ba88f4e2f74284ce1b8edd904cc`: old plan recorded 577 Chromium checks, 576 targeted checks, 32 private screenshots, 14 identical article bodies, 42 keyboard navigations and link contrast 5.94:1; historical profile link verified by authenticated read-only browser. CI pr-check 52528914113 SUCCESS; pull_request_target 52528910339 startup_failure, alternate workflow_run 52529057903 stops draft. None of these is current-head evidence.
- Board-synced candidate `829fa49d2e850baa530d251d74b7d3b8bbc6dd7c` vs `65fd75c3adab0073942e1793f4f14dbb2fc305c1`: actual private Sol Medel receipt session `01a2c4aa-33fe-7062-86e0-f8009b7a7f86` (M1/M2/S1 plan, M3 regression); earlier 577/577 browser and subsequent 161/161 independent private targeted checks; CI 52658780787 PASS. This explains M3, not proof on a later code-head.
- Historical first M3 candidate `95db67c5bec33f18a0f17e05237682c47777099b` vs same base, tested tree `995bc170fca7382db2fe84de042bfbedc83c874e` equals remote tree, that revision changed only `bin/test-browser.js` and one `.team/PAPERCUTS.md` line from `829fa49`: HTML check + 12/12 Python tests + full Chromium 1186/1186 PASS. 6/6 synthetic negative categories detected (wrong Cal URL, wrong no-JS mailbox, clipped note, inaccessible name, prevented keyboard popup, missing pinned route). Jekyll both 72 files, 96/96 views across 16 actual routes at 1440×900, 390×844, 320×844, no HTTP error/overflow, 14 article bodies identical. 64 private before/after full-page captures after scrolling at 1440×900 and 390×844, 320 countercheck, offline assets blocked for this private visual run; screenshots are saved privately, not formally attached to PR. Label actual keyboard popup verified with exact Cal offline stub, no production booking or mail-handler execution. 48 internal links/anchors 200; 37/42 external URLs 200 incl Cal. Five unresolved URLs and proposed Operatör disposition below; no blanket pass. Formal pr-check on that historical head [52766258904](https://github.com/conwad-lab/tb-site/actions/runs/52766258904) success (HTML, import and home-archive tests); pull_request_target [52766254551](https://github.com/conwad-lab/tb-site/actions/runs/52766254551) startup_failure; ready state not tested. No workflow changes.
- Senare privata Sol-delgranskningar på 95db67c och 5c9c96f hittade två precisa regressioner: programmatisk focus trots tabindex=-1; clip-path/no-JS klippning, inklusive centrerad 2px klippremsa. 5c9c96f:s test rättar Tab/no-JS/hit-test; final head `af82f01c6d6e063df8e8f7418bfa308d6b67dfa4` tree `6d2007bec630926813178e4a60ae626add155900` exakt verifierad, sista korrigering fyra testlinjer konservativt underkänner clip-path/legacy clip/mask på bookingtext/ancestors. Full 1246/1246 Chromium, HTML + 12/12 Python PASS på sista tree; exact 2px strip test detekterat i JS/no-JS, tidigare tre negativa kategorier detekterade på 5c9c96f, sex ursprungliga på 95db67c. Produktbytes oförändrade mellan revisionerna; Jekyll jämförelse 72/72 och endast genererad Atom-tid. Ingen ny modellkörning efter sista precisa fix på Coordinatorens stoppinstruktion; slutlig formell review kvar. Current pr-check [52767610724](https://github.com/conwad-lab/tb-site/actions/runs/52767610724) SUCCESS enligt senaste verifierade avläsning; merge workflow [52767605569](https://github.com/conwad-lab/tb-site/actions/runs/52767605569) startup_failure; ready ej testat.
- Explicit unresolved Operatör checks (unchanged external source links, current anonymous HTTP): `https://doi.org/10.1787/ab2795bf-en` → OECD 403, `https://www.economist.com/podcasts/2026/11/16/interview-brian-chesky-of-airbnb` 403, `https://www.jmir.org/2026/1/e93484` 202, `https://www.linkedin.com/in/connywadbro/` 999 (historical authenticated check, not current anonymous success), `https://www.tandfonline.com/doi/full/10.1080/0020174X.2026.2685308` 403. Operator must verify access in ordinary authorized browser or accept documented unresolved state before release; no anonymous bypass or arbitrary replacements. Prior link checks not current pass. Safari/iOS, production booking, full accessibility audit not performed.
- Formal proof remains distinct: attach full screenshots/receipt to the PR through the permitted formal Builder path, formal F5 attack on the corrected plan + separate exact-head Codex GitHub receipt, separate Judge verification after permitted owner decision, fresh required status checks in ready state. No assertion these gates already passed. Any board merge/sync that changes base or non-review head invalidates exact-head receipt; recheck diff, HTML/Python, browser and link/screenshot proof on new revision before review. No ready, approval, merge or publication now.

## Plan attack
Private retrospective source review on `829fa49d2e850baa530d251d74b7d3b8bbc6dd7c` against `65fd75c3adab0073942e1793f4f14dbb2fc305c1` identified M1/M2/S1. Proposed Coordinator responses (not formal adjudication):
- M1: changed in proposed plan — exact historical and current bases/heads and evidence bindings, future sync invalidation explicit.
- M2: partially changed — concrete current-head Builder evidence, 64 fullpage screenshots, 320 countercase, five exact Operatör URLs and actual required CI receipt recorded. Formal PR attachment, exact-head Codex receipt and distinct Judge/ready verification remain **open**; no release GO.
- S1: changed in proposed plan — lower booking surface, accessible sender label and unchanged wording enumerated.
- M3: separate authorized test fix in current product draft, not board modification; 1246/1246 senaste fullsuite och avgränsade negativa motprov enligt ovan.
Coordinator owns this plan under W2 and must create its own board PR (`board: korrigera plan 065` from `board/2026-12-30-065-plan-delta`) with only this plan path, keep it draft if awaiting decision; no code or review files, no merge marker. Formal plan attack/board checks and distinct Judge process apply; Builder does not edit plan or self-approve. Existing draft product #157 remains untouched by board publication until separately authorized sync. Historical implementation predates plan, never claim sequence happened ex ante.

## Risks / watch out for
- Board-only master merge may trigger Pages build despite excluded .team paths. No board merge authorized. No new board branch/PR has been created by this private proposal.
- Current product head and base are measured at this point; later board merge/sync requires refreshed evidence on the resulting last non-review commit. Private screenshot bundle does not replace formal attachment or Judge.
- `pull_request_target` startup_failure plus ready-state workflow uncertainty: required `pr-check` succeeded, not proof of merge workflow. Do not change Actions rules or assume auto-merge disabled.
- Ready and Judge approval are potentially production-affecting actions under agreed workflow; keep #157 draft until exact-head explicit approval. M2 formal gate remains open.

## Out of scope
Guide, landing page, tracking (#144), full accessibility audit, production booking, workflow permissions, price or contact changes, archive content, publication.
