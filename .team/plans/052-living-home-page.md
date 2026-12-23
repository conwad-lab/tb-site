---
id: 052
verdict: plan
---

# Plan 052 — Levande startsida med case och krönika

Story: `.team/backlog/052-living-home-page.md`

## Approach
The experience section moves above the method section and gets three cases in the existing three-column grid. The & Beyond include picks the newest `kind: sunday-column` as lead article and the newest numbered letter as a smaller surface, both from `_beyond/` in the page's language. Letters get a `topics:` list. The archive keeps one chronological list, and topic links filter it with CSS `:target` and `:has()`, without script. Browsers without `:has()` show the whole list. Separate topic pages were rejected: they would repeat the same few texts on thin pages.

The site lacked the newest published column (Substack, 20 December, both languages). It is added as an excerpt with a link, the form Conny chose for the previous column on 13 December (PR 137). The text and the cover are the published ones, the cover scaled to 1200×630.

Story and plan are in the same PR as the code instead of a board PR, because Conny ordered one candidate and no merge before his approval, and a board PR would be a merge to `master`.

Touches the price block: no. Booking CTA: no. Footer: no. Founder claims: yes, so risk is human-merge.

## Estimate
size: M
risk: human-merge
files: 30
codex-rounds: 2
builder: claude — the layout of the lead article and the cases is a design choice the plan cannot settle
codex-model: —
model: strongest — human-merge risk (founder claims)

## Files
- `index.html`, `sv/index.html` — section order, cases, menu order
- `_includes/latest-letter-cover.html`, `_includes/beyond-date.html`, `_includes/beyond-topics.html`, `_data/beyond_topics.yml`
- `_layouts/beyond-base.html` — menu order, author and date metadata, hreflang to itself and x-default, Article JSON-LD
- `_layouts/beyond-letter.html` — topic links
- `beyond/index.html`, `beyond/en/index.html` — topic entries, topic labels, "Söndagskrönika" for columns
- `_beyond/*.md` — `topics:` in the front matter, two new excerpts, no change to published text
- `assets/site.css`, `assets/archive.css`, `assets/beyond.css`, `assets/beyond/kronika-leverera/`
- `bin/test-home-editorial.py` (new), `bin/test-home-offer.py`, `README.md`
- `bin/import-beyond.py`, `bin/test-import-beyond.py` (new), `.github/workflows/pr-check.yml`, `.github/pages/` (new), `.gitignore`, `AGENTS.md` (the CI-only checks line) — added after the Judge's N1, on Conny's order

## Copy strings (old → new)
| Place | Old | New |
|---|---|---|
| Menu order | What we do · How we work · One way to start · Experience | What we do · Experience · How we work · One way to start (same in Swedish) |
| `#grundaren` | one paragraph, two examples | intro and three cases, see the story |
| `#beyond` label | — | Senaste krönikan / Latest column; Läs krönikan / Read the column |
| Letter label | Senaste brevet / Latest letter | Senaste veckobrevet / Latest weekly letter |
| Archive | — | Alla / All, Kommersiell transformation / Commercial transformation, AI i praktiken / AI in practice, Governance |
| Letter pages | — | Ämnen / Topics |

## Topics per text
| Text | Topics |
|---|---|
| #1 58 companies | AI in practice |
| #2 The next colleague | AI in practice, Governance |
| #3 The Riksbank | AI in practice, Governance |
| #4 Who can step in | Commercial transformation, Governance |
| Column: second brain (en) | AI in practice |
| Column: A quote is a promise | Commercial transformation |

## Tests
- `JEKYLL="bundle exec jekyll" JEKYLL_DIR=<gem dir> python3 bin/test-home-editorial.py`: builds with a newer published text and a still newer unpublished one per language, then checks both home pages, both archives, feed, sitemap, links, anchors, hreflang and Article data.
- `bin/test-home-offer.py`: the approved copy, now with the cases before the method.

## Risks / watch out for
- PR 137 changes the same line in `beyond/index.html`; whichever merges second needs a small conflict fix, and its column needs `topics:`.
- `future: true` in `_config.yml` means a future date does not hold a text back. Use `published: false`.
- RSS subscribers get the Swedish column as a new entry on merge.

## Out of scope
- See the story.

## Plan attack
Requested from Codex on the PR together with the review.

— Architect (Claude) on behalf of Conny Wadbro
