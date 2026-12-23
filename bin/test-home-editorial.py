#!/usr/bin/env python3
"""Check the column, letter and topic entries on the home pages and in the archives (story 052).

Usage:
  python3 bin/test-home-editorial.py                                    # sources only
  JEKYLL="bundle exec jekyll" python3 bin/test-home-editorial.py        # also builds a copy with fixtures

The build adds, per language, a newer published column and letter and a still newer
`published: false` column and letter, dated after the newest real text, then checks what each page and the feed show.
JEKYLL_DIR: the directory to run the JEKYLL command in (where the Gemfile is), never the repo root:
Jekyll would take _layouts from there. Not needed when BUNDLE_GEMFILE is set.
"""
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
newest = date.min
for doc in sorted((ROOT / "_beyond").glob("*.md")):
    front = doc.read_text(encoding="utf-8").split("---\n", 2)[1]
    found = re.search(r"^topics: \[(.*)\]$", front, re.M)
    topics = [t.strip() for t in found[1].split(",")] if found else []
    require(topics and set(topics) <= set(keys), f"{doc.name}: expected topics from {keys}, got {topics}")
    newest = max(newest, date.fromisoformat(re.search(r"^date: '?(\d{4}-\d\d-\d\d)", front, re.M)[1]))


def build(jekyll, source, out):
    run = subprocess.run([*shlex.split(jekyll), "build", "-s", str(source), "-d", str(out)],
                         cwd=os.environ.get("JEKYLL_DIR") or source.parent, capture_output=True, text=True)
    if run.returncode:
        raise SystemExit(run.stdout + run.stderr)


def editorial(html):
    start = html.index('id="beyond"')
    return html[start:html.index('id="kontakt"', start)]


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
                        f'---\ntitle: "{name} \\"quoted\\" & more"\nlead: "Lead {name}"\ndate: {day}\nyear: {day.isocalendar()[0]}\nweek: {day.isocalendar()[1]}\n'
                        f"lang: {lang}\ntopics: [commercial]\n"
                        + ("kind: sunday-column\n" if kind == "column" else "")
                        + ("published: false\n" if state == "draft" else "") + "---\nText.\n", encoding="utf-8")
        build(jekyll, src, out)
        built = {p.relative_to(out).as_posix(): p.read_text(encoding="utf-8")
                 for p in out.rglob("*") if p.suffix in (".html", ".xml")}
        for name, text in built.items():
            require("fixture-draft" not in text and "fixture-draft" not in name, f"built {name}: shows an unpublished text")
        for lang, path in HOME.items():
            part = editorial(built[path])
            lead, _, letter = part.partition('class="brev w"')
            require(f"/beyond/fixture-new-column-{lang}/" in lead, f"built {path}: the newest column is not the lead article")
            require("no-art" in lead and "lead-art" not in lead, f"built {path}: a column without a picture leaves an empty frame")
            require(f"/beyond/fixture-new-letter-{lang}/" in letter, f"built {path}: the newest letter is not in the letter surface")
            other = "en" if lang == "sv" else "sv"
            require(f"-{other}/" not in part, f"built {path}: a text in the other language")
            archive = Page(built[ARCHIVE[lang]])
            for kind in ("column", "letter"):
                require(archive.links.count(f"/beyond/fixture-new-{kind}-{lang}/") == 1,
                        f"built {ARCHIVE[lang]}: expected the new {kind} exactly once")
        require("fixture-new-column-sv" in built["beyond/feed.xml"], "built feed: the new Swedish column is missing")
        require("fixture-new-column-en" in built["sitemap.xml"], "built sitemap: the new column is missing")

        # the real site, without fixtures
        shutil.rmtree(out)
        for doc in (src / "_beyond").glob("fixture-*"):
            doc.unlink()
        build(jekyll, src, out)
        built = {p.relative_to(out).as_posix(): p.read_text(encoding="utf-8") for p in out.rglob("*.html")}
        pages = {name: Page(text) for name, text in built.items()}
        sitemap = (out / "sitemap.xml").read_text(encoding="utf-8")
        for lang, path in ARCHIVE.items():
            page = pages[path]
            rows = [r for r in page.rows if r]
            require(len(rows) == len(set(l for l in page.links if re.match(r"/beyond/(?!en/|feed)[^#]+", l))),
                    f"built {path}: a text is listed more than once or has no topic")
            require(all(c[2:] in keys for r in rows for c in r), f"built {path}: unknown topic class in {rows}")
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
