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


path = "_includes/site-header.html"
header = read(path)
switch = ('<p class="lang-switch"><a href="{{ include.sv_url }}" hreflang="sv" lang="sv" aria-label="Svenska"'
          '{% unless include.lang == "en" %} aria-current="{{ self }}"{% endunless %}>SV</a><span aria-hidden="true">|</span>'
          '<a href="{{ include.en_url }}" hreflang="en" lang="en" aria-label="English"'
          '{% if include.lang == "en" %} aria-current="{{ self }}"{% endif %}>EN</a></p>')
require(header.count(switch) == 1 and header.count("lang-switch") == 1, path, "expected one language switch")
require("In English" not in header and "På svenska" not in header, path, "old language link still in header")
path = "_includes/site-footer.html"
footer = read(path)
for link in ('<a href="{{ include.other_url }}" hreflang="sv" lang="sv">På svenska</a>',
             '<a href="{{ include.other_url }}" hreflang="en" lang="en">In English</a>'):
    require(footer.count(link) == 1, path, f"missing footer link {link!r}")
for path, lang, other in (("index.html", "en", "/sv/"), ("sv/index.html", "sv", "/")):
    source = read(path)
    require(f'{{% include site-header.html lang="{lang}" section="home" sv_url="/sv/" en_url="/" %}}' in source,
            path, "expected the shared header with the page's language pair")
    require(f'{{% include site-footer.html lang="{lang}" other_url="{other}" %}}' in source, path, "expected the shared footer")
english = read("index.html")
for value in ("contact@transformationbeyond.se",
              "https://cal.com/conny-wadbro-impk9g/architecture-review"):
    require(value in english, "index.html", f"missing {value!r}")

path = "_layouts/beyond-base.html"
layout = read(path)
for token in ('assign sv_url = "/beyond/"', 'assign en_url = "/beyond/en/"', "page.alt_url | default: sv_url", "page.alt_url | default: en_url",
              "{% include site-header.html lang=lang section=section overview=page.archive_home sv_url=sv_url en_url=en_url %}",
              "{% include site-footer.html lang=lang other_url=other_url %}"):
    require(layout.count(token) == 1, path, f"missing {token!r}")
require("<header" not in layout and "<footer" not in layout, path, "a header or footer of its own")
feed = '<link rel="alternate" type="application/atom+xml"'
require(layout.count(feed) == 1 and re.search(
    r"^\{%- unless en %\}\n" + re.escape(feed) + r"[^\n]*\n\{%- endunless %\}$", layout, re.M
), path, "expected the Swedish-only guard around the Atom alternate")
require("{% if en %}" not in layout.splitlines(), path, "untrimmed language conditional")

css = read("assets/site.css")
for selector in (".lang-switch{", ".lang-switch a[aria-current]{"):
    require(selector in css, "assets/site.css", f"missing {selector!r}")

if failures:
    print(*failures, sep="\n")
    raise SystemExit(1)
print("ok")
