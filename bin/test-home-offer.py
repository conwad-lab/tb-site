#!/usr/bin/env python3
"""Check the approved home-page copy, old anchors, booking targets and that no trace of the former fixed-price offer is left."""

from html.parser import HTMLParser
from pathlib import Path
import json
import re
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parents[1]
CAL = "https://cal.com/conny-wadbro-impk9g/architecture-review"
MAIL = "contact@transformationbeyond.se"
OLD = re.compile(
    r"value review|75[\s\u00a0]?000|genomlysning|scoping call|sample-management-memo|makesOffer|"
    r"two[- ]week|två veckor|tvåveckor|fixed[- ]price|fast pris|AI-rådgivning|AI advisory", re.I)
INCLUDE = "_includes/latest-letter-cover.html"

COPY = {
    "index.html": ["""Win business you can deliver profitably.
Transformation & Beyond helps leadership teams change how their business sells and delivers, from setting direction to putting change into practice. That includes which deals you choose, how you price them and what you promise.
The business sets the direction. Technology makes new ways of working possible. Law makes clear the terms on which we can act. You have to keep all three in mind at once, before prices and promises are locked in.
Book an introductory call""", """Business first, with AI as support
Conny Wadbro, founder · LinkedIn
For more than 20 years, I have worked in commercial leadership and technology, with law as part of the commercial and contract negotiations. AI has made that combination relevant in a new way. The technology does not create the business value by itself. The value comes from what it lets you change.
We use AI to look for patterns and exceptions in the material. You make the decisions.
Experience in practice
Three examples from my earlier career. I leave the companies unnamed.
From consulting hours to services
The work was to move from selling consulting hours to service offerings close to the customer's business. The offerings were built for recurring revenue, with clear responsibility for delivery.
From individual selling to a commercial organisation
As CCO and head of sales, I led the change from individual selling to a commercial organisation with clear roles and shared ways of working. Sales, delivery and contracts came together earlier, while the price and the promises could still be changed.
A standard core, with change in the customer's hands
In ERP and security deals, we standardised most of the solution so that customers could own their ability to change. That includes organisation, responsibilities and ways of working, not just the systems.
How we work
We start with what the business needs to achieve and which assumptions should be questioned. We then test ways of working in the customer's real operating environment and whether the change holds up commercially.
Our approach draws on First Principles, Design Thinking and Business Model Canvas.
Governance is part of the work throughout: mandate, data, risk and accountability. We test the business value from the start, not just at the end.
One way to start: your next major bid
We compare a deal you have delivered with a bid you have coming up. What did you promise? What did you charge for? What did it take to keep the promise?
Together, sales, delivery and legal review the exceptions that could change the deal. You get a recommendation: submit the bid, change it or walk away. You also get criteria to use on the next deal.
This is one example of a first assignment. We agree on scope, timing and price once we understand what you need. We do not replace your legal counsel.""", """Book an introductory call→
Tell us what you want to change in how you sell and deliver. Book a time or write to contact@transformationbeyond.se."""],
    "sv/index.html": ["""Vinn affärer ni kan leverera lönsamt.
Transformation & Beyond hjälper ledningar att förändra hur verksamheten säljer och levererar, från att sätta riktningen till att genomföra förändringen. Det gäller vilka affärer ni väljer, hur ni prissätter dem och vad ni lovar.
Affären sätter riktningen. Tekniken gör nya arbetssätt möjliga. Juridiken klargör på vilka villkor vi kan agera. Man måste hålla alla tre i huvudet samtidigt, innan pris och löften låses.
Boka ett inledande samtal""", """Affären först, AI som stöd
Conny Wadbro, grundare · LinkedIn
I över 20 år har jag arbetat med kommersiellt ledarskap och teknik, med juridiken som en del av affärs- och avtalsförhandlingarna. AI har gett den kombinationen en ny relevans. Det är inte tekniken i sig som skapar affärsvärdet, utan vad den gör möjligt att förändra.
Vi använder AI för att söka efter mönster och avsteg i underlaget. Besluten fattar ni.
Erfarenhet i praktiken
Tre exempel ur min tidigare yrkeskarriär. Bolagen är inte namngivna.
Från konsulttimmar till tjänster
Arbetet gick ut på att gå från sålda konsulttimmar till tjänsteerbjudanden nära kundens verksamhet. Erbjudandena byggdes för återkommande intäkter, med ett tydligt ansvar för leveransen.
Från individuell försäljning till en kommersiell organisation
Som CCO och säljchef ledde jag förändringen från individuell försäljning till en kommersiell organisation med tydliga roller och gemensamma arbetssätt. Sälj, leverans och avtal kom samman tidigare, medan pris och löften fortfarande gick att ändra.
Standard i grunden, förändring i kundens händer
I ERP- och säkerhetsaffärer standardiserade vi huvuddelen, så att kunden själv äger möjligheten att förändra. Det gäller även organisation, ansvar och arbetssätt, inte bara systemen.
Så arbetar vi
Vi börjar med vad verksamheten behöver uppnå och vilka antaganden som behöver omprövas. Därefter prövar vi arbetssätt i kundens verklighet och om förändringen håller kommersiellt.
Arbetssättet bygger på First Principles, Design Thinking och Business Model Canvas.
Governance finns med genom hela arbetet: mandat, data, risk och ansvar. Affärsvärdet prövas från början, inte först vid slutet.
Ett sätt att börja: nästa stora anbud
Vi jämför en affär ni har levererat med ett anbud ni står inför. Vad lovade ni? Vad tog ni betalt för? Vad krävdes för att hålla löftet?
Sälj, leverans och juridik prövar tillsammans de avsteg som kan förändra affären. Ni får en rekommendation: lämna anbudet, ändra det eller avstå. Ni får också kriterier att använda i nästa affär.
Det är ett exempel på ett första uppdrag. Omfattning, tid och pris bestämmer vi när vi har förstått vad ni behöver. Vi ersätter inte er jurist.""", """Boka ett inledande samtal→
Berätta vad ni vill förändra i hur ni säljer och levererar. Boka en tid eller skriv till contact@transformationbeyond.se."""],
}
ANCHORS = {
    "index.html": ("darfor", "praktiken", "arbetssatt", "review", "efter", "grundaren", "kontakt", "book-cta"),
    "sv/index.html": ("darfor", "praktiken", "arbetssatt", "review", "efter", "grundaren", "kontakt", "book-cta"),
}
SUBJECT = {"index.html": "Introductory call", "sv/index.html": "Inledande samtal"}
LETTER = (
    "In my open weekly letter, I test my own thinking against research, practical experience and the perspectives of others. "
    '<a href="{{ latest.url | relative_url }}">Read the latest issue.</a>',
    "I mitt öppna veckobrev prövar jag mina egna tankar mot forskning, praktisk erfarenhet och andras perspektiv. "
    '<a href="{{ latest.url | relative_url }}">Läs senaste numret.</a>',
    'id="beyond"',
    '<h2><span class="red">&amp;</span> Beyond</h2>',
)


class Text(HTMLParser):
    SKIP = {"script", "style", "svg", "video"}

    def __init__(self):
        super().__init__()
        self.skip = 0
        self.ids, self.hrefs, self.text = [], [], ""

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.skip += tag in self.SKIP
        if attrs.get("id"):
            self.ids.append(attrs["id"])
        if tag == "a":
            self.hrefs.append(attrs.get("href", ""))

    def handle_endtag(self, tag):
        self.skip -= tag in self.SKIP

    def handle_data(self, data):
        if not self.skip:
            self.text += data


def flat(text):
    return re.sub(r"\s+", " ", text).strip()


failures = []
for path, blocks in COPY.items():
    source = (ROOT / path).read_text(encoding="utf-8")
    page = Text()
    page.feed(source)
    text, at = flat(page.text), 0
    for block in blocks:
        found = text.find(flat(block), at)
        if found < 0:
            failures.append(f"{path}: approved copy missing or out of order: {flat(block)[:60]!r}")
        else:
            at = found + 1
    for anchor in ANCHORS[path]:
        if page.ids.count(anchor) != 1:
            failures.append(f"{path}: expected one id {anchor!r}")
    for href in page.hrefs:
        if href.startswith("#") and href[1:] not in page.ids:
            failures.append(f"{path}: dead anchor {href!r}")
    if source.count(f"var CALCOM_URL = '{CAL}';") != 1 or f"mailto:{MAIL}" not in source:
        failures.append(f"{path}: booking or contact target changed")
    if f"mailto:{MAIL}?subject={SUBJECT[path]}" not in map(unquote, page.hrefs):
        failures.append(f"{path}: expected the mail subject {SUBJECT[path]!r}")
    ld = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', source, re.S)[1])
    if "makesOffer" in ld or ld.get("email") != MAIL:
        failures.append(f"{path}: JSON-LD still holds an offer or lost the contact address")

include = (ROOT / INCLUDE).read_text(encoding="utf-8")
for token in LETTER:
    if include.count(token) != 1:
        failures.append(f"{INCLUDE}: expected one {token!r}")
for path in (*COPY, INCLUDE, "_layouts/beyond-base.html"):
    for number, line in enumerate((ROOT / path).read_text(encoding="utf-8").splitlines(), 1):
        if match := OLD.search(unquote(line).replace("&nbsp;", " ")):
            failures.append(f"{path}:{number}: trace of the former offer: {match[0]!r}")

if failures:
    print(*failures, sep="\n")
    raise SystemExit(1)
print("ok")
