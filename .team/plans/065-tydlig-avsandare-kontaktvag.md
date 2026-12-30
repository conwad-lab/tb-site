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
builder: codex — existing branch `draft/2026-12-29-commercial-path-b`, no new branch or PR; the test fix goes as `@codex fix` on #157 (CLOUD B4), only after the Coordinator's go (B1)
codex-model: sol — bounded existing diff and regression, no new plan implementation
model: standard — distinct formal Judge and F5 still required; private Sol passes are not formal approval

## Files
- `index.html`, `sv/index.html` — stable founder identity, heading/name order, 3 current booking entry points each, visible new-tab label.
- `_layouts/beyond-letter.html` — byline target, post-body sender aside in SV/EN.
- `assets/site.css`, `assets/beyond.css` — local styling within existing frame, no new colours/hosts.
- `bin/test-home-offer.py`, `bin/test-browser.js` — exact copy/semantic and booking-path regression checks. At `af82f01` the home test counts three booking links in total and does not bind them to the three surfaces, and no check requires exactly one `#conny-wadbro` anchor per home page; see § Plan attack, M4 and M5. M3 permanent test pins 14 baseline article routes, tests all current rendered articles, both home routes, exact destinations/fallbacks, accessible names, unclipped text and real keyboard popup (offline Cal stub).
- `.team/PAPERCUTS.md` — mandatory documentation of isolated tooling obstacles.

## Work order
```text
Goal: close the two test gaps M4 and M5 (§ Plan attack) on the existing PR #157; do not rebuild or dispatch duplicate task.
May touch: bin/test-browser.js; bin/test-home-offer.py only if needed. A need for any other file, a new papercut line included, stops the work and goes to the Coordinator. Existing approved product diff listed above stays unchanged.
Steps:
1. Coordinator re-verifies exact current head/base and all evidence; keep product #157 draft. If a board PR changes master and product branch is synchronized, the resulting new head is not the previously reviewed head: rerun necessary exact-head tests and review.
2. Builder, after the Coordinator's go (B1), on the existing branch draft/2026-12-29-commercial-path-b: bind each of the three home booking surfaces (first red band, offer booking link, lower CTA) to exactly one link each, not only three in total; require exactly one #conny-wadbro anchor, on the founder line, on both home pages. Keep every existing href, JS, no-JS, keyboard and visibility check. Additive only.
3. Builder: show that these synthetic faults fail: one surface empty while the total is still three; anchor missing; anchor duplicated. Run HTML, Python and full browser checks at 320, 390 and 1440 px on the exact new head and list unchecked Operatör links. If the product itself is wrong, stop and report.
4. Verify evidence; perform separate plan attack for Human-merge risk and legitimate receipt on last non-review commit after any future sync; obtain distinct Judge evidence before release.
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
- Operatör check of those five links, as reported by the human (project message 2026-12-30 18:36Z; not re-run by the author): opened in the human's ordinary local Chrome 19:33–19:34 CET on 2026-12-30. LinkedIn: exactly Conny Wadbro's profile, logged in (anonymous 999 is the historical reading). OECD DOI: the right publication. Economist podcast: the right destination (the full series needs a subscription). JMIR e93484: the right article. Taylor & Francis DOI: the right open-access article. No login was changed. This shows link destinations on the current head `af82f01c6d6e063df8e8f7418bfa308d6b67dfa4`; it is no anonymous HTTP pass and no guarantee of reading rights, and a new product head is checked again under this plan.
- Formal proof remains distinct: attach full screenshots/receipt to the PR through the permitted formal Builder path, formal F5 attack on the corrected plan + separate exact-head Codex GitHub receipt, separate Judge verification after permitted owner decision, fresh required status checks in ready state. No assertion these gates already passed. Any board merge/sync that changes base or non-review head invalidates exact-head receipt; recheck diff, HTML/Python, browser and link/screenshot proof on new revision before review. No ready, approval, merge or publication now.

## Plan attack
Private retrospective source review on `829fa49d2e850baa530d251d74b7d3b8bbc6dd7c` against `65fd75c3adab0073942e1793f4f14dbb2fc305c1` identified M1/M2/S1. Proposed Coordinator responses (not formal adjudication):
- M1: changed in plan — exact historical and current bases/heads and evidence bindings, future sync invalidation explicit.
- M2: changed in plan — Builder evidence with the head each result belongs to, five exact Operatör URLs and the CI receipt recorded. This settles the plan text only. The formal receipts are **open** and listed below; no release GO.
- S1: changed in plan — lower booking surface, accessible sender label and unchanged wording enumerated.
- M3: changed in plan — recorded under Files and Tests; the fix itself is in the product draft's test; 1246/1246 senaste fullsuite och avgränsade negativa motprov enligt ovan.

Second private attack (independent Sol Medel, one sampling, no tools), 2026-12-30, on the plan at board head `3058f6ece38b2bd104095096fdc1d778a068d479` and product head `af82f01c6d6e063df8e8f7418bfa308d6b67dfa4`. It is not the formal F5 attack and not a Judge verdict. M4, M5 and S2 are this plan's own numbers; the attacker's text is not attached. Coordinator dispositions:
- S2, stale statement that no board PR exists: changed in plan — the plan correction went in board PR [#159](https://github.com/conwad-lab/tb-site/pull/159), since merged with the wrong roles; see § Process deviation.
- M2, disposition hid open formal receipts: changed in plan — the disposition above covers plan text only; what is open is listed under **Open formal receipts**.
- M4, three booking links counted only in total: changed in plan — Work order steps 2–3, test files only. Confirmed in source: `bin/test-browser.js` at `af82f01` requires `links.count() === 3`.
- M5, founder anchor not required to be present and unique: changed in plan — Work order steps 2–3, test files only. Both home pages at `af82f01` do hold one such anchor; the gap is in the test.

**Two separate tracks.** Neither replaces the other.
- Board PR (W2): only this plan file. Its gate is the path check, `pr-check` and a Judge under CLOUD § Judge 0, on the model `.team/team.md` names for the reviewer. No `@codex review`, no review file. `pr-check` is the check the project's rules (`AGENTS.md` § Team settings) make mandatory for this process; that is no claim that GitHub branch protection enforces it. #159 did not meet this gate (§ Process deviation). The correcting board PR, branch `board/2026-12-30-065-processrattning`, stays draft, with no merge line, until the human says otherwise.
- Story 065 and product PR #157 (F5, B1): the plan attack is posted on the story issue [#160](https://github.com/conwad-lab/tb-site/issues/160) `065: Tydlig avsändare och befintlig kontaktväg`, opened 2026-12-30 15:00Z. The Codex review and the Judge's review are on the product PR's exact head. A passed board PR proves nothing about the product.

**Open formal receipts**, none done:
1. F5 plan attack on the story issue, on the corrected plan. One attempt made, no attack received: the request [issuecomment-8224945121](https://github.com/conwad-lab/tb-site/issues/160#issuecomment-8224945121) (15:00:48Z, signed Builder) got Codex's reply [issuecomment-8224948400](https://github.com/conwad-lab/tb-site/issues/160#issuecomment-8224948400), "Starting coding tasks by mentioning `@codex` on GitHub issues is currently unavailable." That is B1's first error. The one retry B1 allows was not made: the human stopped the T&B track at 15:01Z. The request pointed at the plan on `bf9a37d`, the text #159 merged; a retry belongs on the plan this correction leaves on master. A second failure, or an hour without an answer, is noted here as it happened and is not a receipt.
   Second attempt, the one retry B1 allows, after board PR #161 merged as `8c7b18ed4e9b30e2aea1593d7fe50edf2a98cb6f`: the request [issuecomment-8231921902](https://github.com/conwad-lab/tb-site/issues/160#issuecomment-8231921902) (2026-12-30 19:17:55Z, signed Builder, naming the plan on master at `8c7b18e`) got the same reply six seconds later, [issuecomment-8231924218](https://github.com/conwad-lab/tb-site/issues/160#issuecomment-8231924218): "Starting coding tasks by mentioning `@codex` on GitHub issues is currently unavailable." Both comments read on GitHub by the Coordinator at 19:19Z. Outcome: no formal F5 plan attack exists for plan 065. Codex refused the request twice and returned no finding, so there is no M or S to answer and nothing here is an F5 receipt. Under B1 the Builder builds the plan as it stands. The private attacks above remain private and do not stand in for F5.
2. Codex review of the last commit on #157 outside `.team/reviews/**`.
3. Screenshots at both widths attached to #157. The five Operatör links are checked by the human for `af82f01` (§ Tests); the head that goes to review needs its own check.
4. Required checks on that head after ready.
5. Judge review of #157.

Every new head on #157, from the test fix or a later sync, needs fresh receipts bound to that head and its tree. Results for `af82f01` or earlier do not carry over.

Coordinator owns this plan under W2. Builder does not edit the plan or self-approve. Conny asked for the test fix on 2026-12-30, through the real roles. B1 lets the Builder start when the formal F5 findings are answered here and the Coordinator says go. By the human's order of 2026-12-30 18:31Z, #157 was neither synced nor built until the board gate for the correction was decided; #161 merged at 19:11:53Z on the human's go-ahead. Coordinator go, 2026-12-30, after the second refusal and on the human's decision of 19:17Z (project message): the Builder may merge master into the existing branch of #157 and carry out Work order steps 2–3, M4 and M5, in the named test files. Nothing else. The first fix request is `@codex fix`; the Builder builds it itself (B4) only after two verified refusals or failures. #157 stays draft. The go is given without an F5 attack, as B1 prescribes, and that absence stays an open point for the Judge of #157. The original implementation predates the plan. Never claim that the sequence happened ex ante.

## Process deviation (board PR #159)
Facts read from GitHub on 2026-12-30 by the author of this correction, before its first commit (18:34:49Z), except where a line names the human as the source. The times are UTC.
- `.team/team.md`, at #159's base `65fd75c3adab0073942e1793f4f14dbb2fc305c1` and on master now, names `claude-fable-5-2` for product-owner, architect and reviewer.
- #159 (`board: korrigera plan 065`, branch `board/2026-12-30-065-plan-delta`) had two commits, `3058f6ece38b2bd104095096fdc1d778a068d479` and `2d701a1d28a929445beee4499177ed3250187dc4`. Both carry the trailer `Co-Authored-By: Claude Opus 5.6`. The plan text was not written on the architect's model.
- The human's instruction of 14:44Z said both board PRs stay draft. At 14:55:38Z the owner then gave an explicit go-ahead to finish the two board PRs, "Ja, slutför båda board-PR:erna" (Dot picker, per the human; project message 14:56:39Z, naming #159's exact head `2d701a1`), on the condition of real CI, a real Judge and the correct process. #159 was marked ready at 14:58:07Z, after that go-ahead. Ready and the decision to merge were therefore the owner's and are not the deviation. Ready started Codex's automatic review of `2d701a1` (summary [issuecomment-8224873838](https://github.com/conwad-lab/tb-site/pull/159#issuecomment-8224873838), completed, no findings). Nobody posted `@codex review`; W2 asks for no Codex review on a board PR, and that review is no receipt for the plan or the product.
- `pr-check` [52773330074](https://github.com/conwad-lab/tb-site/actions/runs/52773330074), attempt 2, passed on `2d701a1`.
- The Judge 0 comment with the merge line, [issuecomment-8224908133](https://github.com/conwad-lab/tb-site/pull/159#issuecomment-8224908133) (14:59:30Z), is signed `Judge (Claude Sonnet 5.6)`. It was not written on the reviewer's model.
- The merge workflow squash-merged at 14:59:59Z as `bf9a37d2332bad85aacfd9fda8a03e5ad14a3359`. `pages build and deployment` [52775696711](https://github.com/conwad-lab/tb-site/actions/runs/52775696711) then ran green and a `github-pages` deployment on `bf9a37d` is recorded at 15:00:40Z. The diff was this one file under `.team/`, which `_config.yml` excludes. Reported by the human, not run by the author, who had no access: an independent before/after HTTP read by Dot found byte-identical HTML on four public routes, `/`, `/sv/`, `/beyond/` and `/sv/artiklar/`. That covers those four routes' HTML only, not the whole product and not assets.
- After the merge and before the human's stop at 15:01Z: story issue #160 and the one plan-attack request (§ Open formal receipts 1). #157 got no push, comment or event.

Disposition in this plan. #159 is formally deviating on models and process: the plan's author and the Judge ran on models other than the ones `.team/team.md` names, so the owner's condition of a correct process was not met. An owner decision was not missing. Its Judge comment is not a valid Judge 0 pass for this repo, and nothing in this plan treats the merge as one. No validity is granted after the fact. No revert: the human ruled that out. The text #159 put on master stays as history and is superseded by this correction. Disposing of the deviation itself is the human's.

The human reports (18:31Z) a retrospective Fable review of #159: scope and facts GO, formally NO-GO. The packet that review read did not hold the owner's go-ahead of 14:55:38Z, though it had been given. That review is in neither the repo nor the PR; it is recorded here as the human's account and was not read by the author.

This correction is written by the Coordinator as PO/Architect on `claude-fable-5-2`, effort medium, read from the session's own record before any write. It changes this file only: status, history and the findings above. Product scope, copy, design, ORDER and rules are unchanged. It needs its own Judge 0 on `claude-fable-5-2`, in a separate thread started by the Coordinator after this push.

## Risks / watch out for
- A board-only merge to master does trigger a Pages build and deployment even though `.team` is excluded: #159's merge did (§ Process deviation). No merge of the correcting board PR is authorized; it stays draft. `pr-check` on its head is a board check and never a product receipt.
- Product head `af82f01c6d6e063df8e8f7418bfa308d6b67dfa4` and base `65fd75c3adab0073942e1793f4f14dbb2fc305c1` are the locked refs of this plan. Master is now `bf9a37d2332bad85aacfd9fda8a03e5ad14a3359` and #157 does not hold it; the pinned CLOUD [J8] sync gate (the Judge asks only for a head that contains the default branch once another story has merged since the branch was cut) and `AGENTS.md`'s process rules call for a branch that holds master before merge, so a sync is ahead and makes a new head. This is a process requirement; it is no claim that GitHub's ruleset enforces it. The test fix makes a new head too. A later board merge/sync also requires refreshed evidence on the resulting last non-review commit. Private screenshot bundle does not replace formal attachment or Judge.
- `pull_request_target` startup_failure plus ready-state workflow uncertainty: required `pr-check` succeeded, not proof of merge workflow. Do not change Actions rules or assume auto-merge disabled.
- Ready and Judge approval are potentially production-affecting actions under agreed workflow; keep #157 draft until exact-head explicit approval. M2 formal gate remains open.

## Out of scope
Guide, landing page, tracking (#144), full accessibility audit, production booking, workflow permissions, price or contact changes, archive content, publication.
