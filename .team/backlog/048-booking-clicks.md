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
- [ ] Planen anger var siffrorna lagras och hur Conny läser dem ur repot eller sajtens egen ändpunkt. Om egen mottagning saknas krävs beslut om mottagare före bygge.
- [ ] På / och /sv/ räknas varje aktivering en gång per knapp och dag. Hero, erbjudande och bokningsband går att särskilja. Menyplaceringen i ordern kräver besked enligt nedan. Vanlig navigering får inte redovisas som bokningsklick.
- [ ] Kontroll med två olika dagar visar separata summor. Sidvisning utan klick ökar ingen summa.
- [ ] Egen räknare utan cookies, tredjepartsskript, personuppgifter eller besökaridentifierare. Bokningsvägen fungerar även när räknaren är otillgänglig.
- [ ] All text, alla länkar inklusive Cal.com, pris och kontaktadress förblir oförändrade.

## Out of scope
- Nya knappar, spårning av enskilda besökare, bokningsutfall och ändrad synlighet.

## Decision needed: mottagare för klickräknaren

Rekommendation: Be Conny ange en godkänd egen mottagare för dagsräknarna innan bygget startar. README.md beskriver statisk GitHub Pages och repot anger ingen skrivbar ändpunkt.

## Decision needed: menyvalet i klickräkningen

Rekommendation: Räkna bara de tre befintliga bokningslänkarna per startsida och lämna menyn utanför tills den har en bokningsknapp. ”The review” och ”Genomlysningen” går till erbjudandet (#review).

## Log
- 2026-12-18 PO: Kö (a), #140. Beslutet gäller egen räknare. Mottagare och menyval är öppna inför planering.

- 2026-12-18 PO: Beslutsfrågorna från #141 finns nu här eftersom #143 inte innehöll notisen. Inget nytt beslut.

— Product Owner (Codex) on behalf of Conny Wadbro
