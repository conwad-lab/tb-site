---
id: 065
title: "Tydlig avsändare och befintlig kontaktväg"
---

## Outcome
Startsidor och artiklar visar en tydlig avsändare och leder till befintlig boknings- eller kontaktväg utan onödiga omvägar.

## Why
Besökaren ska förstå vem som står bakom innehållet och kunna gå vidare efter att ha läst. Recommendation B valdes av Conny och finns som separat draft i PR #157. Denna story dokumenterar det redan avgränsade arbetet; den är inte ett nytt bygguppdrag.

## Signal
När publicering särskilt godkänts: en besökare på SV/EN kan nå avsändarens befintliga LinkedIn-profil och öppna befintlig Cal.com-väg eller e-post utan att behöva leta; artikelns avsändarlänk når namnankaret. Faktisk klick-/konverteringsmätning ingår inte.

## Acceptance criteria
- [ ] Grundarens namnrad och befintliga LinkedIn-länk på båda startsidorna, efter rubrik i både DOM och visuell ordning; stabilt Person-id och ankare.
- [ ] Första röda bandet, erbjudandets kontaktlänk och befintlig nedre CTA når oförändrad Cal.com-adress; mailto-reserv utan JS och lokaliserad synlig ny-flik-indikation endast när ny flik verkligen öppnas.
- [ ] Artikelbyline länkar till rätt språkversion av avsändarankaret; artikeln har kort avsändarblock efter oförändrad brödtext; befintlig boknings- och e-postväg. 14 artiklar, två startsidor, ingen ändring av innehåll eller arkiv.
- [ ] Riktade regressionstester, HTML-kontroll, ordinarie tester, 1440×900 och 390×844 skärmbilder före/efter, 320px motprov. Ingen överspill eller osynlig bokningslänk. Verifierad länk eller tydlig ej-kontrollerad avvikelse (Operatör). Oberoende verifiering på sista kod-head före release.
- [ ] PR #157 förblir draft tills Conny uttryckligen godkänner ready plus möjlig merge/publicering på aktuell head. Ingen ny tracking, guide eller publicering i denna story-registrering.

## Out of scope
- Ny guide/landningssida, formulär, tracking, archive/import, nya kontaktdestinationer, pris, nytt grundarpåstående utöver namn/funktion, ny bild, CNAME, regelbok/workflows/permissions.
- Befintliga #144 och övriga stories.

## Log
- 2026-12-29: Conny valde B och godkände separat draft; PR #157 skapades. Rättningar S1/N1 på e2b60d0; därefter separat privat Codex-granskning. Ingen releasegodkännande.
- 2026-12-30 PO: formell dokumentation i efterhand; länka endast till befintlig draft, inte ny branch/build. Formellt plan attack, PR-bilaga och Judge kvar; status ej godkänd. Denna board-draft får inte mergas utan separat mandat.
