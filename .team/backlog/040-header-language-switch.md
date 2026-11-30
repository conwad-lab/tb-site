---
id: 040
title: "A language switch in the header"
---

## Outcome
Every page with a header shows a small switch "SV | EN" in the header: `/`, `/sv/`, `/beyond/`, `/beyond/en/` and every issue page. The current language is marked (`aria-current="page"`, bold), and the other language links to the same page in that language (`/` ↔ `/sv/`, `/beyond/` ↔ `/beyond/en/`, an issue ↔ its `alt_url`), not to the start page. An issue without `alt_url` links to the other language's archive. On the issue pages the switch replaces today's "In English" / "På svenska" header link. The footer language links stay. Two nits from the Judge on 039 ride along: the Swedish Atom feed is no longer advertised in the head of English pages, and the Swedish archive's output loses the blank lines 039 added.

## Why
Conny's ORDER row "& Beyond på engelska och språkval" (2026-11-29), story 2 of 3: "Språkval SV | EN i sidhuvudet på alla sidor … som leder till motsvarande sida på andra språket via `alt_url`/`hreflang`, inte till startsidan. I dag ligger valet bara i sidfoten." & Beyond #1 goes out Monday 2026-11-30 in both languages.

## Signal
- After merge, on the live site: on `/beyond/en/` the header shows "SV | EN" with EN marked, and SV leads to `/beyond/`; on the English issue SV leads to the Swedish issue.
- The Coordinator logs seen / not seen here.

## Acceptance criteria
- [ ] `index.html` and `sv/index.html`: the `.top` header holds, after the `<nav>`, the switch in the plan's markup: on `/` EN is current and SV → `/sv/`; on `/sv/` SV is current and EN → `/`.
- [ ] `_layouts/beyond-base.html`, `archive_home` headers: English archive SV → its `alt_url` (`/beyond/`), Swedish archive EN → its `alt_url` (`/beyond/en/`), current marked.
- [ ] `_layouts/beyond-base.html`, issue header (`nav-r`): the "In English" / "På svenska" link is replaced by the switch; the other language → `alt_url`, or the other archive when an issue has none; current marked.
- [ ] `assets/site.css` and `assets/beyond.css`: the switch's style, only new rules; the current language bold with the red underline, text colour as the header's (AA unchanged).
- [ ] Judge N1 on 039: the `application/atom+xml` alternate in `beyond-base.html`'s head renders only on Swedish pages.
- [ ] Judge N2 on 039: the built `/beyond/` has no blank-line runs from the `{% if en %}` tags (whitespace control); its markup otherwise unchanged.
- [ ] New `bin/test-lang-switch.py` (stdlib) green; Test before commit and the other `bin/test-*.py` green.
- [ ] On a Jekyll build: screenshots of the header on `/`, `/sv/`, `/beyond/`, `/beyond/en/` and both #1 issue pages at 1440×900 and 390×844; link check on every switch link.
- [ ] Footer language links, price, Cal.com URL, contact address, founder claims and CNAME unchanged; no new script or font.

## Out of scope
- `/prenumerera/` (an instant redirect to Substack, no visible page or header) and `404.html` (no counterpart page): no switch. Conny can ask for one on the PR.
- The mobile hamburger menu: story 041, which moves this switch into the menu.

## Vad blir publikt?
A small "SV | EN" in the header of the home pages, the & Beyond archives and every issue, leading to the same page in the other language.

## Log
- 2026-11-29 the Coordinator's thread: written from the Kö row "& Beyond på engelska och språkval", story 2 of 3, after 039 merged (#117). builder codex-cli.
- 2026-11-30 merged as #120 (08.03), on Conny's yes. Judge nits N2 (English issue's "& Beyond" link) and N3 (tap targets) folded into 041. Signal: not checked live yet.

— Coordinator (Claude) on behalf of Conny
