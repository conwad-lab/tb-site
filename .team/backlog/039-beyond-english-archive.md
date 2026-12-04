---
id: 039
title: "An English & Beyond archive"
---

## Outcome
`/beyond/en/` is an English archive of & Beyond: an English intro, an English subscribe box (the same Substack form as `/beyond/`), and a list of every issue with `lang: en` (today #1, `_beyond/2026-48-anthropic-interviewed-58-companies.md`). The English home page's "All letters", its menu link and its footer link lead there, and an English issue's "← All issues" leads there. The Swedish archive `/beyond/` and `beyond/feed.xml` list the same Swedish issues as before; the two archives point to each other with `hreflang`.

## Why
Conny 2026-11-29 21.12: "Arkivet /beyond måste finnas på engelska." Today a reader on the English home page who clicks "All letters" lands on a Swedish archive that hides the English issue (`where_exp: "l", "l.lang != 'en'"`). & Beyond #1 goes out Monday 2026-11-30. First of the three stories in the ORDER row "& Beyond på engelska och språkval"; the header language switch and the mobile menu are the next two.

## Signal
- After merge, on the live site (from the Mac): `/beyond/en/` returns 200, is `lang="en"`, lists #1 in English, and "All letters" on `/` leads to it.
- The Coordinator logs seen / not seen here.

## Acceptance criteria
- [ ] New `beyond/en/index.html` (layout `beyond-base`, `archive_home: true`, `lang: en`, `alt_url: /beyond/`) with the English copy in the plan, the Substack GET form with English label, button and note, and a list of the issues where `lang == "en"`, newest first, with week and an English date; an English empty state when there are none.
- [ ] `_layouts/beyond-base.html`, `archive_home` branch: when `lang: en`, the header and footer are the English home page's (name → `/`, English menu with `/#…` anchors and `& Beyond` → `/beyond/en/` with `aria-current="page"`, English footer with `På svenska` → the page's `alt_url`); the Swedish branch renders exactly as before.
- [ ] `beyond/index.html` gains only `alt_url: /beyond/en/` in its front matter, so both archives carry `hreflang` alternates; its list, copy and form are unchanged.
- [ ] `_layouts/beyond-letter.html`: on an English issue "← All issues of & Beyond" links to `/beyond/en/`; the Swedish back link is unchanged.
- [ ] `_includes/latest-letter-cover.html`: with `lang: "en"`, "All letters" links to `/beyond/en/`; Swedish unchanged.
- [ ] `index.html`: the menu's `& Beyond` link and the footer's & Beyond link go to `/beyond/en/`; the footer link's text drops "(in Swedish)" since the archive is now English; nothing else in the file changes.
- [ ] `beyond/feed.xml`, `sv/index.html`, `prenumerera/`, `404.html`, `sitemap.xml` and `_config.yml` unchanged. The sitemap picks up `/beyond/en/` by itself.
- [ ] New `bin/test-beyond-en-archive.py` (stdlib) is green and pins the above; Test before commit and the other `bin/test-*.py` green.
- [ ] On a Jekyll build: screenshots of `/beyond/en/`, `/beyond/`, the English issue page and `/` at 1440×900 and 390×844 on the PR; link check on `/beyond/en/` and the English issue.
- [ ] Price, Cal.com URL, contact address, founder claims and CNAME unchanged; no new script or font.

## Out of scope
- The SV | EN switch in the header on every page (story 2 of the row) and the mobile hamburger menu (story 3).
- An English RSS feed. A separate row if Conny wants one.
- The English full text on Substack (the issue page already says the full issue is in Swedish for now).

## Vad blir publikt?
A new page transformationbeyond.se/beyond/en/ in English with the English issues and a subscribe box, and the English home page's & Beyond links lead there instead of to the Swedish archive.

## Log
- 2026-11-29 the Coordinator's thread (Conny: "Kör arbetsordern, ta raden & Beyond på engelska först"): written from the Kö row "& Beyond på engelska och språkval", story 1 of 3, builder codex-cli.
- 2026-11-29 merged as #117 (a11a5c1 head, bd9d680 on master). Signal seen: https://transformationbeyond.se/beyond/en/ is live with `lang="en"`, lists #1 in English, and its footer "På svenska" leads to `/beyond/` (fetched 2026-11-29 ~21.55). Judge nits: N1 (Swedish Atom feed still in the English head) and N2 (blank lines in the Swedish archive output) are folded into story 040; N3: the response file names one Codex round, while Codex also finished a round with no findings on 6c98ff8 (the response-file commit), noted here.

— Coordinator (Claude) on behalf of Conny
