#!/usr/bin/env python3
"""Check the columns, letters and topic links on the home pages, the articles pages and in the archives (stories 052, 064),
and that every built page has the same header, menu and footer.

Usage:
  python3 bin/test-home-editorial.py                                    # sources only
  JEKYLL="bundle exec jekyll" python3 bin/test-home-editorial.py        # also builds a copy with fixtures

The build adds, per language, a newer published column and letter and a still newer
`published: false` column and letter, dated after the newest real text, then checks what each page and the feed show.
It also checks the links to articles on Substack only (_data/external_articles.yml): with a newer column, with newer drafts, and as published.
JEKYLL_DIR: the directory to run the JEKYLL command in (where the Gemfile is), never the repo root:
Jekyll would take _layouts from there. Not needed when BUNDLE_GEMFILE is set.
"""
from html import unescape
from html.parser import HTMLParser
from datetime import date, timedelta
from pathlib import Path
import json
import os
import re
import shlex
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://transformationbeyond.se"
HOME = {"sv": "sv/index.html", "en": "index.html"}
ARCHIVE = {"sv": "beyond/index.html", "en": "beyond/en/index.html"}
ARTICLES = {"sv": "sv/artiklar/index.html", "en": "insights/index.html"}
failures = []


def require(ok, message):
    if not ok:
        failures.append(message)


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.ids, self.links, self.alternates, self.rows = [], [], {}, []
        self.canonical = None
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.ids.append(a["id"])
        if tag == "a":
            self.links.append(a.get("href", ""))
        if tag == "li":
            self.rows.append((a.get("class") or "").split())
        if tag == "link" and a.get("rel") == "canonical":
            self.canonical = a["href"]
        if tag == "link" and a.get("rel") == "alternate" and a.get("hreflang"):
            self.alternates[a["hreflang"]] = a["href"]


# sources: experience before method, known topics, every text has one
for path in HOME.values():
    source = (ROOT / path).read_text(encoding="utf-8")
    order = [source.find(f'id="{i}"') for i in ("praktiken", "grundaren", "arbetssatt", "review")]
    require(-1 not in order and order == sorted(order), f"{path}: expected experience before method")
keys = re.findall(r"^- key: (\S+)", (ROOT / "_data/beyond_topics.yml").read_text(encoding="utf-8"), re.M)
IDS = {lang: dict(zip(keys, re.findall(rf"^  {lang}: .*\bid: ([\w-]+)", (ROOT / "_data/beyond_topics.yml").read_text(encoding="utf-8"), re.M))) for lang in HOME}
newest = date.min
columns = {lang: [] for lang in HOME}
for doc in sorted((ROOT / "_beyond").glob("*.md")):
    front = doc.read_text(encoding="utf-8").split("---\n", 2)[1]
    found = re.search(r"^topics: \[(.*)\]$", front, re.M)
    topics = [t.strip() for t in found[1].split(",")] if found else []
    require(topics and set(topics) <= set(keys), f"{doc.name}: expected topics from {keys}, got {topics}")
    if "kind: sunday-column" in front and not re.search(r"^published: false", front, re.M):
        columns["en" if re.search(r"^lang: en$", front, re.M) else "sv"].append(
            (re.search(r"^date: '?(\d{4}-\d\d-\d\d)", front, re.M)[1], f"/beyond/{doc.stem}/", topics))
    newest = max(newest, date.fromisoformat(re.search(r"^date: '?(\d{4}-\d\d-\d\d)", front, re.M)[1]))
# articles on Substack only: direct links, in Swedish, never pages of our own
EXTERNAL = "_data/external_articles.yml"
external = (ROOT / EXTERNAL).read_text(encoding="utf-8")
LINKS = [(day, url, json.loads(title)) for title, url, day in  # a quoted title is escaped as in JSON
         re.findall(r"^- title: (\".*\")\n  url: (https://\S+)\n  date: '(\d{4}-\d\d-\d\d)'\n  lang: sv$", external, re.M)]
require(len(LINKS) == len(re.findall(r"^- ", external, re.M)), f"{EXTERNAL}: expected title, https url, date and lang: sv in every entry")
newest = max([newest, *(date.fromisoformat(day) for day, _, _ in LINKS)])


def build(jekyll, source, out):
    run = subprocess.run([*shlex.split(jekyll), "build", "-s", str(source), "-d", str(out)],
                         cwd=os.environ.get("JEKYLL_DIR") or source.parent, capture_output=True, text=True)
    if run.returncode:
        raise SystemExit(run.stdout + run.stderr)


def editorial(html, lang):
    """The two parts between the offer and the contact section: the column, then the letter."""
    start = html.index('id="artiklar"' if lang == "sv" else 'id="insights"')
    lead, _, letter = html[start:html.index('id="kontakt"', start)].partition('id="beyond"')
    return lead, letter


def landings(name, html, lang, columns):
    """Where each topic link lands on an articles page: in the newest column with that topic, and nowhere for a topic without one.
    `columns`: (date, url, topics) for every published column in the language."""
    articles = re.findall(r'<article class="lead">.*?</article>|<li>.*?</li>', html[html.index("<main>"):], re.S)
    got = {i: re.search(r'<h[23]>.*?<a href="([^"]+)"', a, re.S)[1] for a in articles for i in re.findall(r'<span class="ta" id="([^"]+)"', a)}
    expected = {}
    for _, url, topics in sorted(columns):
        expected.update({IDS[lang][t]: url for t in topics})
    require(got == expected, f"built {name}: topic links land at {got}, expected {expected}")


def lead_of(html):
    """The lead article of an articles page or an archive, and the rows after it (the archive's first row repeats the lead)."""
    lead, _, rest = html[html.index('<article class="lead">'):].partition("</article>")
    return lead, re.sub(r'<li class="now.*?</li>', "", rest, flags=re.S)


def by_date(columns, links):
    """The URLs of the Swedish articles page, newest first. On the same day a column goes before a link."""
    return [url for *_, url in sorted([*((day[:10], 1, day, url) for day, url in columns),
                                       *((day, 0, day, url) for day, url, _ in links)], reverse=True)]


def external_links(src, out, links):
    """The links to Substack: their place by date on the two Swedish pages, clearly marked, and no trace anywhere else."""
    texts = {doc.stem: doc.read_text(encoding="utf-8") for doc in (src / "_beyond").glob("*.md")}
    fronts = {stem: text.split("---\n", 2)[1] for stem, text in texts.items()}
    swedish = sorted((re.search(r"^date: '?([\d-]{10}[ \d:]*)", f, re.M)[1], f"/beyond/{stem}/") for stem, f in fronts.items()
                     if "kind: sunday-column" in f and not re.search(r"^(lang: en|published: false)", f, re.M))
    order, column = by_date(swedish, links), swedish[-1][1]
    built = {p.relative_to(out).as_posix(): p.read_text(encoding="utf-8") for p in out.rglob("*") if p.suffix in (".html", ".xml")}
    home, articles = HOME["sv"], ARTICLES["sv"]
    lead = editorial(built[home], "sv")[0]
    linked = order[0] != column
    got = re.findall(r'<h3><a href="([^"]+)"', lead)
    require(got == ([order[0], column] if linked else [column]), f"built {home}: the articles are {got}")
    require(("Senaste krönikan" in lead, "Tidigare krönika" in lead, "Senaste artikeln" in lead) == (not linked, linked, linked),
            f"built {home}: the newest article or the column has the wrong label")
    first, rest = lead_of(built[articles])
    got = [re.search(r'<h2><a href="([^"]+)"', first)[1], *re.findall(r'<h3>(?:<span class="ta"[^>]*></span>)*<a href="([^"]+)"', rest)]
    require(got == order, f"built {articles}: expected {order}, got {got}")
    for _, url, title in links:
        rows = [row for row in re.findall(r"<li>.*?</li>", rest, re.S) if f'href="{url}"' in row]
        surfaces = [lead, first] if url == order[0] else rows
        require(surfaces and all(title in unescape(s) for s in surfaces), f"built {articles}: {url} lacks its title")
        if url == order[0]:
            require(not rows and all(f'<a href="{url}">Läs artikeln på Substack →</a>' in s for s in surfaces), f"built {url}: the link does not say Substack, or is listed again")
        else:
            require(len(rows) == 1 and "Substack · " in rows[0], f"built {articles}: {url} is not listed once as a Substack article")
        cited = any(url in text for text in texts.values())  # a letter may link to the article in its own text
        for name, text in built.items():
            allowed = name == articles or (name == home and url == order[0]) or (cited and name.startswith("beyond/"))
            require(allowed or url not in text, f"built {name}: shows the external article {url}")
            require(url.rsplit("/", 1)[1] not in name, f"built {name}: a page of our own for {url}")


def frame_of(html):
    """The shared head links, the header and the footer, without what each page sets for itself."""
    head = re.findall(r'<link (?:rel="(?:preconnect|icon|apple-touch-icon)"[^>]*|href="https://fonts[^>]*|rel="stylesheet" href="/assets/site.css")>', html)
    headers, footers = re.findall(r'<header class="top w.*?</header>', html, re.S), re.findall(r"<footer.*?</footer>\s*<script[^>]*>", html, re.S)
    if len(headers) != 1 or len(footers) != 1 or len(re.findall(r"<body>\s*<header|<footer", html)) != 2:
        return head, f"{len(headers)} headers", f"{len(footers)} footers"
    header = re.sub(r' aria-current="\w+"| bar(?=")', "", headers[0])
    header = re.sub(r'href="(?:/|/sv/)#', 'href="#', header)
    header = re.sub(r'href="[^"]*"(?= hreflang)', 'href=""', header)
    return head, header, re.sub(r'href="[^"]*"(?= hreflang="\w+" lang)', 'href=""', footers[0])


jekyll = os.environ.get("JEKYLL")
if jekyll:
    with tempfile.TemporaryDirectory() as tmp:
        src, out = Path(tmp) / "src", Path(tmp) / "out"
        shutil.copytree(ROOT, src, ignore=shutil.ignore_patterns(".git", ".github", "vendor", ".team", ".claude", "docs", "_site"))
        for lang in HOME:
            for kind in ("column", "letter"):
                for state, day in (("new", newest + timedelta(days=7)), ("draft", newest + timedelta(days=8))):
                    name = f"fixture-{state}-{kind}-{lang}"
                    (src / "_beyond" / f"{name}.md").write_text(
                        f'---\ntitle: "{name} \\"quoted\\" & more{" #900" if kind == "letter" else ""}"\nlead: "Lead {name}"\ndate: {day}\nyear: {day.isocalendar()[0]}\nweek: {day.isocalendar()[1]}\n'
                        f"lang: {lang}\ntopics: [{'ai, governance' if kind == 'column' else 'commercial'}]\n"
                        + ("kind: sunday-column\nimage: /assets/beyond/nr2/sv/beyond-02-omslag.png\n" if kind == "column" else "")
                        + ("published: false\n" if state == "draft" else "") + "---\nText.\n", encoding="utf-8")
        build(jekyll, src, out)
        built = {p.relative_to(out).as_posix(): p.read_text(encoding="utf-8")
                 for p in out.rglob("*") if p.suffix in (".html", ".xml")}
        for name, text in built.items():
            require("fixture-draft" not in text and "fixture-draft" not in name, f"built {name}: shows an unpublished text")
        for lang, path in HOME.items():
            lead, letter = editorial(built[path], lang)
            require(f"/beyond/fixture-new-column-{lang}/" in lead, f"built {path}: the newest column is not the lead article")
            require("no-art" in lead and "lead-art" not in lead, f"built {path}: a column without illustration or motif shows its cover or an empty frame")
            require(f"/beyond/fixture-new-letter-{lang}/" in letter, f"built {path}: the newest letter is not in the letter surface")
            other = "en" if lang == "sv" else "sv"
            require(f"-{other}/" not in lead + letter, f"built {path}: a text in the other language")
            require(f"-letter-{lang}" not in lead and f"-column-{lang}" not in letter, f"built {path}: a text in the wrong part")
            for name, kind, wrong in ((ARCHIVE[lang], "letter", "column"), (ARTICLES[lang], "column", "letter")):
                first, rest = lead_of(built[name])
                url = f"/beyond/fixture-new-{kind}-{lang}/"
                require(url in first and url not in rest, f"built {name}: the newest {kind} does not lead, or is listed again")
                require(f"fixture-new-{wrong}" not in built[name] and f"-{other}/" not in built[name],
                        f"built {name}: a {wrong} or a text in the other language")
            landings(ARTICLES[lang], built[ARTICLES[lang]], lang, [
                *columns[lang], (str(newest + timedelta(days=7)), f"/beyond/fixture-new-column-{lang}/", ["ai", "governance"])])
            for name, text in ((path, letter), (ARCHIVE[lang], lead_of(built[ARCHIVE[lang]])[0])):
                require(" · #900 · " in text and "more</a>" in text, f"built {name}: the issue number is not split from the title")
            require("no-art" in built[ARTICLES[lang]] and 'class="side' not in built[ARTICLES[lang]],
                    f"built {ARTICLES[lang]}: a column without illustration or motif shows its cover or an empty field")
        require("fixture-new-column-sv" in built["beyond/feed.xml"], "built feed: the new Swedish column is missing")
        require("fixture-new-column-en" in built["sitemap.xml"], "built sitemap: the new column is missing")

        external_links(src, out, LINKS)  # a newer column leads, the links stay on the articles page

        # only drafts are newer, and there are links from the day of the latest Swedish column and the day before
        shutil.rmtree(out)
        for doc in (src / "_beyond").glob("fixture-new-*"):
            doc.unlink()
        latest = date.fromisoformat(max(columns["sv"])[0])
        older = [(str(latest - timedelta(days=n)), f"https://example.com/p/fixture-link-{n}", f'Fixture "quoted" \\ & link {n}') for n in (0, 1)]
        (src / EXTERNAL).write_text(external + "".join(
            f"- title: {json.dumps(title, ensure_ascii=False)}\n  url: {url}\n  date: '{day}'\n  lang: sv\n" for day, url, title in older), encoding="utf-8")
        build(jekyll, src, out)
        external_links(src, out, LINKS + older)
        for p in out.rglob("*"):
            require(p.suffix not in (".html", ".xml") or "fixture-draft" not in p.read_text(encoding="utf-8"),
                    f"built {p.relative_to(out)}: shows an unpublished text")
        (src / EXTERNAL).write_text(external, encoding="utf-8")

        # the real site, without fixtures
        shutil.rmtree(out)
        for doc in (src / "_beyond").glob("fixture-*"):
            doc.unlink()
        build(jekyll, src, out)
        external_links(src, out, LINKS)
        built = {p.relative_to(out).as_posix(): p.read_text(encoding="utf-8") for p in out.rglob("*.html")}
        pages = {name: Page(text) for name, text in built.items()}
        sitemap = (out / "sitemap.xml").read_text(encoding="utf-8")
        register = {lang: {"column": [], "letter": []} for lang in HOME}
        for doc in (src / "_beyond").glob("*.md"):
            front = doc.read_text(encoding="utf-8").split("---\n", 2)[1]
            if not re.search(r"^published: false", front, re.M):
                register["en" if re.search(r"^lang: en$", front, re.M) else "sv"][
                    "column" if "kind: sunday-column" in front else "letter"].append(
                    (re.search(r"^date: '?([\d-]{10}[ \d:]*)", front, re.M)[1], f"/beyond/{doc.stem}/"))
        for lang in HOME:
            for name, kind in ((ARCHIVE[lang], "letter"), (ARTICLES[lang], "column")):
                expected = [url for _, url in sorted(register[lang][kind], reverse=True)]
                if name == ARTICLES["sv"]:
                    expected = by_date(register[lang][kind], LINKS)
                first, rest = lead_of(built[name])
                got = [re.search(r'<h2><a href="([^"]+)"', first)[1], *re.findall(r'<h3>(?:<span class="ta"[^>]*></span>)*<a href="([^"]+)"', rest)]
                require(got == expected, f"built {name}: expected {expected}, got {got}")
                require(('class="old"' in built[name]) == (kind == "letter" or len(expected) > 1), f"built {name}: an empty list")
            landings(ARTICLES[lang], built[ARTICLES[lang]], lang, columns[lang])
            numbers = re.findall(r'<span class="n">(.*?)</span>', built[ARCHIVE[lang]])
            require(all(re.fullmatch(r"#\d+", n) for n in numbers), f"built {ARCHIVE[lang]}: a letter's title does not end with its number: {numbers}")
            page = pages[ARCHIVE[lang]]
            rows = [r for r in page.rows if r]
            require(len(rows) == len(register[lang]["letter"]), f"built {ARCHIVE[lang]}: a text without a topic")
            require(all(c == "now" or c[2:] in keys for r in rows for c in r), f"built {ARCHIVE[lang]}: unknown topic class in {rows}")
        for lang, path in HOME.items():
            menu = re.search(r"<nav\b.*?</nav>", built[path], re.S)[0]
            for name in (ARTICLES[lang], ARCHIVE[lang]):
                url = "/" + name.removesuffix("index.html")
                require(f'href="{url}"' in menu, f"built {path}: {url} is not in the menu")
        # one frame: every page has the home page's header, menu and footer, with its own section and language pair
        frame = {lang: frame_of(built[path]) for lang, path in HOME.items()}
        for name, text in built.items():
            if name == "prenumerera/index.html":  # a redirect to Substack, never shown as a page
                continue
            lang = re.search(r'<html lang="(\w+)"', text)[1]
            for part, got, expected in zip(("head", "header", "footer"), frame_of(text), frame[lang]):
                require(got == expected, f"built {name}: its {part} differs from {HOME[lang]}")
            header = re.search(r'<header class="top w.*?</header>', text, re.S)[0]
            require((name in HOME.values()) != ('class="top w bar"' in header), f"built {name}: the header lies wrong")
            stem = f"/{name.removesuffix('index.html')}"
            column = any(stem == url for _, url in register[lang]["column"])
            if name in HOME.values() or name == "404.html":
                expected = []
            elif name in (ARTICLES[lang], ARCHIVE[lang]):
                expected = [(stem, "page")]
            else:
                expected = [("/" + (ARTICLES if column else ARCHIVE)[lang].removesuffix("index.html"), "true")]
            current = re.findall(r'href="([^"]+)" aria-current="(\w+)"', re.search(r"<nav\b.*?</nav>", header, re.S)[0])
            require(current == expected, f"built {name}: the menu marks {current}, expected {expected}")
            switch = dict(re.findall(r'<a href="([^"]+)" hreflang="(\w+)"', header.partition('"lang-switch"')[2]))
            switch = {code: url for url, code in switch.items()}
            other = "en" if lang == "sv" else "sv"
            if name != "404.html":
                require(switch[lang] == stem, f"built {name}: the language switch does not name the page itself")
            if pages[name].alternates:
                require(SITE + switch[other] == pages[name].alternates[other], f"built {name}: the language switch and hreflang differ")
        for name, page in pages.items():
            require(len(page.ids) == len(set(page.ids)), f"built {name}: duplicate id")
            for href in page.links:
                target, _, anchor = href.partition("#")
                if re.match(r"[a-z]+:", href) or target.startswith("//"):
                    continue
                file = name if not target else target.lstrip("/") + ("index.html" if target.endswith("/") else "")
                require((out / file).is_file(), f"built {name}: broken link {href!r}")
                require(not anchor or file not in pages or anchor in pages[file].ids, f"built {name}: dead anchor {href!r}")
            if page.alternates:
                require(page.canonical in page.alternates.values(), f"built {name}: hreflang does not name the page itself")
                for url in page.alternates.values():
                    other = pages.get(url.removeprefix(SITE + "/") + "index.html")
                    require(other and page.canonical in other.alternates.values(), f"built {name}: {url} does not link back")
            if re.match(r"beyond/(?!en/)[^/]+/", name) and "integritet" not in name:
                data = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', built[name], re.S)[1])
                require(data["@type"] == "Article" and data["headline"] and data["author"]["name"] == "Conny Wadbro"
                        and data["datePublished"] and data["mainEntityOfPage"] == page.canonical,
                        f"built {name}: incomplete Article data")
                require((out / data["image"].removeprefix(SITE + "/")).is_file(), f"built {name}: Article image is missing")
                require(f"<loc>{page.canonical}</loc>" in sitemap, f"built {name}: not in the sitemap")

if failures:
    print(*failures, sep="\n")
    raise SystemExit(1)
print("ok" if jekyll else "ok (sources only; set JEKYLL to test the build)")
