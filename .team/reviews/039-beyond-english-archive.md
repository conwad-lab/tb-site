---
id: 039
verdict: approve
---

# Review 039 — An English & Beyond archive

PR: #117 · 2026-11-29 · code head 6615a88, response file 6c98ff8; branch holds master b25e17b

Merge route: `merge: auto`. No Human-merge path touched: `index.html` changes two `href`s and one footer text; price, Cal.com URL, contact address, founder claims, `CNAME` and `_config.yml` unchanged (the Proof pins the first three). The ORDER row's "Conny godkänner varje merge" is superseded by Conny's 2026-11-25 decision that the Judge merges (CLOUD.md § Judge 5, J9).

## Must fix
- none

## Should fix
- none

## Nits
- N1 `_layouts/beyond-base.html:31` — the shared `<head>` still advertises the Swedish Atom feed on `/beyond/en/`, while the visible RSS link was removed there by design. Harmless (the feed is real, and an English feed is out of scope); worth a line when the English RSS row comes.
- N2 `_layouts/beyond-base.html:48-58,76-91` — the new `{% if en %}` / `{% endif %}` tags add four blank lines to the Swedish archive's output. Whitespace only; the Swedish markup is otherwise byte-identical to master's build.
- N3 `.team/reviews/039-beyond-english-archive.response.md` names one Codex round; Codex's summary comment also shows a completed review with no findings on 6c98ff8 (the response-file commit). Bookkeeping only.

## Evidence
| Acceptance criterion | Shown by | Result |
|---|---|---|
| `beyond/en/index.html`: layout, `archive_home`, `lang: en`, `alt_url: /beyond/`, English copy, Substack GET form, `lang == "en"` list newest first, English date, empty state | Diff read against the plan's copy strings; my Jekyll 4.4.1 build: `<html lang="en">`, one item "2026 · week 48 · 29 November 2026", form `action=https://beyondbrev.substack.com/subscribe method=get`, ids `signup-email-en`/`signup-note-en`; Proof ok | pass |
| `beyond-base` `archive_home` English header/footer; Swedish branch unchanged | Built `/beyond/en/`: name → `/`, English menu with `/#…` anchors, `& Beyond` → `/beyond/en/` `aria-current="page"`, footer "reg. no … Lomma, Sweden", "På svenska" → `/beyond/`. Built `/beyond/` vs master: only the `hreflang` line and four blank lines differ (N2) | pass |
| `beyond/index.html` only gains `alt_url`; both archives carry `hreflang` | Diff: one front-matter line. Built heads: `/beyond/` → `hreflang="en"` `/beyond/en/`; `/beyond/en/` → `hreflang="sv"` `/beyond/` | pass |
| English issue back link → `/beyond/en/`; Swedish unchanged | Built English #1 vs master: only the back-link `href` differs | pass |
| Cover "All letters" → `/beyond/en/` with `lang: "en"`; Swedish unchanged | Built `/` vs master: the cover link changed; `/sv/` build identical to master's | pass |
| `index.html`: menu and footer → `/beyond/en/`, "(in Swedish)" dropped, nothing else | Source diff: exactly those two lines; built `/` diff: those plus the cover link | pass |
| Feed, `/sv/`, `prenumerera/`, `404.html`, `sitemap.xml` source, `_config.yml` unchanged; sitemap gains `/beyond/en/` | `diff -rq` of master and PR builds: only `beyond/en/` added and five files differ; feed differs only in `<updated>`; built sitemap gains one `<url>` for `/beyond/en/`; none of those source files in the diff | pass |
| `bin/test-beyond-en-archive.py` green; Test before commit and other tests green | `check_html.py` exit 0 on every page; all six `bin/test-*.py` exit 0 (Proof prints `ok`); `pr-check` success on 6c98ff8 | pass |
| Screenshots of the four pages at 1440×900 and 390×844; link check on `/beyond/en/` and the English issue | Builder's PR comment (evidence branch `evidence/039-screenshots`); my own Playwright pass on the PR build: full-page shots of `/beyond/en/` at both widths look right, no horizontal scroll at 390 on the five pages, every internal link on them 200 | pass |
| Price, Cal.com URL, contact address, founder claims, CNAME unchanged; no new script or font | Diff: no `<script>`, no new font link; Proof pins "75 000 SEK ex VAT", the contact address and the Cal.com URL; `CNAME` untouched | pass |

## Codex findings
- Codex review on 6615a88 (the last commit outside `.team/reviews/**`): "Didn't find any major issues." Summary state also shows 6c98ff8 completed with no findings. Nothing to rule on.

## What I checked
- tests run: `check_html.py` on all pages, the six `bin/test-*.py`, a Jekyll 4.4.1 build of this head and of master b25e17b compared file by file, Playwright at both widths with an internal link check.
- tried to break: an issue without `lang` (stays out of the English list, as the plan says); the `en` flag in the layout is set from `page.lang` before the body, so the archive branch sees it; the `alt_url` default `/sv/` on the English footer never applies since the page sets `alt_url`; Swedish archive and feed output against master; horizontal overflow at 390 px.
- scope vs story: seven planned files plus the response file; nothing outside the work order's May touch list.
- sync gate: `git merge-base --is-ancestor origin/master 6c98ff8` → yes, checked right before posting.

## Papercuts
2026-11-29 | reviewer | GraphQL is refused here, so `gh pr view/checkout` fail | used `gh api` REST and fetched the branch by name | open
2026-11-29 | reviewer | no Jekyll in the container | `gem install --user-install jekyll -v 4.4.1` | open

— Judge (Claude) on behalf of Conny
