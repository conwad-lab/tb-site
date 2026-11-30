#!/usr/bin/env python3
"""Check the CSS menu icon, its localized labels and protected home-page values."""

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
failures = []


def read(path):
    try:
        return (ROOT / path).read_text(encoding="utf-8")
    except (OSError, UnicodeError) as error:
        failures.append(f"{path}: {error}")
        return ""


def check_count(path, source, token, expected):
    actual = source.count(token)
    if actual != expected:
        failures.append(f"{path}: expected {expected} occurrence(s) of {token!r}, found {actual}")


def check_contains(path, source, tokens):
    for token in tokens:
        if token not in source:
            failures.append(f"{path}: missing {token!r}")


icon = '<span class="menu-ico" aria-hidden="true"></span>'
layout_path = "_layouts/beyond-base.html"
layout = read(layout_path)
check_count(layout_path, layout, icon, 2)

english = read("index.html")
for path, source, label in (("index.html", english, "Menu"),
                            ("sv/index.html", read("sv/index.html"), "Meny")):
    hidden_label = f'<span class="vh">{label}</span></button>'
    check_count(path, source, icon + hidden_label, 1)
    check_count(path, source, f" hidden>{label}</button>", 0)
    check_count(layout_path, layout, hidden_label, 1)

css_path = "assets/site.css"
css = read(css_path)
check_contains(css_path, css, (
    ".vh{position:absolute;",
    '.menu-btn[aria-expanded="true"] .menu-ico::before{transform:',
    '.menu-btn[aria-expanded="true"] .menu-ico::after{transform:',
    ".js-menu .menu-btn{justify-content:center;width:44px;height:44px;",
    "background:currentColor",
    ".js-menu .menu{padding-left:max(var(--pad)",
    "@media(prefers-reduced-motion:reduce){.menu-ico",
    ".menu-btn{display:none}",
    ".js-menu .menu.open{display:flex}",
))
for number, line in enumerate(css.splitlines(), 1):
    if ".menu-ico" in line and "url(" in line.lower():
        failures.append(f"{css_path}:{number}: unexpected URL in menu icon CSS")

script_path = "assets/menu.js"
script = read(script_path)
check_count(script_path, script, "menu-ico", 0)
check_contains(script_path, script, ("aria-expanded",))
for asset in sorted((ROOT / "assets").rglob("*")):
    if asset.is_file() and "menu" in asset.name.lower() and asset != ROOT / script_path:
        failures.append(f"{asset.relative_to(ROOT)}: unexpected menu asset")

check_contains("index.html", english, (
    "75 000 SEK ex VAT",
    "contact@transformationbeyond.se",
    "https://cal.com/conny-wadbro-impk9g/architecture-review",
))

if failures:
    print(*failures, sep="\n")
    raise SystemExit(1)
print("ok")
