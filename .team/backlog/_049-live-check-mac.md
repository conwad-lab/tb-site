---
id: 049
title: "Läs livesidan och kontrollera länkar från värd-Macen"
parked-until: 048
---

## Outcome
Teamet får en daterad kontroll av https://transformationbeyond.se/ från värd-Macen även när molnmiljön saknar åtkomst.

## Why
Molnets nätblockering gör att Conny saknar underlag om den publicerade sidan och dess länkar.

## Signal
Nästa körning på värd-Macen visar hämtad sida, två helsidesbilder och faktiska svar för varje kontrollerad länk.

## Acceptance criteria
- [ ] Rutinen anger hur skriptet körs på värd-Macen och var resultatet kan läsas. En körning därifrån redovisas.
- [ ] Livesidan läses vid 1440×900 och 390×844. Helsidesbilder tas efter scroll till sidans slut.
- [ ] Varje href utom e-post kontrolleras. Rapporten visar mål och svarskod, med 200 som godkänt svar. Ett trasigt mål märks ut.
- [ ] Vid nätfel framgår vad som inte kunde kontrolleras och varför. Ett uteblivet svar får aldrig räknas som godkänt.

## Out of scope
- Enbart skript och körinstruktion. Inga ändringar av sidor, drift, behörigheter eller regelbok.

## Log
- 2026-12-18 PO: Kö (b), #140. Parkerad tills 048 är mergad enligt ”efter a”.

— Product Owner (Codex) on behalf of Conny Wadbro
