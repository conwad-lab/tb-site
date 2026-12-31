---
id: 066
title: "Ramfri mobilmenyknapp"
---

## Outcome
Hamburgerknappen i mobilmenyn (≤ 900 px) visas utan den vita 1 px-ramen, med samma 44 × 44 px träffyta, och får en tydlig fokusring bara vid tangentbordsnavigering.

## Why
Conny beställde 2026-12-31 den ramfria mobilmenyn och publicering via ordinarie teamflöde före lunch. Kandidaten finns som privat förhandsprov; den här storyn för den genom teamets flöde. Inget annat ändras.

## Signal
Efter merge: `https://transformationbeyond.se/assets/site.css` innehåller `.js-menu .menu-btn:focus-visible{` och inte `border:1px solid var(--on-blue)`, och `/` och `/sv/` vid 390 px visar ikonen utan ram. Läses från Macen; Conny kontrollerar live-sidan (Operator trigger).

## Acceptance criteria
- [ ] `assets/site.css`: exakt en rad ändrad (rad 35 på master `36cca32`), identisk med den beställda kandidaten: `border:1px solid var(--on-blue)` → `border:0` på `.js-menu .menu-btn`, och ny regel `.js-menu .menu-btn:focus-visible` med sajtens befintliga fokusring (vit kontur 3 px, svart skugga 8 px). Ingen annan rad, ingen annan publicerad fil.
- [ ] Oförändrat: 44 × 44 px träffyta, öppet/stängt-ikon (kryss), `aria-expanded`, länkar, språkval, Escape/Enter, no-JS-läget, pausknappen på filmen (`.motion`) och sidhuvudet från 901 px.
- [ ] En ny permanent, riktad regressionstestfil under `bin/` (publiceras inte, `_config.yml` utesluter `bin`), röd på master och grön på grenen.
- [ ] Builder och Judge kör var för sig hela **Test before commit** på PR:ens head: HTML-kollen, Playwright 1440×900 och 390×844 med helsidesskärmbilder efter rullning, länkkollen; skärmbilder vid båda bredderna bifogas PR:en. 1440 oförändrad mot master. Fokusringens kontrast mot sidhuvudet kontrolleras (WCAG AA).
- [ ] Ingen synlig text ändras. Pris, boknings-CTA, Cal.com-URL, kontaktadress och sidfot berörs inte.

## Out of scope
- Ny design, annan CSS, HTML, `assets/menu.js`, innehåll, krönika, guide, metadata.
- Story 065 / PR #157, story 052 och alla andra stories.
- Fysisk iPhone/Safari-körning (inte körd i förhandsprovet; inte krav här).

## Log
- 2026-12-31 PO: skapad på Connys beställning samma dag. Kandidat och privat förhandsprov finns utanför repot (se plan 066); det är underlag, inte formellt bevis.
