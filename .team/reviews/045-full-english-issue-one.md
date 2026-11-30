---
id: 045
verdict: approve
---

# Review 045 — Publish the complete English first issue of & Beyond

PR: #130 · 2026-12-01 · head 79609220a42719e35d968a01e187bd167f4dfca4

No story or plan file exists for 045. The acceptance criteria below are Conny's approved scope as given to this Judge thread: publish the complete English first issue on the existing English issue URL, with English media, the same primary-source links as the original and one final email subscription CTA. The authoritative source is the English Substack article linked in the PR body.

## Must fix
- none

## Should fix
- none

## Nits
- Nit: `_beyond/2026-48-anthropic-interviewed-58-companies.md:13` — the cover `img` declares 1200×630 while the file is 2400×1260. Same ratio, no layout shift; pre-existing, not from this PR (same as 044 N1).
- Nit: the Substack paragraph "Wrestling with this? Reply here or write to me." is not on the site. It is a Substack reply prompt, so leaving it out fits the approved scope (one final subscription CTA). Noted so nobody reads it as a missing paragraph.

## Evidence
| Acceptance criterion | Shown by (test, command + output, screenshot) | Result |
|---|---|---|
| Complete English issue at the existing URL, text faithful to the English source | Extracted every `p`/`h3`/`li` block from `/private/tmp/tb-full-en-substack-2601.html` (public Substack page, fetched 2026-12-01) and compared against the md file: the "Why it matters" lead, all 24 following editorial paragraphs (intro through "This week's question" and the signature line), 7 section headings and both source entries match word for word; straight quotes in the md render as typographic quotes. Permalink unchanged (`/beyond/2026-48-anthropic-interviewed-58-companies/`), front matter unchanged. The only removed line is the old "Read the full issue on Substack →" teaser (0 hits in the render). | pass |
| English film, native, controls, no autoplay, matching English still | `ffprobe` on `assets/beyond/nr1/en/film-granskningstid-landskap.mp4`: h264, 1920×1080, 25.000 s. Poster PNG 1920×1080, English title "Same workflow, different times". Video and poster are byte-identical to `origin/master` (`git diff --stat origin/master HEAD -- assets/beyond/nr1/en/` lists only the diagram) and differ from the Swedish files (`cmp`). Rendered tag: `controls muted playsinline preload="none"`, no `autoplay`, no iframe, no script. Placed directly after "The workflow was the same. The times were not." as in the source. | pass |
| English diagram "Three ways to introduce AI" with descriptive English alt text and full-size link | New file `assets/beyond/nr1/en/skiss-tre-satt.png` is 2400×1240, matching the declared width/height; `cmp` shows it is not the Swedish diagram; viewed: English columns Top-down / Bottom-up / Reorganisation, English caption and closing question. `alt` describes all three columns and the closing question in English; figcaption links to the full-size file. Placed after "What 58 companies said" as in the source. | pass |
| Primary-source links match the original | Source HTML carries exactly two outbound source links: `https://www.anthropic.com/research/working-with-ai` and `https://www.capgemini.com/insights/research-library/ai-economics/`. The md's Sources list uses the same two URLs with the same titles, authors, dates and vendor/consultancy tags. | pass |
| One final email CTA | Last paragraph of the page: "Want & Beyond by email? Subscribe here." → `https://beyondbrev.substack.com/subscribe` (200). It is the only subscribe link in the article body. | pass |
| Both language switches | Rendered EN page: `<html lang="en">`, canonical to itself, `hreflang="sv"` alternate to `/beyond/2026-48-anthropic-intervjuade-58-bolag/`; header switch SV → Swedish issue, EN `aria-current="page"`. Rendered SV page: `hreflang="en"` alternate and header EN link → `/beyond/2026-48-anthropic-interviewed-58-companies/`. Round trip EN → SV → EN resolves to the two issue permalinks. Swedish md untouched (`git diff --stat origin/master HEAD` on it is empty). | pass |
| Outgoing and internal links 200 | `curl -L` from this session: anthropic.com/research/working-with-ai 200, capgemini.com/insights/research-library/ai-economics/ 200, beyondbrev.substack.com/subscribe 200, beyondbrev.substack.com/p/anthropic-interviewed-58-companies 200, transformationbeyond.se/ 200, /beyond/en/ 200, both live issue URLs 200. Relative media paths exist in the repo at the exact names referenced; the render resolves them under `/assets/beyond/nr1/en/`. | pass |
| Responsive layout | PR screenshots `.team/screenshots/045-full-english-issue-one/after-390.png` (390×5796) and `after-1440.png` (1440×5288), full page to the footer: no horizontal overflow, video and diagram fill the column, headings, sources and the subscription link render in order; before-390 shows the old teaser page for comparison. Independent Jekyll render at `/private/tmp/tb-issue-en-render-2601/beyond/2026-48-anthropic-interviewed-58-companies/index.html` matches the md with `relative_url` resolved. | pass (Builder's screenshots and an independent render; see Papercuts) |
| Hard rails | No third-party script, tracker or font host added (the Google Fonts links are in the pre-existing layout, untouched here). Price, Cal.com URL, contact address, CNAME, `_config.yml`, layouts untouched. Founder claim in "My analysis" (ERP implementations, reviewing how consultancies and clients changed processes) is Conny's own signed text in the linked Substack source and republished on Conny's approval. No Dignami wording. | pass |
| Repo check | `python3 .github/scripts/check_html.py` on all 12 site HTML files: exit 0. `gh pr checks 130`: pr-check pass, agent-team-auto pass, merge skipped as designed. | pass |

## Codex findings
- Codex review on 7960922 (https://github.com/conwad-lab/tb-site/pull/130#issuecomment-7295524464): "Didn't find any major issues", no P0/P1, no M/S. Nothing to rule on; no Builder dispute.

## What I checked
- tests run: `check_html.py` on every site HTML file (exit 0); `gh pr checks 130`; `ffprobe` on the mp4; `file` on every PNG; `cmp` English vs Swedish media and `git diff` English media vs master; curl on every outgoing href and both live issue URLs; text comparison of every block against the public Substack source; the independent Jekyll render for both issue pages.
- tried to break: searched the diff for new hosts, scripts, autoplay, iframes (none); checked that only the English md, the English diagram and the 045 screenshots changed; checked the Swedish issue, layouts, CSS and guarded files are untouched; verified the PR body's claim counts (24 paragraphs after the lead + the lead = 25 editorial paragraphs, 7 headings); checked the removed line is only the old Substack teaser link; checked the diagram is not the Swedish file under an English path.
- scope vs story: the diff is exactly the approved scope. No story or plan file exists for 045 (see Papercuts).
- route: the diff carries a claim about the founder (Human-merge path in `AGENTS.md`), so the merge request goes on agreement [J10]: Judge approve with no M/S open, no Codex finding ruled `not valid`, Codex finished on the last commit outside `.team/reviews/**` with no findings, checks green, head contains `origin/master` (sync gate re-checked right before posting).
- checks and ready: `pr-check` ran at 23:45:49Z on head 7960922, about two minutes before `ready_for_review` (23:47:56Z), with no later commit. The workflow has no draft guard and no path filter, so a ready run would be the same job on the same sha; the ruleset reads the check on the sha. Read as green, as in 044.

## Papercuts
2026-12-01 | reviewer | Playwright screenshots at 1440×900 and 390×844 could not be run in this session (tool permission denied) | relied on the Builder's full-page screenshots in the PR and the independent Jekyll render supplied to the thread | open
2026-12-01 | reviewer | no `.team/backlog/045-*` story or `.team/plans/045-*` plan; the PR was built straight from Conny's approval | acceptance criteria taken from Conny's instruction to the Judge thread and the PR body | open
2026-12-01 | reviewer | shell loops, heredocs and script writes outside `.team/reviews/` were denied in this session | text comparison done with single-pattern greps against the source HTML | open

— Reviewer (Fable 5.1) on behalf of Conny Wadbro
