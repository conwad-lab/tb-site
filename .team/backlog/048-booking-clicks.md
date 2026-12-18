---
id: 048
title: "Dagliga klick per bokningsknapp"
---

## Outcome
Conny kan läsa hur många gånger besökare klickar på varje bokningsknapp per dag på de båda startsidorna.

## Why
Det första steget mot ett betalt samtal är att besökaren visar intresse. Klickstatistiken visar var det sker. Den säger inget om genomförda bokningar eller betalningar.

## Signal
Efter publicering jämför Conny dagsvärden före och efter ett kontrollklick på varje plats. Varje klick ska öka rätt räknare med ett.

## Acceptance criteria
- [ ] Planen anger var siffrorna lagras och hur Conny läser dem ur repot eller sajtens egen ändpunkt. Om egen mottagning saknas krävs beslut enligt `.team/notes/decision-booking-counter.md` före bygge.
- [ ] På / och /sv/ räknas varje aktivering en gång per knapp och dag. Hero, erbjudande och bokningsband går att särskilja. Menyplaceringen i ordern kräver besked enligt samma notis. Vanlig navigering får inte redovisas som bokningsklick.
- [ ] Kontroll med två olika dagar visar separata summor. Sidvisning utan klick ökar ingen summa.
- [ ] Egen räknare utan cookies, tredjepartsskript, personuppgifter eller besökaridentifierare. Bokningsvägen fungerar även när räknaren är otillgänglig.
- [ ] All text, alla länkar inklusive Cal.com, pris och kontaktadress förblir oförändrade.

## Out of scope
- Nya knappar, spårning av enskilda besökare, bokningsutfall och ändrad synlighet.

## Log
- 2026-12-18 PO: Kö (a), #140. Beslutet gäller egen räknare. Mottagare och menyval är öppna inför planering.

— Product Owner (Codex) on behalf of Conny Wadbro
