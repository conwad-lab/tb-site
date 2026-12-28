#!/usr/bin/env python3
"""Check the archive sources and the links to each language edition."""

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
failures = []


def check(path, *, front_matter=(), contains=(), excludes=()):
    try:
        source = (ROOT / path).read_text(encoding="utf-8")
    except OSError as error:
        failures.append(f"{path}: {error.strerror}")
        return

    if front_matter:
        lines = source.splitlines()
        if lines[:1] != ["---"] or "---" not in lines[1:]:
            failures.append(f"{path}: missing front matter")
        else:
            fields = lines[1:lines.index("---", 1)]
            for field in front_matter:
                if field not in fields:
                    failures.append(f"{path}: missing front matter field {field!r}")
    for text in contains:
        if text not in source:
            failures.append(f"{path}: missing {text!r}")
    for text in excludes:
        if text in source:
            failures.append(f"{path}: unexpected {text!r}")


check(
    "beyond/en/index.html",
    front_matter=("layout: beyond-base", "archive_home: true", "lang: en", "alt_url: /beyond/"),
    contains=(
        'where: "lang", "en" | sort: "date" | reverse',
        'for="signup-email-en">Your email address',
        ">Subscribe<",
        'action="https://beyondbrev.substack.com/subscribe"',
        'method="get"',
        'name="email"',
        'letters-page.html lang="en"',
        "One subscription for the weekly letter and the columns",
    ),
    excludes=("l.lang != 'en'", "beyond_months", "vecka", "Prenumerera", 'class="follow"'),
)
check(
    "beyond/index.html",
    front_matter=("alt_url: /beyond/en/",),
    contains=("l.lang != 'en'", "Din e-postadress", 'class="follow"', 'letters-page.html lang="sv"',
              "En prenumeration för veckobrevet och krönikorna"),
)
check(
    "_includes/letters-page.html",
    contains=("The first English issue is posted here once it is published.",
              "Det första numret läggs upp här när det är publicerat."),
)
check(
    "_includes/site-header.html",
    contains=(
        """<a href="/beyond/en/"{% if include.section == "beyond" %} aria-current="{{ here }}"{% endif %}>&amp; Beyond</a>""",
        """<a href="/beyond/"{% if include.section == "beyond" %} aria-current="{{ here }}"{% endif %}>&amp; Beyond</a>""",
        'aria-label="Huvudmeny"',
    ),
)
check(
    "_includes/site-footer.html",
    contains=(
        "reg. no 559411-1634 · Lomma, Sweden",
        '<span id="skane">org.nr 559411-1634 · Lomma, Skåne</span>',
        '<a href="/beyond/en/">&amp; Beyond — weekly letter</a>',
        '<a href="/beyond/">&amp; Beyond — veckobrev</a>',
    ),
)
check(
    "_layouts/beyond-letter.html",
    contains=(
        """href="{{ '/beyond/en/' | relative_url }}">← All issues of""",
        """href="{{ '/beyond/' | relative_url }}">← Alla nummer av""",
    ),
)
check(
    "_includes/latest-letter-cover.html",
    contains=(
        'href="{{ allurl | relative_url }}">{{ all }}',
        'assign all = "All letters" -%}{%- assign allurl = "/beyond/en/"',
        'assign all = "Alla nummer" -%}{%- assign allurl = "/beyond/"',
    ),
)
check(
    "index.html",
    contains=(
        "contact@transformationbeyond.se",
        "https://cal.com/conny-wadbro-impk9g/architecture-review",
    ),
    excludes=('href="/beyond/"', "(in Swedish)</a>"),
)
check("beyond/feed.xml", contains=("l.lang != 'en'",))

if failures:
    print(*failures, sep="\n")
    raise SystemExit(1)
print("ok")
