---
id: 042
verdict: approve
---

# Review 042 — Make both & Beyond language editions visible

PR: #125 · 2026-11-30 · code head 1fb99bc (1fb99bc18de1dc1735cbe8ee7d002334c11cc6eb); `origin/master` 1f9c56b at review time. The head does **not** contain master.

**Content verdict: approvable. Process verdict: request-changes on the sync gate only.** The diff itself has no Must or Should fix on substance (see Should fix S1 for a missing screenshot pair). The one Must fix is the sync gate: story 043 is in flight (draft #128 on `feat/043-hamburger-icon`, cut from 1f9c56b) and master moved by board PR #126 after this branch was cut, so CLOUD.md § Judge 5 [J8] lets me ask only for a head that contains master. The merge workflow enforces the same (`agent-team-merge.yml` step 7 refuses a head behind master), so a merge line on 1fb99bc would be refused anyway.

## Merge route (decided independently, for the re-judge on the next head)

- **ORDER row 77** ("& Beyond på engelska och språkval … Conny godkänner varje merge") names stories 039, 040 and 041 and is checked complete. It does not name 042; its "Conny approves every merge" clause is scoped to those three stories. **ORDER row 15** confirms `merge: auto` for the whole work order (Conny 2026-10-12). So 042 is on the ordinary `merge: auto` route.
- **Founder claim?** `beyond/index.html:14` and `beyond/en/index.html:14` keep the words "Skrivet av Conny Wadbro" / "Written by Conny Wadbro" and wrap the name in a link to `https://www.linkedin.com/in/connywadbro/`. The claim (authorship) is unchanged; the link adds a reference, not a credential, client, figure or product-status claim (AGENTS.md hard rail list). Ruling: **not a changed claim about the founder**, so the diff is not on a Human-merge path. Price, Cal.com URL, contact address, `CNAME`, `_config.yml`, `.github/`, `.claude/`, `AGENTS.md`, `.team/team.md`, `index.html` and `sv/index.html` are untouched (`git diff --name-only origin/master...1fb99bc`, list in Evidence).
- **J10 vs J9.** [J10] "on agreement" applies only to Human-merge paths, a `Rulebook story.` and `merge: human`; none applies here, so the route is [J9] on the Judge's word. The AGENTS.md Auto-merge note ("everything else on them keeps its card") concerns Human-merge paths, which this diff is not on. No § Human approval exception holds: no Codex finding ruled `not valid`, Codex finished on 1fb99bc (the last commit outside `.team/reviews/**`) with no findings, no Human-only path, not a rulebook story, no escalation. **No decision card is required.** After M1 the Builder requests a Codex round on the merge head (§ Flow 3 / [B6]); if that round finishes with no findings, the re-judge posts `Judge approve, head <sha>` with `agent-team-merge: <sha>`.

## Must fix
- M1 · branch — **merge `master` (1f9c56b) into `feat/beyond-bilingual-editions`** and push (sync gate [J8]: story 043 in flight as #128; `git merge-base --is-ancestor origin/master 1fb99bc` fails; the merge workflow refuses a head behind master). The incoming change is only `.team/backlog/043-hamburger-icon.md` and `.team/plans/043-hamburger-icon.md`, no conflict with this diff. Then run Test before commit on the merge head and request one Codex round (`@codex review`) so the last commit outside `.team/reviews/**` has a finished Codex review (§ Human approval, second exception).

## Should fix
- S1 · `_includes/latest-letter-cover.html:15-25` — the home pages `/` and `/sv/` change through this include (new "Läs på svenska" / "Read in English" link in the latest-letter block, and the `.lk` anchors now have whitespace between them), but the PR attaches no screenshots of either home page; Test before commit asks for every changed page at 1440×900 and 390×844. Why: `.brev .lk a` is `display:inline-block; margin-right:22px` (`assets/site.css:187`), so the new inter-anchor whitespace adds a space to each gap and I cannot see the result from here (no Jekyll or Playwright in this session). Fix: on the merge head, add 1440 and 390 shots of the `#beyond` block on `/` and `/sv/` to `.team/screenshots/beyond-launch/` (or link them in the PR body), and confirm the new link lands on the other edition's issue page.

## Nits
- Nit: no `.team/backlog/042-*.md` and no `.team/plans/042-*.md` exist, so the board cannot show this PR and nobody will log its `## Signal`. Coordinator: write the story retroactively from the PR body (the owner ordered the audit fixes directly), so 042 has a Signal line after merge.
- Nit: PR body — the "Before and after bilingual screenshots" link points at commit `3ae58567…`, which no longer exists on the remote (`git cat-file -t` fails after fetch). Replace it with the head's `beyond-launch` folder or drop it.
- Nit: `_layouts/beyond-base.html:24` — `{%- if page.archive_home or page.image == nil %}` works (Liquid treats `nil` as a literal) but `unless page.image and page.archive_home != true` would read closer to the intent; purely style.
- Nit: `_layouts/beyond-base.html:74` — the issue masthead's mark now links to `/sv/` on Swedish issues and `/` on English ones, without `relative_url`. Fine with an empty `baseurl` (the archive headers already do the same); keep in mind if a `baseurl` ever appears.

## Evidence
| Acceptance criterion (from the PR body; no story file exists) | Shown by (test, command + output, screenshot) | Result |
|---|---|---|
| Both archives say the letter is bilingual and link the author's profile | Diff of `beyond/index.html` and `beyond/en/index.html`: tag "Veckobrev · Varje måndag · På svenska och engelska" / "Weekly letter · Every Monday · In English and Swedish"; description and `image_alt` match; author name wrapped in `https://www.linkedin.com/in/connywadbro/`. Builder's shots `1440-beyond.png`, `1440-beyond-en.png`, `390-beyond.png`, `390-beyond-en.png` show the tag and the underlined name at both widths, no horizontal overflow | pass |
| Latest-issue card on each home page links to the other edition when a counterpart exists | `_includes/latest-letter-cover.html:15-25` read: `latest.alt_url` guarded; English home + English letter → "Läs på svenska" (`hreflang="sv" lang="sv"`); Swedish home → "Read in English"; no link when the English pool falls back to Swedish letters. Not rendered here (no Jekyll); no home-page screenshot on the PR → S1 | pass (template), screenshot open (S1) |
| English issue links the verified English Substack article | `_beyond/2026-48-anthropic-interviewed-58-companies.md:10,22`: `substack:` → `…/p/anthropic-interviewed-58-companies`, body uses `{{ page.substack }}`; `curl -o /dev/null -w '%{http_code}' <url>` → `200` from this session; Builder's `1440-/390-beyond-2026-48-anthropic-interviewed-58-companies.png` show "Read the full issue on Substack →" | pass |
| Archives use 1200×630 sharing images with language-specific text and alt | `assets/beyond/archive-en-1200x630.png` and `archive-sv-1200x630.png` viewed: navy, red mark, "& Beyond", "AI, decisions and work in Nordic companies · A weekly letter by Conny Wadbro" / "AI, beslut och arbete i nordiska bolag · Ett veckobrev av Conny Wadbro"; no credential, client or figure claims. `beyond-base.html:22-27`: `og:image` from `page.image`, width/height/alt emitted for `archive_home`, alt from `page.image_alt` escaped | pass (template read; build not run here) |
| Issue covers stay attached to the issues | Issue front matter `image:` unchanged; `og:image` still `page.image`; Builder's four issue shots show the covers | pass |
| Archive footer and issue masthead lead to the corresponding language | `beyond-base.html:74` mark → `/sv/` or `/`; `:101` "In English" → `en_url` (= `page.alt_url` or `/beyond/en/`); `:108` footer line in the page's language. Swedish issue shots: "In English" absent in the letter footer (letter layout keeps RSS only), masthead SV \| EN present; English archive footer "På svenska" | pass |
| Jekyll build, HTML check and eight repository tests pass | Judge: `check_html.py` over every `*.html` → exit 0; `bin/test-*.py` ×8 → all `ok`. Jekyll build: **not run here** (command blocked in this session); relied on the Builder's build and `pr-check` green on 1fb99bc | pass (tests), build not checked here |
| Four generated pages exercised at 390 and 1440, no horizontal overflow | Builder's 8 shots in `.team/screenshots/beyond-launch/` viewed: `/beyond/`, `/beyond/en/`, both issue pages, both widths, no overflow visible | pass |
| All other linked URLs 200; LinkedIn 999 to curl, profile verified in authenticated Chrome | Judge: Substack EN permalink 200; LinkedIn → `999` (anti-bot) from here, **not checked** as a 200 (AGENTS.md: blocked URLs are listed as not checked, never as passed); the slug matches the author's name and the Builder reports an authenticated check. Conny sees the live page after merge (Operator trigger for every merged PR); no separate Operatör line needed beyond that | not checked (LinkedIn) |
| Price, Cal.com URL, contact address, founder claims, CNAME unchanged; no new script or font | Changed paths: `.team/PAPERCUTS.md`, 8 screenshots, `_beyond/2026-48-…companies.md`, `_includes/latest-letter-cover.html`, `_layouts/beyond-base.html`, 2 share images, `beyond/en/index.html`, `beyond/index.html`. Full diff read: no `cal.com`, no price, no `mailto:`, no `<script>`, no new font host; `bin/test-lang-switch.py` and `bin/test-mobile-menu.py` (which pin price, Cal.com URL and address) ok | pass |
| Required checks green on the head | `pr-check` SUCCESS on 1fb99bc (run 46417739965); `agent-team-auto` SUCCESS, `merge` skipped (no merge line yet) | pass |
| Head contains `master` (sync gate [J8]) | `git fetch origin master` → 1f9c56b; `git merge-base --is-ancestor origin/master 1fb99bc` → false; `origin/feat/043-hamburger-icon` (8ffd2a4, draft #128) exists → story in flight | **fail → M1** |

## Codex findings
- Codex review on 1fb99bc (manual request 12:21Z, receipt 12:22Z): "Didn't find any major issues", `has_any_findings: false`. Nothing to rule on; no Builder disputes.
- Attack beyond Codex (whole diff read): `page.image == nil` branch keeps issue pages' OG tags byte-identical to before (default alt escaped to `&amp;` as the old literal); the English-home include never links a Swedish fallback letter to itself; `en_url` on a Swedish issue without `alt_url` falls back to `/beyond/en/`, not `/`; footer org.nr line matches `sv/index.html:181` and the letter footer; share images carry no claims beyond the page's own description.

## What I checked
- tests run: `find … -name '*.html' | xargs python3 .github/scripts/check_html.py` (exit 0); `bin/test-beyond-en-archive.py`, `test-beyond-palette.py`, `test-check-html.py`, `test-hero-core-words.py`, `test-hero-first-screen.py`, `test-hero-motion.py`, `test-lang-switch.py`, `test-mobile-menu.py` (all ok); `curl` on the English Substack permalink (200) and the LinkedIn profile (999, not checked). **Not run here:** Jekyll build and Playwright (both unavailable in this session; see Papercuts), the link check on the other 19 URLs the PR body names (Builder's claim, not re-run).
- tried to break: Liquid `nil` comparison, OG tags on issue vs archive pages, include fallback pool for the English home page, `relative_url` dropped on the mark link, whitespace between `.lk` inline-blocks (→ S1), stale commit link in the PR body (→ nit), guarded paths and hard rails.
- scope vs story: no story file; scope matches the PR body and the owner's request that the audit fixes go live. The only change outside the two archives, the layout, the include and the English issue is the Builder's own `.team/PAPERCUTS.md` lines and screenshots.

## Papercuts
2026-11-30 | reviewer | Jekyll and Playwright not runnable in the Judge session (jekyll blocked by the tool allowlist, python playwright not installed) | read the templates, used the Builder's 8 shots and pr-check; build and home-page render left as S1 | open
2026-11-30 | reviewer | batched curl link check blocked by the tool allowlist | one URL per call; LinkedIn listed as not checked (999) | open
2026-11-30 | reviewer | no story or plan for 042 (owner-ordered audit fixes went straight to a PR) | acceptance criteria taken from the PR body; nit asks the Coordinator for a retroactive story | open
2026-11-30 | reviewer | the previous Judge pass could not write this file (allowlist denied the write); this run repeats the review | Write tool for the review file, gh with --body-file | fixed

— Judge (Claude) on behalf of Conny Wadbro

## Re-judge 2026-11-30 — head b7165cb (b7165cb2a1c6fc98f10a4db057b6e48b1864aa82)

**Verdict: approve.** Route [J9] (on the Judge's word) as decided above: `merge: auto`, no Human-merge path, not a rulebook story, no § Human approval exception.

Scope of this round: only the delta since review commit 75da2c2, i.e. the merge commit b7165cb (parents 75da2c2 and master 1f9c56b), the Builder's response file, the four new screenshots, the Codex receipt on b7165cb and the checks. The code reviewed in round 1 is unchanged: `git diff --name-only 75da2c2 b7165cb` lists only `.team/ORDER.md`, `.team/backlog/043-hamburger-icon.md`, `.team/plans/043-hamburger-icon.md` (all identical to master: absent from `git diff origin/master...b7165cb`), the response file and `.team/screenshots/beyond-launch/{1440,390}-home-{en,sv}.png`. No file outside `.team/` changed in this round.

### Previous round's answers
- **M1 · merge master** — `fixed in b7165cb`. `git merge-base --is-ancestor origin/master b7165cb` → true (master 1f9c56b, re-fetched 2026-11-30 right before this post). Clean merge, no conflict; `mergeStateStatus: CLEAN`. **valid — fixed.**
- **S1 · home-page screenshots** — `fixed in b7165cb`. Four full-page shots viewed: `1440-home-en.png` (1440×10371), `1440-home-sv.png` (1440×11168), `390-home-en.png` (390×11013), `390-home-sv.png` (390×11569). The latest-letter block on each shows the 2026-48 cover with the link row: English home "Read the letter → · All letters · Läs på svenska · Subscribe"; Swedish home "Läs brevet → · Alla nummer · Read in English · Prenumerera". The extra inline-block link sits on the same row at 1440 and wraps cleanly at 390; no horizontal overflow at either width. Target verified by source: `_includes/latest-letter-cover.html:18-22` emits `latest.alt_url`, and both 2026-48 issues carry `alt_url:` pointing at each other (`_beyond/2026-48-*.md:8`). **valid — fixed.** (Crop/zoom of the shots was blocked by the tool allowlist in this session; the row is legible in the full-page images at native size.)
- Nits from round 1 stand as nits (no story/plan file for 042; stale commit link in the PR body; Liquid style; `relative_url` on the mark link). None blocks.

### Codex
- Round 2 receipt 12:41Z on `b7165cb2a1`: "Didn't find any major issues"; review state `commit_sha: b7165cb…, has_any_findings: false, status: completed`. The last commit outside `.team/reviews/**` (b7165cb, screenshots and board files) therefore has a finished Codex review with no P0/P1 or M/S. Nothing to rule on; no disputes.

### Gates on b7165cb
| Gate | Evidence | Result |
|---|---|---|
| `pr-check` (required) | run 46420856424, `pull_request`, head b7165cb, created 12:40:16Z, success | green |
| `agent-team-auto` | run 46420852107, `pull_request_target`, head b7165cb, success; `merge` job skipped (no merge line yet, as designed) | green |
| PR ready | `isDraft: false`; both runs are on the current head | pass |
| HTML check (Judge) | `find … *.html \| xargs python3 .github/scripts/check_html.py` on b7165cb → exit 0 | pass |
| Repository tests (Judge) | `bin/test-beyond-en-archive.py`, `test-beyond-palette.py`, `test-check-html.py`, `test-hero-core-words.py`, `test-hero-first-screen.py`, `test-hero-motion.py`, `test-lang-switch.py`, `test-mobile-menu.py` on b7165cb → all exit 0 | pass |
| Sync gate [J8] | story 043 in flight (`feat/043-hamburger-icon`); `origin/master` = 1f9c56b after fetch; head contains it | pass |
| Hard rails | no change outside `.team/` since round 1; price, Cal.com URL, contact address, founder claims, `CNAME`, `_config.yml`, `.github/`, `.claude/`, `AGENTS.md`, `.team/team.md` untouched | pass |
| Jekyll build, Playwright | **not run here** (unavailable in this session, as in round 1); relied on the Builder's build, the twelve screenshots and `pr-check` | not checked here |

### Merge request
This review commit moves the head by one `.team/reviews/**`-only commit. Per [J9] the merge line is posted as a separate comment pinned to that resulting head once its checks settle: `Judge approve, head <sha>` with `agent-team-merge: <sha>`. No direct merge is run.

— Judge (Claude) on behalf of Conny Wadbro
