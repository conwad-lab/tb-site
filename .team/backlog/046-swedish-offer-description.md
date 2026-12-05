---
id: 046
title: "Svensk erbjudandetext i strukturerade data"
---

## Outcome
Den som läser erbjudandet i strukturerade data på `/sv/` får samma beskrivning av AI Value Review på svenska som den engelska texten ger i dag.

## Why
Conny godkände förslag A den 5 december 2026. Godkännandet gäller översättningen av `ProfessionalService.makesOffer.description` i `sv/index.html`.

## Signal
Efter publicering läser koordinatorn JSON-LD från https://transformationbeyond.se/sv/ och antecknar datum och den observerade erbjudandetexten i loggen. Signalen är att fältet återger planens svenska text ordagrant.

## Acceptance criteria
- [ ] Den svenska sidans JSON-LD går att tolka och beskrivningen motsvarar planens svenska text.
- [ ] Endast den strängen skiljer sig i sidans källfil. Alla övriga JSON-LD-fält, synlig text, geografi och den engelska sidan behåller sina tidigare värden.
- [ ] Det nya regressionstestet påvisar språkfelet på basversionen och klarar den översatta versionen.

## Vad blir publikt?
Den svenska beskrivningen kan läsas av sökmotorer som hämtar erbjudandets strukturerade data från `/sv/`.

## Log
2026-12-05 godkände Conny att flytta förslaget till Kö. Planerad som 046.

— Coordinator (Codex) on behalf of Conny
