---
id: 044
verdict: approve
---

# Review 044 — Publish the complete Swedish first issue of & Beyond

PR: #129 · 2026-12-01 · head f77364d84a6bc508ded7f48e8f22b803c844502e

No story or plan file exists for 044. The acceptance criteria below are Conny's approved scope as given to this Judge thread: republish the complete current Swedish issue on the existing Swedish issue page, with the original Swedish film, the diagram and a final email subscription CTA. The authoritative source is the signed Substack article linked in the PR body.

## Must fix
- none

## Should fix
- none

## Nits
- Nit: `_beyond/2026-48-anthropic-intervjuade-58-bolag.md:13` — the cover `img` declares 1200×630 while the file is 2400×1260. Same ratio, so no layout shift; pre-existing, not from this PR.
- Nit: the Substack paragraph "Brottas ni med det här? Svara här eller skriv till mig." is not on the site. It is a Substack reply prompt, so leaving it out fits the approved scope (one final subscription CTA). Noted so nobody reads it as a missing paragraph.

## Evidence
| Acceptance criterion | Shown by (test, command + output, screenshot) | Result |
|---|---|---|
| Complete Swedish issue at the existing URL, text faithful to the signed source | Extracted every `p`/`h3`/`li` block from `/private/tmp/beyond-issue1-source-dec01.html` (public Substack page, fetched 2026-12-01) and compared against the md file: all 21 editorial paragraphs and 6 section headings match word for word, straight quotes in the md rendered as typographic quotes by kramdown; both source entries match. Permalink unchanged (`/beyond/2026-48-anthropic-intervjuade-58-bolag/`), front matter unchanged, English issue file untouched (`git diff --stat origin/master...HEAD`). | pass |
| Original Swedish film, native, controls, no autoplay, matching still | `ffprobe`: h264, 1920×1080, duration 25.000 s; poster PNG 1920×1080; `<video controls muted playsinline preload="none">`, no `autoplay`, no external embed, no script. Poster in the 1440 screenshot shows the Swedish title "Samma flöde, olika tider". `aria-label` in Swedish names the 25 s length. | pass |
| Diagram "tre sätt" with descriptive Swedish alt text | `skiss-tre-satt.png` is 2400×1240, matching the declared width/height; `alt` describes the three columns and the closing question in Swedish; full-size link in the figcaption. Visible in both screenshots. | pass |
| Final email subscription CTA | Last paragraph of the page: "Vill du få & Beyond som mejl? Prenumerera här." → `https://beyondbrev.substack.com/subscribe` (200). The old "Läs hela numret på Substack" link is the only removed line. | pass |
| Outgoing links 200 | `curl -L` from this session: anthropic.com/research/working-with-ai 200, capgemini.com/insights/research-library/ai-economics/ 200, beyondbrev.substack.com/subscribe 200, transformationbeyond.se/sv/ 200, transformationbeyond.se/beyond/ 200. Relative media paths exist in the repo at the exact names referenced. | pass |
| Mobile presentation | PR screenshots `.team/screenshots/044-full-swedish-issue-one/after-390.png` (390×6027) and `after-1440.png` (1440×5291), full page to the footer: no horizontal overflow, video and diagram fill the column, headings, sources and the subscription link render in order. Independent Jekyll render at `/private/tmp/beyond-issue1-render-2601/.../index.html` matches the md with `relative_url` resolved and `lang="sv"`, hreflang to the English issue. | pass (Builder's screenshots and an independent render; see Papercuts) |
| Hard rails | No third-party script, tracker or font host added. Price, Cal.com URL, contact address, CNAME untouched. Founder claim in "Min analys" ("större delen av min karriär i gränslandet mellan management och IT", ERP-införanden) is Conny's own signed text in the linked Substack source and republished on Conny's approval. No Dignami wording. | pass |
| Repo check | `python3 .github/scripts/check_html.py` on all 12 site HTML files: exit 0. `pr-check` on head f77364d: success. | pass |

## Codex findings
- Codex review on f77364d (https://github.com/conwad-lab/tb-site/pull/129#issuecomment-7295239491): "Didn't find any major issues", no P0/P1, no M/S. Nothing to rule on; no Builder dispute.

## What I checked
- tests run: `check_html.py` on every site HTML file (exit 0); `gh pr checks 129` (pr-check pass, agent-team-auto pass, merge skipped as designed); `ffprobe` on the mp4; PNG header dimensions; curl on every outgoing href; text diff against the public Substack source; the independent Jekyll render.
- tried to break: searched the diff for new hosts, scripts, autoplay, iframes (none); checked that only the Swedish md and its media changed; verified the claim counts in the PR body (21 paragraphs + 6 headings = 27); checked the English issue and archive are untouched; checked the removed line is only the old Substack teaser link.
- scope vs story: the diff is exactly the approved scope. No story or plan file exists for 044 (see Papercuts).
- route: the diff carries a claim about the founder (Human-merge path in `AGENTS.md`), so the merge request goes on agreement [J10]: Judge approve with no M/S open, no Codex finding ruled `not valid`, Codex finished on the last commit with no findings, checks green, head contains `origin/master`.
- checks and ready: `pr-check` ran at 23:31:12Z on head f77364d, 98 s before `ready_for_review` (23:32:50Z), with no later commit. The workflow has no draft guard and no path filter, so a ready run would be the same job on the same sha; the ruleset reads the check on the sha. Read as green.

## Papercuts
2026-12-01 | reviewer | Playwright screenshots at 1440×900 and 390×844 could not be run in this session (tool permission denied) | relied on the Builder's full-page screenshots in the PR and the independent Jekyll render supplied to the thread | open
2026-12-01 | reviewer | no `.team/backlog/044-*` story or `.team/plans/044-*` plan; the PR was built straight from Conny's approval | acceptance criteria taken from Conny's instruction to the Judge thread and the PR body | open
2026-12-01 | reviewer | B12 "ran after ready" does not fit a check with no draft guard that ran on the head before ready | judged green on the sha, stated above | open

— Reviewer (Fable 5.1) on behalf of Conny Wadbro
