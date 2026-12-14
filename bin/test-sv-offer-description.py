#!/usr/bin/env python3
"""Verify the Swedish offer description in the home page's JSON-LD."""

import json
from html.parser import HTMLParser
from pathlib import Path


EXPECTED_DESCRIPTION = (
    "En tvåveckors AI-genomlysning med fast omfattning för ledningsgruppen. "
    "Den omfattar upp till sex intervjuer med ledningen, en bedömning av er "
    "agentiska mognad, en gapanalys utifrån sex frågor och ett beslutsunderlag "
    "för ledningen med hänvisningar till källor som går att kontrollera."
)


class JsonLdParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.scripts = []
        self.current_script = None

    def handle_starttag(self, tag, attrs):
        if tag == "script" and dict(attrs).get("type") == "application/ld+json":
            self.current_script = []

    def handle_data(self, data):
        if self.current_script is not None:
            self.current_script.append(data)

    def handle_endtag(self, tag):
        if tag == "script" and self.current_script is not None:
            self.scripts.append("".join(self.current_script))
            self.current_script = None


def json_objects(value):
    if isinstance(value, dict):
        yield value
        for child in value.values():
            yield from json_objects(child)
    elif isinstance(value, list):
        for child in value:
            yield from json_objects(child)


def main():
    page = Path(__file__).resolve().parent.parent / "sv" / "index.html"
    parser = JsonLdParser()
    parser.feed(page.read_text(encoding="utf-8"))
    parser.close()

    try:
        services = [
            obj
            for script in parser.scripts
            for obj in json_objects(json.loads(script))
            if obj.get("@type") == "ProfessionalService" and obj.get("inLanguage") == "sv"
        ]
    except json.JSONDecodeError as error:
        raise SystemExit(f"sv/index.html: invalid JSON-LD: {error}") from None

    if len(services) != 1:
        raise SystemExit(
            'sv/index.html: expected exactly one ProfessionalService with '
            f'inLanguage "sv", found {len(services)}'
        )

    offer = services[0].get("makesOffer")
    description = offer.get("description") if isinstance(offer, dict) else None
    if description != EXPECTED_DESCRIPTION:
        raise SystemExit(
            "sv/index.html: ProfessionalService.makesOffer.description differs "
            f"from the expected Swedish text\nExpected: {EXPECTED_DESCRIPTION!r}\n"
            f"Found: {description!r}"
        )

    print("ok")


if __name__ == "__main__":
    main()
