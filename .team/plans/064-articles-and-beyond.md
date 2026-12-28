---
id: 064
verdict: plan
---

# Plan 064 — Artiklar och & Beyond som två ingångar

Story: `.team/backlog/064-articles-and-beyond.md`

## Approach
Two new pages, `/sv/artiklar/` and `/insights/`, follow the home pages' address pattern (Swedish under `/sv/`, English at the root). They and the two `/beyond/` archives share one title plate and one navy side field. All lists are picked from `_beyond/` at build time. "#4" is split from the title only when shown. The column's ring motif is drawn as inline SVG after the published cover; a column with another cover shows that cover, or `illustration:` if set.

Topic links on the text pages, and older links to `/beyond/#<topic>`, still open a filtered list; without such a link no filter is visible. Links from columns go to the articles page.

Touches the price block: no. Booking CTA: no. Footer: no. Founder claims: no.

## Copy strings (new; the only reworded label is the back link on column pages)
| Place | Swedish | English |
|---|---|---|
| Menu, page and section heading | Artiklar | Insights |
| Sign-up field on & Beyond | En prenumeration för veckobrevet och krönikorna | One subscription for the weekly letter and the columns |
| Band on the articles page | Krönikorna och veckobrevet har en gemensam prenumeration. | The columns and the weekly letter share one subscription. |
| Label above the articles heading | Perspektiv · Affär, teknik, juridik | Perspectives · Business, technology, law |
| Labels | Senaste numret, Tidigare nummer, Tidigare artiklar, Alla artiklar | Latest issue, Earlier issues, Earlier insights, All insights |
| Back link on column pages | ← Alla nummer av & Beyond → ← Alla artiklar | ← All issues of & Beyond → ← All insights |

The articles intro and its meta description are three sentences already on the home pages.
No longer shown: year and week in the archive and on the home pages (replaced by the number), topic labels per row, the always visible topic filter, and the RSS link beside the Swedish form (RSS stays in the footer).

## Tests
- `bin/test-home-editorial.py`: newer column, newer letter and a still newer unpublished pair per language; then the real register's order against each page, menu, links, anchors, hreflang, sitemap.
- Every other `bin/test-*.py` and the HTML check.
- Playwright at 1440, 1280 and 390, both languages: overflow, topic views, focus, contrast, menu, language switch, form and booking targets.
