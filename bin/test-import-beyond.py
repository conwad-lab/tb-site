#!/usr/bin/env python3
"""Check bin/import-beyond.py: topics, languages and drafts, through a real import (story 052).

Usage:
  python3 bin/test-import-beyond.py                                 # import into a copy of the site
  JEKYLL="bundle exec jekyll" python3 bin/test-import-beyond.py     # also builds the copy and reads the pages

JEKYLL_DIR: the directory to run the JEKYLL command in (where the Gemfile is), never the repo root:
Jekyll would take _layouts from there. Not needed when BUNDLE_GEMFILE is set.
"""
from pathlib import Path
import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
WEEK = "2099-v02"
HOME = {"sv": "sv/index.html", "en": "index.html"}
ARCHIVE = {"sv": "beyond/index.html", "en": "beyond/en/index.html"}
ARTICLES = {"sv": "sv/artiklar/index.html", "en": "insights/index.html"}
SOURCES = {"sv": "### Källor", "en": "### Sources"}
failures = []


def require(ok, message):
    if not ok:
        failures.append(message)


def source(title, written_in="sv", heading=None, **fields):
    """A source file as in ai-insikter/veckor/. A field set to None is left out."""
    front = {"vecka": "2099-V01", "status": "publicerad", "publiceras": "2099-01-05", **fields}
    return ("---\n" + "".join(f"{k}: {v}\n" for k, v in front.items() if v is not None) + "---\n"
            f"# Substack / LinkedIn-artikel\n\n## {title}\n\n*Ingress {title}*\n\nBrödtext {title}.\n\n"
            f"![Omslag](grafik/omslag.png)\n\n{heading or SOURCES[written_in]}\n\n- https://example.com/{title}\n\n"
            "# LinkedIn-inlägg\n\nInte med på sajten.\n")


with tempfile.TemporaryDirectory() as tmp:
    site, letters = Path(tmp) / "site", Path(tmp) / "veckor"
    shutil.copytree(ROOT, site, ignore=shutil.ignore_patterns(".git", ".github", "vendor", ".team", ".claude", "docs", "_site"))
    (letters / "grafik").mkdir(parents=True)
    shutil.copyfile(ROOT / "assets/favicon-32.png", letters / "grafik/omslag.png")

    def run(text, *args):
        (letters / "brev.md").write_text(text, encoding="utf-8")
        return subprocess.run([sys.executable, str(site / "bin/import-beyond.py"), str(letters / "brev.md"), *args],
                              capture_output=True, text=True, encoding="utf-8")

    def tree():
        return {p: p.read_bytes() for folder in ("_beyond", "assets/beyond") for p in (site / folder).rglob("*") if p.is_file()}

    def refused(name, text, *expected):
        before = tree()
        result = run(text)
        require(result.returncode == 1, f"{name}: expected a refusal, got exit {result.returncode}")
        for words in expected:
            require(words in result.stderr, f"{name}: expected {words!r} in the message, got {result.stderr!r}")
        require(tree() == before, f"{name}: a refused text changed the site")

    def imported(name, slug, text, topics):
        result = run(text)
        require(result.returncode == 0, f"{name}: {result.stderr}")
        doc = site / "_beyond" / f"{slug}.md"
        written = doc.read_text(encoding="utf-8") if doc.is_file() else ""
        require(f"\ntopics: [{topics}]\n" in written, f"{name}: expected topics [{topics}] in {doc.name}")

    # no topic, or one the site does not know: said clearly, nothing written
    refused("missing topics", source("a"), "topics: saknas", "commercial, ai, governance")
    refused("empty topics", source("a", topics="[]"), "minst ett ämne")
    refused("blank topics", source("a", topics=""), "minst ett ämne")
    refused("topics as text", source("a", topics="ai"), "ska vara en lista")
    refused("unknown topic", source("a", topics="[ai, strategi]"), "okänt ämne", "'strategi'")
    refused("topic by its label", source("a", topics="[AI i praktiken]"), "okänt ämne")
    refused("nested topic", source("a", topics="[[ai]]"), "okänt ämne")
    refused("repeated topic", source("a", topics="[ai, ai]"), "två gånger")

    # drafts stay out whatever topics they have
    for status in ("utkast", "godkänd", None):
        refused(f"status {status}", source("a", topics="[ai]", status=status), "inte 'publicerad'")
    refused("published: false", source("a", topics="[ai]", published="false"), "published: false")
    before = tree()
    require(run(source("a", topics="[ai]", status="utkast"), "--allow-draft").returncode != 0 and tree() == before,
            "--allow-draft without --out: expected a refusal")
    draft = source("a", topics="[ai]", status="utkast")
    for inside in (site, site / "_beyond"):
        require(run(draft, "--allow-draft", "--out", str(inside)).returncode != 0 and tree() == before,
                f"--allow-draft --out {inside.name}: expected a refusal inside the site")
    clone = Path(tmp) / "clone"
    (clone / ".git").mkdir(parents=True)
    require(run(draft, "--allow-draft", "--out", str(clone)).returncode != 0, "--allow-draft into another clone: expected a refusal")
    require(run(draft, "--allow-draft", "--out", str(Path(tmp) / "scratch")).returncode == 0, "--allow-draft into a scratch folder: expected exit 0")

    # language and kind decide where a text is listed, so a wrong value stops too
    refused("unknown language", source("a", topics="[ai]", lang="de"), "lang:")
    refused("unknown kind", source("a", topics="[ai]", kind="column"), "kind:")
    refused("English text without lang", source("a", topics="[ai]", heading="### Sources"), "'### Källor'")
    refused("bad alt_url", source("a", topics="[ai]", alt_url="https://example.com/"), "alt_url:")

    refused("alt_url to a text in the same language",
            source("a", "en", lang="en", alt_url="/beyond/2026-48-anthropic-interviewed-58-companies/"), "samma språk")

    # a letter and a column in both languages
    imported("Swedish letter", WEEK, source("brev-sv", topics="[ai, governance]", alt_url=f"/beyond/{WEEK}-en/"), "ai, governance")
    refused("other topics than the Swedish letter",
            source("brev-en", "en", språk="en", topics="[commercial]", alt_url=f"/beyond/{WEEK}/"), "olika ämnen")
    imported("English letter, topics from the Swedish one", f"{WEEK}-en",
             source("brev-en", "en", språk="en", alt_url=f"/beyond/{WEEK}/"), "ai, governance")
    imported("Swedish column", f"{WEEK}-kronika",
             source("kronika-sv", kind="sunday-column", topics="[commercial]", alt_url=f"/beyond/{WEEK}-column/"), "commercial")
    imported("English column", f"{WEEK}-column",
             source("kronika-en", "en", lang="en", kind="sunday-column", topics="[commercial]", alt_url=f"/beyond/{WEEK}-kronika/"), "commercial")
    imported("second import keeps the topics", WEEK, source("brev-sv", alt_url=f"/beyond/{WEEK}-en/"), "ai, governance")

    # what the importer writes passes the site's own check
    check = subprocess.run([sys.executable, str(site / "bin/test-home-editorial.py")], capture_output=True, text=True,
                           env={k: v for k, v in os.environ.items() if k != "JEKYLL"})
    require(check.returncode == 0, f"test-home-editorial.py on the imported texts: {check.stdout}{check.stderr}")

    jekyll = os.environ.get("JEKYLL")
    if jekyll and not failures:
        out = Path(tmp) / "out"
        build = subprocess.run([*shlex.split(jekyll), "build", "-s", str(site), "-d", str(out)],
                               cwd=os.environ.get("JEKYLL_DIR") or tmp, capture_output=True, text=True)
        if build.returncode:
            raise SystemExit(build.stdout + build.stderr)
        read = lambda name: (out / name).read_text(encoding="utf-8")
        for lang, letter, column in (("sv", WEEK, f"{WEEK}-kronika"), ("en", f"{WEEK}-en", f"{WEEK}-column")):
            home = read(HOME[lang])
            lead, _, small = home[home.index('class="articles w"'):].partition('id="beyond"')
            require(f"/beyond/{column}/" in lead, f"built {HOME[lang]}: the imported column is not the lead article")
            require(f"/beyond/{letter}/" in small, f"built {HOME[lang]}: the imported letter is not in the letter surface")
            rows = re.findall(r'<li class="([^"]*)">(.*?)</li>', read(ARCHIVE[lang]), re.S)
            found = [classes.split() for classes, row in rows if f'href="/beyond/{letter}/"' in row]
            require(found == [["now", "t-ai", "t-governance"]], f"built {ARCHIVE[lang]}: expected {letter} once under its topics, got {found}")
            articles = read(ARTICLES[lang])
            require(f"/beyond/{column}/" in articles and f"/beyond/{letter}/" not in articles and f"/beyond/{column}/" not in read(ARCHIVE[lang]),
                    f"built {ARTICLES[lang]}: the imported column belongs here and not in the archive, the letter the other way round")
            for slug in (letter, column):
                page = read(f"beyond/{slug}/index.html")
                require(page.count('class="letter-topics"') == 1 and "Inte med på sajten" not in page,
                        f"built {slug}: topic links missing or text outside the article shown")
                require(f"<loc>https://transformationbeyond.se/beyond/{slug}/</loc>" in read("sitemap.xml"), f"built sitemap: {slug} missing")
        feed = read("beyond/feed.xml")
        require(all(f"/beyond/{s}/" in feed for s in (WEEK, f"{WEEK}-kronika")), "built feed: an imported Swedish text is missing")

if failures:
    print(*failures, sep="\n")
    raise SystemExit(1)
print("ok" if jekyll else "ok (import only; set JEKYLL to test the build)")
