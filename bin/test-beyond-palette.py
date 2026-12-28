#!/usr/bin/env python3
"""Guard the colours and fonts: defined once, in assets/site.css, and used by every page."""

from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parent.parent
failures = []


def fail(message):
    failures.append(message)


checked_files = (
    "assets/archive.css",
    "_includes/site-head.html",
    "_includes/site-header.html",
    "_includes/site-footer.html",
    "assets/beyond.css",
    "_layouts/beyond-base.html",
    "_layouts/beyond-letter.html",
    "beyond/index.html",
    "404.html",
    "assets/favicon.svg",
)
forbidden = (
    "#7A5729", "#5C421E", "#8A6430", "#E8D9BE", "#F7F5F0",
    "#1C2022", "#E3DFD5", "#3B3E42", "#5B5E62", "Hanken",
    "JetBrains", "--mono", "--bronze",
)
for filename in checked_files:
    text = (ROOT / filename).read_text(encoding="utf-8")
    for value in forbidden:
        if value.casefold() in text.casefold():
            fail(f"{filename}: forbidden value {value}")

site_css = (ROOT / "assets/site.css").read_text(encoding="utf-8")
if len(re.findall(r":root\s*\{", site_css)) != 1:
    fail("assets/site.css: expected one :root block")
root, _, rules = site_css.partition("}")
for value in ("#0C2233", "#CF2318", "#F6E6DA", "#F8F6F1", '"Familjen Grotesk"', '"Newsreader"'):
    if value not in root or value in rules:
        fail(f"assets/site.css: expected {value} in :root and only there")
# the page stylesheets take every colour and font from site.css, and leave the frame to it
for filename in ("assets/beyond.css", "assets/archive.css"):
    css = re.sub(r"/\*.*?\*/", "", (ROOT / filename).read_text(encoding="utf-8"), flags=re.DOTALL)
    for found in re.findall(r"#[0-9a-fA-F]{3,8}\b|rgba?\(|:root|Familjen|Newsreader|--(?:f|hf|blue|red|fog|em|black|white|grey)\s*:", css):
        fail(f"{filename}: {found} belongs in assets/site.css")
    for name in re.findall(r"var\((--[\w-]+)", css):
        if f"{name}:" not in site_css and f"{name}:" not in css:
            fail(f"{filename}: {name} is not defined")
    for selector in re.findall(r"([^{}]+)\{", css):
        if re.search(r"\.(?:top|menu|menu-btn|lang-switch|name|mark|nav-r|foot)\b|(?:^|[\s,>])(?:footer|nav|body|html)\b", selector):
            fail(f"{filename}: {selector.strip()} styles the shared frame")

font_pattern = re.compile(r'<link\s+href="([^"]*fonts\.googleapis\.com/css2\?[^"]+)"')
if len(font_pattern.findall((ROOT / "_includes/site-head.html").read_text(encoding="utf-8"))) != 1:
    fail("_includes/site-head.html: expected exactly one Google Fonts stylesheet link")
for filename in ("index.html", "sv/index.html", "_layouts/beyond-base.html", "404.html"):
    text = (ROOT / filename).read_text(encoding="utf-8")
    if "fonts.googleapis.com" in text or text.count("{% include site-head.html %}") != 1:
        fail(f"{filename}: expected fonts from _includes/site-head.html only")

allowed_fills = {"#F8F6F1", "#0C2233", "#CF2318"}
for fill in re.findall(r'fill="(#[0-9a-fA-F]+)"', (ROOT / "assets/favicon.svg").read_text(encoding="utf-8")):
    if fill.upper() not in allowed_fills:
        fail(f"assets/favicon.svg: fill {fill} is not allowed")

if failures:
    print(*failures, sep="\n")
    sys.exit(1)
print("ok")
