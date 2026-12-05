---
id: 046
verdict: plan
---

# Plan 046 — Svensk erbjudandetext i strukturerade data

Story: `.team/backlog/046-swedish-offer-description.md`

## Approach
Ersätt ett strängvärde i JSON-LD-blocket för ProfessionalService på den svenska startsidan. Ordförrådet följer sidans synliga erbjudande, inklusive ”agentiska mognad” och ”beslutsunderlag för ledningen”.

## Baseline
2026-12-05. GitHubs Pages-API rapporterade `built` för master `1fad35dfb2ea025f343ac699cf49977e886f9a21`. Playwright med Chrome hämtade den publicerade `/sv/` med HTTP 200 och läste den engelska strängen nedan ur DOM vid båda bredderna. Efter scrollning genom hela sidan togs lokala helsidesskärmbilder vid 1440 × 900 och 390 × 844. Bilderna blev 1440 × 11168 respektive 390 × 11569 px.

Repots HTML-kontroll kördes på ett separat utdrag av samma master-commit och avslutades med kod 0.

Länkkontrollen gjorde GET mot 24 unika HTTP(S)-adresser i sidans `href`, inklusive resurser. 22 gav slutstatus 200. Alla navigerbara länkar gav 200, inklusive bokningen, provmemot och Dignami. De fem lokala fragmenten hade motsvarande element-ID. `https://fonts.googleapis.com/` och `https://fonts.gstatic.com/` gav 404 på roten. Båda är preconnect-adresser. Den länkade Google Fonts-stilmallen gav 200. Mailadresser var undantagna.

## Estimate
size: S
risk: plain
files: 2
codex-rounds: 1
builder: codex-cli — repots ordinarie byggare
codex-model: sol — liten, avgränsad översättning med fastställd ordalydelse
model: light

## Files
- `sv/index.html` — den svenska beskrivningen i JSON-LD.
- `bin/test-sv-offer-description.py` — nytt regressionstest med Pythons standardbibliotek.

## Copy
Synliga textändringar: inga. Prisblock, bokningsknapp och sidfot berörs inte.

Gammalt JSON-LD-värde: Fixed-scope two-week AI value review for the leadership team: up to six leadership interviews, agentic-maturity assessment, gap analysis against six questions, management decision memo with resolvable citations.

Nytt JSON-LD-värde: En tvåveckors AI-genomlysning med fast omfattning för ledningsgruppen. Den omfattar upp till sex intervjuer med ledningen, en bedömning av er agentiska mognad, en gapanalys utifrån sex frågor och ett beslutsunderlag för ledningen med hänvisningar till källor som går att kontrollera.

## Work order
```
Goal: Ge ProfessionalService.makesOffer.description i sv/index.html den beslutade svenska texten.
May touch:
sv/index.html
bin/test-sv-offer-description.py
Steps:
1. Lägg till bin/test-sv-offer-description.py. Läs sv/index.html relativt testfilens katalog. Använd html.parser.HTMLParser för JSON-LD-skript och json.loads för innehållet. Kräv exakt ett ProfessionalService-objekt med inLanguage "sv" och jämför dess makesOffer.description med hela den svenska strängen i steg 2. Testet ska ge ett begripligt fel och en felkod om objektet saknas eller om texten avviker. Kör först på mastertexten och bekräfta att just beskrivningskontrollen faller.
2. Ersätt endast värdet för makesOffer.description i det objektet med följande text, ordagrant:
En tvåveckors AI-genomlysning med fast omfattning för ledningsgruppen. Den omfattar upp till sex intervjuer med ledningen, en bedömning av er agentiska mognad, en gapanalys utifrån sex frågor och ett beslutsunderlag för ledningen med hänvisningar till källor som går att kontrollera.
3. Kör Proof igen. Granska diffen för sv/index.html och kontrollera att enda ändringen är strängbytet.
Proof: bin/test-sv-offer-description.py — python3 bin/test-sv-offer-description.py
Must not: commit or push; touch any file not under May touch; add dependencies; weaken tests; change any other JSON-LD field, visible copy, geography, price, booking URL, footer or English page.
```

## Steps
Byggaren kör arbetsordern och verifierar dess diff mot basversionen.

## Tests
Kör Proof och repots HTML-kontroll enligt AGENTS.md. Byggaren kontrollerar sedan den byggda svenska sidan med Playwright vid båda baslinjebredderna, tar helsidesskärmbilder efter scrollning och upprepar länkkontrollen. Läs även det tolkade JSON-LD-värdet i DOM vid båda bredderna.

## Risks / watch out for
Bevara åtskillnaden mellan upp till sex intervjuer och de sex frågor som gapanalysen gäller. ”Fast omfattning” avser uppdragets innehåll.

## Out of scope
Övriga metadata och erbjudandets synliga presentation.

— Coordinator (Codex) on behalf of Conny
