---
id: 051
verdict: plan
---

# Plan 051 — Nytt huvudlöfte på startsidorna

Story: `.team/backlog/051-commercial-offer.md`

## Approach
`<main>` on both home pages is replaced by the approved copy, in the approved order. The approved text is a complete start page, so the sections it does not contain go. They sell or explain the replaced offer, or present the firm as an AI adviser. Header, hero film, red ampersand, booking bands, letter cover, contact and footer stay. New sections reuse the existing two-column (`.sk`) and three-column (`.arc`) grids. Touches the price block: yes, removed. Booking CTA: the English label changes, targets do not. Footer: text and links unchanged; the Swedish registration line gets `id="skane"`.

## Baseline
`master` at 1d02dc8: Test before commit exits 0 and all `bin/test-*.py` pass. Jekyll build (github-pages gem) screenshotted at 1440×900 and 390×844 for `/`, `/sv/`, `/beyond/`, `/beyond/en/`: no horizontal scroll, no failed requests. Links 200, LinkedIn 999.

## Estimate
size: M
risk: human-merge
files: 14
codex-rounds: 2
builder: claude — the layout of the new sections is a design choice the plan cannot settle
codex-model: —
model: strongest — human-merge risk (price and founder claims)

## Files
- `index.html`, `sv/index.html` — copy, menu, metadata, JSON-LD, mailto subject
- `_includes/latest-letter-cover.html` — the & Beyond text above the cover (used by the home pages only)
- `_layouts/beyond-base.html` — archive menu labels, default image alt
- `assets/site.css` — rules for the new sections, rules without markup removed
- `assets/og-1200x630.png` — same design without the line "The AI Value Review", same URL
- `bin/test-home-offer.py` — new
- `bin/test-hero-first-screen.py`, `bin/test-hero-motion.py`, `bin/test-lang-switch.py`, `bin/test-menu-icon.py`, `bin/test-mobile-menu.py`, `bin/test-beyond-en-archive.py` — checks for removed price, labels and diagram dropped
- `bin/test-sv-offer-description.py` — removed, it asserts the replaced offer
- `.team/reviews/`, `.team/PAPERCUTS.md`

## Copy strings (old → new)
The new body strings are verbatim in the story.

| Place | Old | New |
|---|---|---|
| h1 sv | AI-rådgivning för ledningsgruppen — affär, juridik och AI hos en rådgivare. | Vinn affärer ni kan leverera lönsamt. |
| h1 en | Commercial excellence, law and AI — in one advisor, not three consultancies. | Win business you can deliver profitably. |
| Hero text, both, now `#darfor` | two paragraphs and the Dignami line | the two approved intro paragraphs |
| Booking label en | Book a scoping call | Book an introductory call |
| Booking label sv | Boka ett inledande samtal | unchanged |
| Menu sv | Genomlysningen · Vem du får | Ett sätt att börja · Erfarenhet |
| Menu en | The review · Who you get | One way to start · Experience |
| `#praktiken` | three disciplines | Affären först, AI som stöd / Business first, with AI as support |
| `#arbetssatt` | three links, two companies | Så arbetar vi / How we work |
| `#review`, `#efter` | The AI Value Review with the price block; After the review | Ett sätt att börja: nästa stora anbud / One way to start: your next major bid |
| `#grundaren` | Who you get, four proofs | Erfarenhet i praktiken / Experience in practice |
| `#beyond` | letter cover only | the & Beyond text, then the unchanged cover |
| `#kontakt` | "Granska bygget innan du bokar samtalet." / "Review the build before you book the call.", price line | the booking band as heading, then the approved contact text |
| title, og:title | AI advisory / AI-rådgivning … | the h1 and the firm's name |
| description, og:description, JSON-LD description | fixed-price AI Value Review, 75 000 | first sentence of the approved intro |
| og:image:alt | … — The AI Value Review | Transformation & Beyond |
| JSON-LD `makesOffer` | AI Value Review, 75000 SEK | removed |
| mailto subject | AI Value Review | Inledande samtal / Introductory call |
| Removed | Dignami proof band, sketch and "gap" line, six questions and roles, the Skåne section, link to the sample memo | — |

## Steps
1. Edit the files above. 2. Test before commit and every `bin/test-*.py`. 3. Jekyll build, then on `/` and `/sv/` at both sizes: a first-viewport screenshot with the measured top of the booking band above the fold, full-page screenshots after scrolling to the bottom, overflow check, link and anchor check. 4. Diff the built site against the baseline: only the home pages, the two archive menus, CSS, the share image and the feed's build time may differ.

## Tests
- `bin/test-home-offer.py`: approved copy verbatim and in order, anchors, booking and contact targets, no trace of the former offer.

## Risks / watch out for
- Removing the Skåne section takes "AI-rådgivning i Malmö, Lund och Skåne" off the page, which can cost local search hits. JSON-LD `areaServed` and the footer keep the place.
- Social networks may show the old share image until their cache expires.
- The Cal.com event is still titled "Architecture Review — intro call". Only Conny can change it.

## Out of scope
- See the story. "Understand · Rethink · Rebuild" / "Förstå · Ompröva · Bygg om" stays as part of the visual identity.

## Plan attack
Codex on PR #148, head dbff45b, two findings:
- M1 (`#darfor` has no new target) — changed in plan: the id moves to the approved intro paragraphs in the hero on both pages; `bin/test-home-offer.py` checks it.
- M2 (no check that the booking band shows on the first screen) — changed in plan: step 3 measures the band's top in the first viewport at both sizes on both pages.

— Architect (Claude) on behalf of Conny Wadbro
