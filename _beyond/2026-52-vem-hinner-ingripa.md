---
title: 'Vem hinner ingripa innan beslutet är fattat? #4'
lead: AI kan göra mer än vi hinner granska. Då behöver vi bestämma var en människa faktiskt kan ändra utfallet.
date: '2026-12-21'
year: 2026
week: 52
lang: sv
alt_url: /beyond/2026-52-who-gets-to-change-the-decision/
image: /assets/beyond/nr4/sv/beyond-4-claude-header.png
topics: [commercial, governance]
---
<figure style="margin-inline:0">
  <img style="width:100%;height:auto;display:block" src="/assets/beyond/nr4/sv/beyond-4-claude-header.png" width="2400" height="1260" alt="En stor röd cirkel väger tyngre än många små prickar på en gungbräda.">
</figure>

Tänk dig att det är tio minuter till Kalle på julafton när driftchefen ringer. En sårbarhet i systemet som tar emot kundorder utnyttjas redan. Det finns en säkerhetsuppdatering, men den är inte testad i er miljö. Uppdaterar ni nu kan orderflödet stanna. Väntar ni kan skadan växa.

**Ett test för ledningsgruppen:** Välj ett beslut som är dyrt att få fel eller svårt att göra om. Ändra en sak i övningen: ett nytt besked kommer strax före beslutet, eller den som brukar fatta det går inte att nå. Vem får veta vad som ändrats, vem får säga kör eller vänta, och hinner den personen faktiskt göra det?

Ni kanske redan har övat på ett avbrott. Öva också på att själva läget förändras. Det krävs inget angrepp för att pröva beslutsvägen. Det kan räcka att en leverantör drar tillbaka sitt besked när ni ska ta nästa steg.

Av det jag läste den veckan stack två texter ut för mig: Anthropics rapport den 15 december och Satya Nadellas inlägg på söndagen den 20 december. [Microsofts vd Satya Nadella](https://www.linkedin.com/posts/satyanadella_the-asymmetry-of-fire-and-new-physics-of-share-7540441595351908353-P5ID/) pekar på just den tidspressen: om en sårbarhet redan utnyttjas kan tiden att testa en kritisk uppdatering krympa. Det är hans bedömning, inte ett mått på hur ofta det händer. Samtidigt kan mängden som behöver granskas växa.

## Mer att granska, mindre tid att agera

[Anthropic uppskattade](https://assets.claude.com/72628f1863c53432195db83279252dfd2cb53158.pdf#page=12) att det i maj 2026 skulle ha tagit över tio arbetsveckor per person i bolagets teknik- och forskningsgrupp att läsa en veckas agenttexter. Medan du läser fortsätter agenterna att skriva.

Det är beräknad lästid utifrån textmängd och antagen läshastighet, inte uppmätt granskningsarbete eller produktivitet. Men den säger något om vad som händer med ett arbetssätt som bygger på att en människa läser allt. Och det är inte säkert att mer kontroll löser problemet. I en [senare rapport](https://www.anthropic.com/institute/scaling-agents) bad ett agentteam en annan agent om lov drygt 61 000 gånger på en dag. Det var förfrågningar, inte beviljade godkännanden. Siffran säger inte om någon såg det som spelade roll.

När jag gör & Beyond låter jag flera modeller granska texten. Om de är oense om vad en källa säger öppnar jag originalet själv. Jag gör inte om hela deras läsning. Men om en källa inte bär min slutsats måste jag fortfarande kunna ändra texten innan den går ut.

Filosofen J. Adam Carter använder i [*Who acts when the machine decides?*](https://www.tandfonline.com/doi/full/10.1080/0020174X.2026.2685308) ett enklare exempel. Tänk dig att agenten gör ett köp som inte går att ångra. Om avbrytknappen dyker upp först efter köpet hade du ingen verklig möjlighet att stoppa det. Knappen fanns. Handlingsutrymmet gjorde det inte.

## Lägg granskningen där den kan ändra något

Jag känner igen det från tjänsteaffärer. Om en jurist kommer in innan vi har satt pris och villkor kan en invändning ändra vad vi erbjuder. Vi kan föreslå standard, ta betalt för det extra arbetet eller avstå från att lova det. Kommer samma invändning när offerten är färdig kan vi behöva öppna kalkylen igen. Juristen har inte blivit långsammare. Vi har bett om omdömet senare än vi behövde det.

Man brukar säga att man ska hålla två tankar i huvudet samtidigt. I en tjänsteaffär behöver jag hålla tre: vad kunden behöver och vill betala för, vad vi kan leverera och vad vi lovar i avtalet. Ändras en av dem påverkar det de andra.

Här kan AI ändra arbetsgången. Den kan jämföra utkastet med vårt standarderbjudande och flagga en avvikelse. Det kan vara en integration som vi behöver hålla igång. Då kan sälj, leverans och juridik pröva avsteget tillsammans, innan vi sätter priset. AI lyfter frågan. Vi avgör vad vi lovar och till vilket pris.

<figure style="margin-inline:0">
  <img style="width:100%;height:auto;display:block" src="/assets/beyond/nr4/sv/beyond-4-claude-fran-avsteg-till-beslut-sv.png" width="2400" height="1600" alt="En process i tre steg: välj det som kan ändra beslutet, väg samma fråga ur affär, leverans och juridik, och avgör innan beslutet låses. Illustrativ modell utan mätvärden.">
</figure>

Efterhandsgranskning kan förbättra nästa beslut. Den kan inte ersätta möjligheten att ingripa i det här. Det betyder inte att en människa ska granska allt tidigare. Forskare vid [MIT CISR](https://fenix.iseg.ulisboa.pt/downloadFile/1407508027558429/2026_0601_AIDecisionMatrix_SebastianWeillHaskampVo_261019_162927.pdf) föreslår två frågor: Hur entydigt är beslutet? Vad händer om det blir fel?

Ett [arbetspapper från MIT och Wharton](https://economics.mit.edu/sites/default/files/inline-files/AI_Design__Sufficient_Statistics%20Dec%209%202026.pdf#page=1) prövade en annan fråga i ett faktagranskningsexperiment: vilka fall kunde AI avgöra och vilka skulle lämnas till människor? Två upplägg som automatiserade de fall där modellen var mest säker fick ungefär samma träffsäkerhet. I det ena fick de mänskliga granskarna se modellens bedömning, i det andra inte. Det är inget facit för en säkerhetsuppdatering. Men det utmanar idén att det bästa alltid är att både AI och människor ska göra samma bedömning.

[Data & Society](https://datasociety.net/research-library/the-oversight-fallacy-why-ai-agents-require-more-than-humans-in-the-loop/) beskriver vad som krävs för att kunna ingripa. I sitt fältarbete såg forskarna hur viktigt det är att den ansvariga både kan upptäcka en avvikelse och hinner agera. Det är skillnad på att få ett larm och att veta vad man kan göra åt det.

Ett nordiskt bolag med en handfull agenter är inte Anthropic. Det behöver det inte vara. Poängen med testet är att hitta det steg som brister när något oväntat händer. Kommer beskedet för sent? Är det oklart vad det betyder? Eller når det en person som inte får fatta beslutet?

Vänta inte på att styrelsen frågar när ni senast prövade beslutsvägen och vad övningen visade.

**Veckans fråga:** Vilket beslut hos er borde ni öva på när underlaget ändras i sista stund?

Brottas ni med detta? Svara gärna i kommentarerna eller skriv till mig.

Vill du få & Beyond som mejl? [Prenumerera här](https://beyondbrev.substack.com/subscribe).

*Conny Wadbro, Transformation & Beyond*
