---
id: 064
title: "Artiklar och & Beyond som två ingångar"
---

## Outcome
Menyn har två val, Artiklar (engelska: Insights) och & Beyond. Artiklar visar krönikorna, & Beyond visar bara de numrerade veckobreven. Startsidornas redaktionella del har samma två avsnitt, med krönikan större.

## Why
Krönikor och veckobrev låg i samma lista. Besökaren ska se att det är två slags texter från en avsändare, med en gemensam prenumeration.

## Signal
En ny krönika i `_beyond/` leder Artiklar och en ny numrerad text leder & Beyond, utan annan ändring.

## Acceptance criteria
- [ ] `_beyond/` är enda källan. `published: false` syns ingenstans. Inga texter i `_beyond/` ändras.
- [ ] Artiklar: senaste krönikan först, tidigare därefter. Ingen tom sektion. Inget ämnesfilter förrän minst sex artiklar har ämne.
- [ ] & Beyond: bara veckobrev, numret i egen kolumn, befintligt anmälningsformulär i det marinblå fältet.
- [ ] Startsidorna: allt utanför den redaktionella delen är oförändrat, utom det nya menyvalet och RSS i sidfoten.
- [ ] Samma ram överallt (Conny 2026-12-28: "Harmonisera helt"): startsidor, översikter, krönikor, nummer och 404 har samma namn, meny, språkväxlare och sidfot, med rätt avsnitt markerat. Färger och typsnitt definieras en gång. Lässidorna behåller sin smala lässpalt.
- [ ] Texternas adresser, canonical, språkpar, RSS-flöde, Cal.com-länk och gamla ankare fungerar som förut.
- [ ] Mobil: text och läs-länk före bild och formulär. Ingen vågrät rullning vid 1440, 1280 och 390.
- [ ] Ingen merge före Connys beslut.
