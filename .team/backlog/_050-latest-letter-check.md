---
id: 050
title: "Upptäck ett tomt Senaste brevet på båda startsidorna"
parked-until: 049
---

## Outcome
Teamet upptäcker före publicering om Senaste brevet saknas eller är tomt på / eller /sv/.

## Why
Läsaren behöver kunna hitta och öppna brevet från båda språkversionerna.

## Signal
Kontrollen godkänner dagens två startsidor och upptäcker ett tomt brevblock på vardera språkversionen i separata prov.

## Acceptance criteria
- [ ] Ett litet test eller en kontroll i pr-check granskar båda startsidornas resultat och anger vilken sida som fallerar.
- [ ] Saknat block, tomt block eller enbart sektionsrubrik utan brevtitel och läslänk ger fel. En tom titel eller ett tomt länkmål ger också fel.
- [ ] Visa ett godkänt prov med nuvarande innehåll och negativa prov för varje språk där den andra sidan är intakt.
- [ ] Testet kräver ingen viss brevutgåva och ändrar ingen publicerad text.

## Out of scope
- Sidändringar, nyhetsbrevets urval, översättning och publicering.

## Log
- 2026-12-18 PO: Kö (c), #140. Parkerad tills 049 är mergad enligt ”efter b”.

— Product Owner (Codex) on behalf of Conny Wadbro
