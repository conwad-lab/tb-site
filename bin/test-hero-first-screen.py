#!/usr/bin/env python3
"""Check the shared hero height."""

from pathlib import Path
import re
import sys


def check_css(source):
    css = re.sub(r"/\*.*?\*/", "", source, flags=re.S)
    if not re.search(r"^\.hero\{(?:[^}\n]*;)?\s*min-height:86svh(?=[;}])", css, re.M):
        yield ".hero must set min-height:86svh"
    for selector, body in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
        if selector.lstrip().startswith(".hero") and re.search(
            r"(?:^|;)\s*min-height\s*:\s*100svh\b", body
        ):
            yield f"{' '.join(selector.split())} still sets min-height:100svh"


def main():
    checks = (
        ("assets/site.css", check_css, ()),
    )
    failures = []
    for path, check, args in checks:
        try:
            source = Path(path).read_text(encoding="utf-8")
            failures.extend(f"{path}: {message}" for message in check(source, *args))
        except (OSError, UnicodeError) as error:
            failures.append(f"{path}: {error}")
    if failures:
        print("\n".join(failures))
        return 1
    print("ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
