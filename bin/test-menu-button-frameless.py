#!/usr/bin/env python3
"""Check the frameless mobile menu button and its keyboard focus ring."""

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
failures = []
css_path = "assets/site.css"
try:
    css = (ROOT / css_path).read_text(encoding="utf-8")
except (OSError, UnicodeError) as error:
    failures.append(f"{css_path}: {error}")
    css = ""


def check_count(token, expected):
    actual = css.count(token)
    if actual != expected:
        failures.append(f"{css_path}: expected {expected} occurrence(s) of {token!r}, found {actual}")


focus = ".js-menu .menu-btn:focus-visible"
check_count(
    ".js-menu .menu-btn{display:inline-flex;align-items:center;min-height:44px;padding:0 16px;"
    "font:inherit;font-size:15px;font-weight:600;color:var(--on-blue);background:transparent;"
    "border:0;border-radius:0;cursor:pointer}.js-menu .menu-btn:focus-visible{"
    "outline:3px solid var(--white);outline-offset:2px;box-shadow:0 0 0 8px var(--black)}"
    ".js-menu .menu{display:none;", 1)
check_count("border:1px solid var(--on-blue)", 0)
check_count(focus, 1)

for token in (
    ".js-menu .menu-btn{justify-content:center;width:44px;height:44px;padding:0}",
    ".menu-btn{display:none}",
    ".js-menu .menu.open{display:flex}",
    ".motion{position:absolute;top:calc(96px + env(safe-area-inset-top,0px));"
    "right:max(var(--pad),env(safe-area-inset-right,0px));z-index:2;display:grid;"
    "place-items:center;width:40px;height:40px;padding:0;color:var(--on-blue);"
    "background:rgba(12,34,51,.5);border:1px solid rgba(248,246,241,.5);"
    "border-radius:50%;cursor:pointer}",
):
    if token not in css:
        failures.append(f"{css_path}: missing {token!r}")

for number, line in enumerate(css.splitlines(), 1):
    if focus in line and not line.startswith("@media(max-width:900px){"):
        failures.append(f"{css_path}:{number}: expected {focus} in the mobile media query")

if failures:
    print(*failures, sep="\n")
    raise SystemExit(1)
print("ok")
