#!/usr/bin/env python3
"""Add links to Swedish articles published on Substack only to _data/external_articles.yml.

Usage:
  python3 bin/sync-substack-articles.py                                  # dry run: shows what would be added
  python3 bin/sync-substack-articles.py --write                          # writes the file
  python3 bin/sync-substack-articles.py --published-article URL [--write]

An article is never classified by guesswork. Without --published-article, only a text in the public
Substack section "Utanför veckan" is added; every other new text is skipped. --published-article is for
the editorial publishing step that has already approved and published an Utanför veckan article: it says
what kind of text it is, and everything else is still checked against the feed and the page.

Links already in the file are checked, never changed or removed. Any missing, malformed or conflicting
source stops the run: exit 1, nothing written. Only title, address, date and language are kept;
no article text is stored or printed. Needs Python 3.9 or later and PyYAML.
"""
import argparse
import datetime as dt
import email.utils
import http.client
import json
import os
from html.parser import HTMLParser
from pathlib import Path
import re
import stat
import sys
import tempfile
import time
import unicodedata
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from zoneinfo import ZoneInfo

try:
    import yaml
except ImportError:
    sys.exit("PyYAML is missing: pip install pyyaml")

SITE = Path(__file__).resolve().parent.parent
DATA = "_data/external_articles.yml"
ORIGIN = "https://beyondbrev.substack.com"
FEED = ORIGIN + "/feed"
SUBDOMAIN = "beyondbrev"
PUBLICATION = 12466313
SECTION = "Utanför veckan"
STOCKHOLM = ZoneInfo("Europe/Stockholm")
ARTICLE_URL = re.compile(re.escape(ORIGIN) + r"/p/[a-z0-9][a-z0-9-]{0,199}")
TIMESTAMP = re.compile(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d{3}|\.\d{6})?(?:Z|[+-]\d\d:\d\d)")
# The weekly letter's title ends with its number. It only ever excludes a text: no number proves nothing.
NUMBERED = re.compile(r"#\s?\d+\s*\Z")
CREATOR = "{http://purl.org/dc/elements/1.1/}creator"
FIELDS = ("title", "url", "date", "lang")
MAX_BYTES = 5_000_000
MAX_ITEMS = 50
MAX_REQUESTS = MAX_ITEMS + 1
MAX_SECONDS = 30
CONTENT_TYPES = {"feed": {"application/xml", "text/xml", "application/rss+xml"}, "page": {"text/html"}}


class SyncError(Exception):
    """The sources cannot be trusted, or the request cannot be met: nothing is written."""


class NotEligible(Exception):
    """A consistent text that does not belong on the list."""


# ---- network

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None  # urllib then raises HTTPError for the 3xx answer


class Fetcher:
    """Anonymous GET of the feed or one article page: no cookies, no redirects, bounded in number, size and time."""

    def __init__(self, opener=None):
        self.opener = opener or urllib.request.build_opener(NoRedirect)
        self.requests = 0

    def __call__(self, url, kind):
        if not (url == FEED if kind == "feed" else ARTICLE_URL.fullmatch(url)):
            raise SyncError(f"refuses to fetch {url!r}")
        self.requests += 1
        if self.requests > MAX_REQUESTS:
            raise SyncError("too many requests")
        request = urllib.request.Request(url, headers={
            "User-Agent": "Mozilla/5.0 (compatible; feed-link-check/1.0)", "Accept-Encoding": "identity"})
        deadline = time.monotonic() + MAX_SECONDS
        body = bytearray()
        try:
            with self.opener.open(request, timeout=10) as response:
                if response.status != 200 or response.geturl() != url:
                    raise SyncError(f"{url}: expected a direct 200 answer")
                if response.headers.get_content_type() not in CONTENT_TYPES[kind]:
                    raise SyncError(f"{url}: unexpected content type")
                if response.headers.get("Content-Encoding", "identity").lower() != "identity":
                    raise SyncError(f"{url}: unexpected content encoding")
                while chunk := response.read1(65536):
                    body += chunk
                    if len(body) > MAX_BYTES:
                        raise SyncError(f"{url}: larger than {MAX_BYTES} bytes")
                    if time.monotonic() > deadline:
                        raise SyncError(f"{url}: slower than {MAX_SECONDS} seconds")
            return body.decode("utf-8")
        except urllib.error.HTTPError as error:
            raise SyncError(f"{url}: HTTP {error.code}") from None
        except (OSError, http.client.HTTPException, UnicodeDecodeError) as error:
            raise SyncError(f"{url}: {type(error).__name__}") from None


# ---- parsing

def article_url(value, where):
    if not isinstance(value, str) or not ARTICLE_URL.fullmatch(value):
        raise SyncError(f"{where}: expected {ORIGIN}/p/<slug>, got {value!r}")
    return value


def timestamp(value, where):
    if not isinstance(value, str) or not TIMESTAMP.fullmatch(value):
        raise SyncError(f"{where}: not an ISO timestamp with a time zone")
    try:
        return dt.datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        raise SyncError(f"{where}: not a valid time") from None


def swedish_date(moment):
    return moment.astimezone(STOCKHOLM).date().isoformat()


def same_moment(a, b):
    """The feed has whole seconds, the page may have milliseconds."""
    return abs(a - b) <= dt.timedelta(seconds=1) and swedish_date(a) == swedish_date(b)


def child_text(element, tag, where):
    found = element.findall(tag)
    if len(found) != 1 or len(found[0]) or not (found[0].text or "").strip():
        raise SyncError(f"{where}: expected exactly one {tag.rpartition('}')[2]} with text")
    return found[0].text


def parse_feed(text):
    """{url: (title, moment)} for every item in the publication's feed."""
    if "<!DOCTYPE" in text or "<!ENTITY" in text:
        raise SyncError("feed: document type declarations are not accepted")
    try:
        root = ET.fromstring(text)
    except ET.ParseError:
        raise SyncError("feed: malformed XML") from None
    channels = root.findall("channel")
    if root.tag != "rss" or len(channels) != 1:
        raise SyncError("feed: expected RSS with one channel")
    if child_text(channels[0], "link", "feed").strip().rstrip("/") != ORIGIN:
        raise SyncError("feed: belongs to another publication")
    elements = channels[0].findall("item")
    if not 0 < len(elements) <= MAX_ITEMS:
        raise SyncError(f"feed: expected 1 to {MAX_ITEMS} items, got {len(elements)}")
    items = {}
    for number, element in enumerate(elements, 1):
        where = f"feed item {number}"
        url = article_url(child_text(element, "link", where).strip(), where)
        if child_text(element, "guid", where).strip() != url:
            raise SyncError(f"{where}: guid and link differ")
        child_text(element, CREATOR, where)
        try:
            moment = email.utils.parsedate_to_datetime(child_text(element, "pubDate", where).strip())
        except (ValueError, TypeError, IndexError):
            moment = None
        if moment is None or moment.tzinfo is None:
            raise SyncError(f"{where}: pubDate is not a time with a time zone")
        if url in items:
            raise SyncError(f"{where}: {url} is listed twice")
        items[url] = (child_text(element, "title", where), moment)
    return items


def parse_json(text, where):
    def unique(pairs):
        result = dict(pairs)
        if len(result) != len(pairs):
            raise ValueError("duplicate key")
        return result

    def constant(name):
        raise ValueError(name)

    try:
        return json.loads(text, object_pairs_hook=unique, parse_constant=constant)
    except (ValueError, RecursionError):
        raise SyncError(f"{where}: malformed JSON or a duplicate key") from None


# Markup inside these is not the page's metadata. A template, svg or math can hold elements; the others hold text up to
# their own end tag, and after <plaintext> the rest of the page is text, whatever it says.
INERT = {"template", "noscript", "textarea", "title", "iframe", "noembed", "noframes", "xmp"}
FOREIGN = {"svg", "math"}


class PageParser(HTMLParser):
    """Collects the page's active canonical link and the two kinds of metadata script, and nothing else."""

    def __init__(self, text):
        super().__init__()
        self.canonical, self.preloads, self.json_ld = [], [], []
        self.into, self.inert = None, []
        self.feed(text)
        self.close()

    def handle_startendtag(self, tag, attrs):
        foreign = bool(self.inert) and self.inert[-1] in FOREIGN
        self.handle_starttag(tag, attrs)
        if foreign or tag not in INERT:  # <template/> is an open tag in HTML, but <title/> is closed in svg
            self.handle_endtag(tag)

    def handle_starttag(self, tag, attrs):
        if (tag in INERT or tag in FOREIGN or tag == "plaintext") and (
                not self.inert or self.inert[-1] == "template" or self.inert[-1] in FOREIGN):
            self.inert.append(tag)
        if self.inert:
            return
        a = dict(reversed(attrs))  # the first of two equal attributes counts, as in a browser
        if tag == "link" and "canonical" in (a.get("rel") or "").lower().split():
            self.canonical.append(a.get("href"))
        if tag == "script":
            kind, self.into = (a.get("type") or "").strip().lower(), None
            if a.get("id") == "preloads-json" and kind == "application/json":
                self.into = []
                self.preloads.append(self.into)
            elif kind == "application/ld+json":
                self.into = []
                self.json_ld.append(self.into)

    def handle_endtag(self, tag):
        if self.inert and tag == self.inert[-1] and tag != "plaintext":  # nothing ends plaintext
            self.inert.pop()
        if tag == "script":
            self.into = None

    def handle_data(self, data):
        if self.into is not None:
            self.into.append(data)


def need(mapping, key, kind, where):
    value = mapping.get(key) if isinstance(mapping, dict) else None
    if type(value) is not kind:  # not isinstance: True is an int
        raise SyncError(f"{where}: {key} is missing or has the wrong type")
    return value


def news_article(scripts, where):
    found = []
    for script in scripts:
        data = parse_json("".join(script), f"{where} JSON-LD")
        nodes = data if isinstance(data, list) else [data]
        for node in list(nodes):
            if isinstance(node, dict) and isinstance(node.get("@graph"), list):
                nodes = nodes + node["@graph"]
        for node in nodes:
            kinds = node.get("@type") if isinstance(node, dict) else None
            if "NewsArticle" in (kinds if isinstance(kinds, list) else [kinds]):
                found.append(node)
    if len(found) != 1:
        raise SyncError(f"{where}: expected exactly one NewsArticle, got {len(found)}")
    return found[0]


def section_of(pub, post, where):
    """"intended" for the public section Utanför veckan, "other" for another section, None without one."""
    sections = {}
    for section in need(pub, "sections", list, where):
        number = need(section, "id", int, f"{where} section")
        name = unicodedata.normalize("NFC", need(section, "name", str, f"{where} section")).strip()
        if number in sections:
            raise SyncError(f"{where}: two sections have the same id")
        sections[number] = name == SECTION and section.get("is_private") is False
    if sum(sections.values()) > 1:
        raise SyncError(f"{where}: two sections are called {SECTION}")
    if "section_id" not in post:
        raise SyncError(f"{where}: section_id is missing")
    if post["section_id"] is None:
        return None
    number = need(post, "section_id", int, where)
    if number not in sections:
        raise SyncError(f"{where}: section_id is not one of the publication's sections")
    return "intended" if sections[number] else "other"


def read_article(url, item, text):
    """(entry, section) from one page that agrees with its feed item. Raises NotEligible for a text that is not ours to list."""
    feed_title, feed_moment = item
    page = PageParser(text)
    if page.canonical != [url]:
        raise SyncError(f"{url}: the canonical link is missing, repeated or another address")
    if len(page.preloads) != 1:
        raise SyncError(f"{url}: expected exactly one preloads-json")
    data = parse_json("".join(page.preloads[0]), f"{url} preloads-json")
    pub, post = need(data, "pub", dict, url), need(data, "post", dict, url)
    article = news_article(page.json_ld, url)

    if (need(pub, "id", int, url), need(pub, "subdomain", str, url), need(post, "publication_id", int, url)) \
            != (PUBLICATION, SUBDOMAIN, PUBLICATION):
        raise SyncError(f"{url}: belongs to another publication")
    if need(post, "canonical_url", str, url) != url or need(article, "url", str, url) != url:
        raise SyncError(f"{url}: the page's metadata names another address")
    title = need(post, "title", str, url)
    if title != feed_title or title != need(article, "headline", str, url):
        raise SyncError(f"{url}: the feed and the page have different titles")
    moment = timestamp(post.get("post_date"), f"{url} post_date")
    published = timestamp(article.get("datePublished"), f"{url} datePublished")
    if not same_moment(moment, feed_moment) or not same_moment(moment, published):
        raise SyncError(f"{url}: the feed and the page have different dates")
    section = section_of(pub, post, url)
    if post.get("language") not in ("sv", "en"):
        raise SyncError(f"{url}: missing or unknown language")
    if post.get("type") != "newsletter":
        raise SyncError(f"{url}: missing or unknown type")

    for ok, reason in (
            (post.get("is_published") is True, "not published"),
            (post.get("audience") == "everyone" and post.get("audience_before_archived") in (None, "everyone")
             and post.get("meter_type") in (None, "none") and article.get("isAccessibleForFree") is True, "not open to everyone"),
            (post.get("hide_from_feed", False) is False, "hidden from the feed"),  # public pages leave it out; the text is in the feed
            (post["language"] == "sv", "not in Swedish"),
            (not NUMBERED.search(title), "a numbered weekly letter")):
        if not ok:
            raise NotEligible(reason)
    if title != title.strip() or len(title) > 300 or any(
            c in "<>" or unicodedata.category(c)[0] == "C" or unicodedata.category(c) in ("Zl", "Zp") for c in title):
        raise SyncError(f"{url}: the title is not plain text on one line")
    return {"title": title, "url": url, "date": swedish_date(moment), "lang": "sv"}, section


# ---- the site's own files

class StrictLoader(yaml.BaseLoader):
    """Every scalar as the text in the file, and no key twice."""

    def construct_mapping(self, node, deep=False):
        keys = [key.value for key, _ in node.value if isinstance(key, yaml.ScalarNode)]
        if len(set(keys)) != len(node.value):
            raise yaml.YAMLError("duplicate or composite key")
        return super().construct_mapping(node, deep=deep)


def parse_yaml(text, where):
    try:
        return yaml.load(text, Loader=StrictLoader)
    except yaml.YAMLError:
        raise SyncError(f"{where}: malformed YAML or a duplicate key") from None


def parse_entries(raw):
    try:
        entries = parse_yaml(raw.decode("utf-8"), DATA)
    except UnicodeDecodeError:
        raise SyncError(f"{DATA}: not UTF-8") from None
    entries = [] if entries is None else entries  # only comments left
    if not isinstance(entries, list):
        raise SyncError(f"{DATA}: expected a list")
    for entry in entries:
        if not isinstance(entry, dict) or set(entry) != set(FIELDS) or not all(isinstance(v, str) and v for v in entry.values()):
            raise SyncError(f"{DATA}: expected {', '.join(FIELDS)} in every entry")
        article_url(entry["url"], DATA)
        try:
            valid = dt.date.fromisoformat(entry["date"]).isoformat() == entry["date"]
        except ValueError:
            valid = False
        if not valid or entry["lang"] != "sv":
            raise SyncError(f"{DATA}: {entry['url']} has an invalid date or lang")
    if len({entry["url"] for entry in entries}) != len(entries):
        raise SyncError(f"{DATA}: the same address is listed twice")
    return entries


def same_title(title):
    return " ".join(unicodedata.normalize("NFC", title).split())


def load_archive(site):
    """(file, Substack address or None, (title, lang, Swedish date)) for every text in _beyond/, unpublished ones too."""
    archive = []
    for doc in sorted((site / "_beyond").glob("*.md")):
        where = f"_beyond/{doc.name}"
        try:
            parts = doc.read_text(encoding="utf-8").split("---\n", 2)
        except UnicodeDecodeError:
            raise SyncError(f"{where}: not UTF-8") from None
        front = parse_yaml(parts[1], where) if len(parts) == 3 and not parts[0] else None
        title, date = need(front, "title", str, where), need(front, "date", str, where)
        try:
            day = swedish_date(dt.datetime.strptime(date, "%Y-%m-%d %H:%M:%S %z")) if len(date) > 10 \
                else dt.date.fromisoformat(date).isoformat()
        except ValueError:
            raise SyncError(f"{where}: cannot read the date") from None
        link = front.get("substack")
        link = link.partition("?")[0].partition("#")[0].rstrip("/") if isinstance(link, str) else None
        archive.append((where, link, (same_title(title), front.get("lang", "sv"), day)))
    return archive


def archived_as(entry, archive):
    key = (same_title(entry["title"]), entry["lang"], entry["date"])
    return next((where for where, link, text in archive if link == entry["url"] or text == key), None)


def render(entry):
    """One entry in the file's own format. A JSON string is also a YAML double-quoted one."""
    return (f"- title: {json.dumps(entry['title'], ensure_ascii=False)}\n  url: {entry['url']}\n"
            f"  date: '{entry['date']}'\n  lang: {entry['lang']}\n")


def write_atomic(path, old, new):
    handle, name = tempfile.mkstemp(dir=path.parent, prefix=".external_articles.", suffix=".tmp")
    try:
        with os.fdopen(handle, "wb") as file:
            file.write(new)
            file.flush()
            os.fsync(file.fileno())
        os.chmod(name, stat.S_IMODE(path.stat().st_mode))
        if path.read_bytes() != old:
            raise SyncError(f"{DATA}: changed during the run")
        os.replace(name, path)
    except BaseException:
        Path(name).unlink(missing_ok=True)
        raise


# ---- the sync

def plan(fetch, site, approved=None):
    """(old bytes, new bytes, added entries, notes). Reads only; raises SyncError on any doubt about a source."""
    if approved is not None:
        article_url(approved, "--published-article")
    old = (site / DATA).read_bytes()
    entries, archive, notes, added = parse_entries(old), load_archive(site), [], []
    items = parse_feed(fetch(FEED, "feed"))
    oldest = min(swedish_date(moment) for _, moment in items.values())

    for entry in entries:
        url = entry["url"]
        where = archived_as(entry, archive)
        if where:
            raise SyncError(f"{url}: is in {DATA} and also a page of our own, {where}")
        if url not in items:
            if entry["date"] > oldest:
                raise SyncError(f"{url}: is in {DATA} but no longer in the feed")
            notes.append(f"kept, too old for the feed and not checked: {url}")
            continue
        try:
            current, _ = read_article(url, items[url], fetch(url, "page"))
        except NotEligible as reason:
            raise SyncError(f"{url}: is in {DATA} but is now {reason}") from None
        if current != entry:
            raise SyncError(f"{url}: title or date differs from {DATA}; correct it by hand")
        notes.append(f"already listed, checked: {url}")

    listed = {entry["url"] for entry in entries}
    if approved is not None and approved not in items and approved not in listed:
        raise SyncError(f"{approved}: not in the feed")
    for url in ([approved] if approved is not None else items):
        if url in listed:
            continue
        try:
            where = next((where for where, link, _ in archive if link == url), None)
            if where:
                raise NotEligible(f"already a page of our own, {where}")
            if NUMBERED.search(items[url][0]):
                raise NotEligible("a numbered weekly letter")
            entry, section = read_article(url, items[url], fetch(url, "page"))
            where = archived_as(entry, archive)
            if where:
                raise NotEligible(f"already a page of our own, {where}")
            if section == "other" or (section is None and approved is None):
                raise NotEligible(f"not in the section {SECTION}")
        except NotEligible as reason:
            if approved is not None:
                raise SyncError(f"{url}: {reason}") from None
            notes.append(f"skipped, {reason}: {url}")
            continue
        if any((same_title(e["title"]), e["date"]) == (same_title(entry["title"]), entry["date"]) for e in entries + added):
            raise SyncError(f"{url}: another address has the same title and date")
        added.append(entry)

    added.sort(key=lambda entry: (entry["date"], entry["url"]))
    new = old
    if added:
        new = old + (b"" if not old or old.endswith(b"\n") else b"\n") + "".join(map(render, added)).encode("utf-8")
        if parse_entries(new) != entries + added:
            raise SyncError(f"{DATA}: the new entries cannot be read back")
    return old, new, added, notes


def main(argv=None, fetch=None, site=SITE):
    parser = argparse.ArgumentParser(description="Add Substack-only articles to " + DATA)
    parser.add_argument("--write", action="store_true", help=f"write {DATA} (default: dry run)")
    parser.add_argument("--published-article", metavar="URL",
                        help="an Utanför veckan article that the editorial publishing step has approved and published")
    args = parser.parse_args(argv)
    try:
        old, new, added, notes = plan(fetch or Fetcher(), site, args.published_article)
        if args.write and added:
            write_atomic(site / DATA, old, new)
    except (SyncError, OSError) as error:
        print(f"stopped, nothing written: {error}", file=sys.stderr)
        return 1
    print(*notes, sep="\n")
    for entry in added:
        print(f"{'added' if args.write else 'would add'}: {entry['date']} {json.dumps(entry['title'], ensure_ascii=False)} {entry['url']}")
    if not added:
        print("no change")
    elif not args.write:
        print("dry run: use --write to save")
    return 0


if __name__ == "__main__":
    sys.exit(main())
