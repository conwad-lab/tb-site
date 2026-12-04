#!/usr/bin/env python3
"""Check the language switches and their neighboring links in the site sources."""

from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]
failures = []


def read(path):
    try:
        return (ROOT / path).read_text(encoding="utf-8")
    except (OSError, UnicodeError) as error:
        failures.append(f"{path}: {error}")
        return ""


def require(condition, path, message):
    if not condition:
        failures.append(f"{path}: {message}")


def check_home(path, language, footer_link):
    source = read(path)
    current = ' aria-current="page"'
    switch = (
        '  <p class="lang-switch"><a href="/sv/" hreflang="sv" lang="sv" aria-label="Svenska"'
        + (current if language == "sv" else "") + '>SV</a><span aria-hidden="true">|</span>'
        + '<a href="/" hreflang="en" lang="en" aria-label="English"'
        + (current if language == "en" else "") + '>EN</a></p>'
    )
    header = source.partition('<header class="top w">')[2].partition("</header>")
    after_nav = header[0].partition("</nav>")[2]
    require(header[1] and after_nav.startswith("\n" + switch + "\n"), path,
            "expected the language switch directly after the header navigation")
    footer = re.search(r"<footer\b[^>]*>(.*?)</footer>", source, re.S)
    require(footer and footer_link in footer[1], path, "missing footer language link")
    return source


english = check_home("index.html", "en", '<a href="/sv/" hreflang="sv" lang="sv">På svenska</a>')
check_home("sv/index.html", "sv", '<a href="/" hreflang="en" lang="en">In English</a>')
for value in ("75 000 SEK ex VAT", "contact@transformationbeyond.se",
              "https://cal.com/conny-wadbro-impk9g/architecture-review"):
    require(value in english, "index.html", f"missing {value!r}")

path = "_layouts/beyond-base.html"
layout = read(path)
for token in ("capture lang_switch", "default: '/beyond/'", "default: '/beyond/en/'"):
    require(token in layout, path, f"missing {token!r}")
headers = re.findall(r"<header\b[^>]*>(.*?)</header>", layout, re.S)
switch = "{{ lang_switch }}"
require(layout.count(switch) == 3 and [h.count(switch) for h in headers] == [1, 1, 1],
        path, "expected one switch in each of the three headers")
for header in headers:
    require("In English" not in header and "På svenska" not in header, path,
            "old language link still in header")
footers = re.findall(r"<footer\b[^>]*>(.*?)</footer>", layout, re.S)
for link in ('hreflang="sv" lang="sv">På svenska</a>', 'hreflang="en" lang="en">In English</a>'):
    require(any(link in footer for footer in footers), path, f"missing footer link {link!r}")
feed = '<link rel="alternate" type="application/atom+xml"'
require(layout.count(feed) == 1 and re.search(
    r"^\{%- unless en %\}\n" + re.escape(feed) + r"[^\n]*\n\{%- endunless %\}$", layout, re.M
), path, "expected the Swedish-only guard around the Atom alternate")
require("{% if en %}" not in layout.splitlines(), path, "untrimmed language conditional")

for path, selectors in (("assets/site.css", (".lang-switch{", 'a[aria-current="page"]')),
                        ("assets/beyond.css", (".nav-r .lang-switch{",))):
    css = read(path)
    for selector in selectors:
        require(selector in css, path, f"missing {selector!r}")

if failures:
    print(*failures, sep="\n")
    raise SystemExit(1)
print("ok")
