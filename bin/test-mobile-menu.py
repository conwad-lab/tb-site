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


path = "_includes/site-header.html"
header = read(path)
button = ('<button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-menu" hidden>'
          '<span class="menu-ico" aria-hidden="true"></span><span class="vh">'
          '{% if include.lang == "en" %}Menu{% else %}Meny{% endif %}</span></button>')
opening = '<div class="menu" id="site-menu">'
require(header.count(button) == 1, path, "expected one menu button")
require(header.count(opening) == 1, path, "expected one site-menu wrapper")
menu = header.partition(opening)[2].partition("</div>")[0]
require(menu.count("</nav>") == 2 and '<p class="lang-switch">' in menu, path,
        "expected both navigations and the language switch inside the menu")
require(read("_includes/site-footer.html").count('<script src="/assets/menu.js" defer></script>') == 1,
        "_includes/site-footer.html", "expected the deferred menu script")
for path in ("index.html", "sv/index.html", "404.html", "_layouts/beyond-base.html"):
    source = read(path)
    require(source.count("{% include site-header.html ") == 1 and source.count("{% include site-footer.html ") == 1
            and "menu.js" not in source and "menu-btn" not in source, path, "expected the shared header and footer")
english = read("index.html")
for value in ("contact@transformationbeyond.se",
              "https://cal.com/conny-wadbro-impk9g/architecture-review"):
    require(value in english, "index.html", f"missing {value!r}")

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

# one boundary for the menu button and the space the hero leaves for it
require("@media(max-width:900px){.js-menu .top{" in css and "@media(max-width:900px){.hero{" in css
        and "@media(min-width:901px) and (max-width:960px){.top nav{" in css, path, "expected the menu boundary at 900px")

if failures:
    print(*failures, sep="\n")
    raise SystemExit(1)
print("ok")
