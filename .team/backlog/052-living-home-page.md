---
id: 052
title: "Levande startsida med case och krönika"
---

## Outcome
Startsidorna visar tre anonymiserade case före metoderna. Den senast publicerade krönikan är huvudartikel, det senaste veckobrevet har en egen mindre yta, och arkivet har tre ämnesingångar.

## Why
Connys uppgift den 23 december 2026: han vill ha en levande webb där besökaren ser erfarenheten före metoden och möts av hans senaste text.

## Signal
När en ny krönika eller ett nytt brev läggs i `_beyond/` och slås ihop visar båda startsidorna texten utan annan ändring.

## Acceptance criteria
- [ ] Erfarenhet kommer före metoder på `/` och `/sv/`, även i menyerna.
- [ ] Tre case utan bolagsnamn, siffror eller resultatlöften, med texten nedan.
- [ ] Senast publicerade krönika är huvudartikel med ingress, länk, författare, datum och plats för godkänd illustration. Utan bild blir det ingen tom ram.
- [ ] Senaste veckobrevet är en separat, mindre yta.
- [ ] Ämnesingångarna Kommersiell transformation, AI i praktiken och Governance i båda arkiven. Varje text listas en gång och inga nya sidor skapas.
- [ ] Innehållet kommer från `_beyond/` vid bygget. Ett dokument med `published: false` syns ingenstans.
- [ ] Oförändrat: befintliga adresser och ankare, brevens text, prenumerationen, RSS-adressen, Cal.com-URL:en, kontaktadressen, `CNAME`, `_config.yml` och visuell identitet.
- [ ] Importen kräver giltiga ämnen, på båda språken och för både brev och krönika. Saknade eller felaktiga ämnen stoppar importen med ett tydligt besked. `pr-check` prövar det (Conny 2026-12-23, efter domarens N1).
- [ ] Crawlbar HTML, metadata, författare och datum, canonical, ömsesidig hreflang, webbplatskarta och Article-schema.
- [ ] Ingen vågrät rullning vid 1440×900 och 390×844 på båda språken. Alla interna länkar fungerar.
- [ ] **Ingen merge före Connys uttryckliga godkännande av just den här kandidaten.** Undantaget från Codex gällde bara PR 150.

## Källa för påståenden om grundaren
Connys uppgift den 23 december 2026, ordagrant:
1. "från konsulttimmar till verksamhetsnära tjänsteerbjudanden, återkommande intäkter och tydligt leveransansvar"
2. "från individuell försäljning till kommersiell organisation genom CCO/säljchefsansvar, roller, arbetssätt och tidigare samverkan sälj, leverans och avtal"
3. "standardisera huvuddelen i ERP och säkerhetsaffärer så att kunden själv äger möjlighet att förändra, även organisation, ansvar och arbetssätt"

"Inga bolagsnamn, överdrifter eller budskap att kundanpassa allt."

"medan pris och löften fortfarande gick att ändra" i case 2 bygger på Connys publicerade krönika den 20 december ("Vi började ta in den leveransansvariga redan före offerten").

## Text, svenska

**Erfarenhet i praktiken**

Tre exempel ur min tidigare yrkeskarriär. Bolagen är inte namngivna.

**Från konsulttimmar till tjänster**

Arbetet gick ut på att gå från sålda konsulttimmar till tjänsteerbjudanden nära kundens verksamhet. Erbjudandena byggdes för återkommande intäkter, med ett tydligt ansvar för leveransen.

**Från individuell försäljning till en kommersiell organisation**

Som CCO och säljchef ledde jag förändringen från individuell försäljning till en kommersiell organisation med tydliga roller och gemensamma arbetssätt. Sälj, leverans och avtal kom samman tidigare, medan pris och löften fortfarande gick att ändra.

**Standard i grunden, förändring i kundens händer**

I ERP- och säkerhetsaffärer standardiserade vi huvuddelen, så att kunden själv äger möjligheten att förändra. Det gäller även organisation, ansvar och arbetssätt, inte bara systemen.

## Text, engelska

**Experience in practice**

Three examples from my earlier career. I leave the companies unnamed.

**From consulting hours to services**

The work was to move from selling consulting hours to service offerings close to the customer's business. The offerings were built for recurring revenue, with clear responsibility for delivery.

**From individual selling to a commercial organisation**

As CCO and head of sales, I led the change from individual selling to a commercial organisation with clear roles and shared ways of working. Sales, delivery and contracts came together earlier, while the price and the promises could still be changed.

**A standard core, with change in the customer's hands**

In ERP and security deals, we standardised most of the solution so that customers could own their ability to change. That includes organisation, responsibilities and ways of working, not just the systems.

## Out of scope
- LinkedIn, Substack och story 048–050.
- Krönikan "Vad tillför mitt ja?" (PR 137) och övriga äldre krönikor som bara finns på Substack.

## Log
- 2026-12-23 PO: skapad från Connys uppgift samma dag.

— Product Owner (Claude) on behalf of Conny Wadbro
