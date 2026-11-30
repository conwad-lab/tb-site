#!/usr/bin/env python3
"""Check the mobile menu markup, behavior hooks and protected home-page values."""

import re
from pathlib import Path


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


def check_home(path, label):
    source = read(path)
    header = re.search(r'<header class="top w">(.*?)</header>', source, re.S)
    button = (
        '<button class="menu-btn" type="button" aria-expanded="false" '
        f'aria-controls="site-menu" hidden><span class="menu-ico" aria-hidden="true"></span><span class="vh">{label}</span></button>'
    )
    opening = '<div class="menu" id="site-menu">'
    if header:
        content = header[1]
        require(content.count(button) == 1, path, f"expected one {label} button in the header")
        require(content.count(opening) == 1, path, "expected one site-menu wrapper in the header")
        menu = content.partition(opening)[2].partition("</div>")
        require(menu[1] and "</nav>" in menu[0] and '<p class="lang-switch">' in menu[0],
                path, "expected navigation and language switch inside the menu")
    else:
        failures.append(f"{path}: missing top header")
    body, closing, _ = source.partition("</body>")
    require(closing and '<script src="/assets/menu.js" defer></script>' in body,
            path, "expected deferred menu script before </body>")
    return source


english = check_home("index.html", "Menu")
check_home("sv/index.html", "Meny")
for value in ("75 000 SEK ex VAT", "contact@transformationbeyond.se",
              "https://cal.com/conny-wadbro-impk9g/architecture-review"):
    require(value in english, "index.html", f"missing {value!r}")

path = "_layouts/beyond-base.html"
layout = read(path)
for token, count in (('class="menu-btn"', 2), ('id="site-menu"', 2),
                     ('<span class="vh">Menu</span></button>', 1), ('<span class="vh">Meny</span></button>', 1)):
    require(layout.count(token) == count, path, f"expected {count} occurrence(s) of {token!r}")
require("'/assets/menu.js' | relative_url" in layout, path, "missing relative menu script URL")
issue_nav = re.search(r'<nav class="nav-r"[^>]*>(.*?)</nav>', layout, re.S)
require(issue_nav and "'/beyond/en/' | relative_url" in issue_nav[1],
        path, "missing English archive link in issue navigation")

path = "assets/menu.js"
script = read(path)
for token in ("aria-expanded", "Escape", "btn.focus()", "classList.add('js-menu')",
              "!menu.contains(e.target)", "!btn.contains(e.target)"):
    require(token in script, path, f"missing {token!r}")
require("http" not in script, path, "unexpected http reference")

path = "assets/site.css"
css = read(path)
for token in (".menu{display:contents}", ".menu-btn{display:none}",
              ".js-menu .menu.open{display:flex}", "min-height:44px"):
    require(token in css, path, f"missing {token!r}")

if failures:
    print(*failures, sep="\n")
    raise SystemExit(1)
print("ok")
