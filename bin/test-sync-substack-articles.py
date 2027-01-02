#!/usr/bin/env python3
"""Check bin/sync-substack-articles.py with made-up feeds and pages. No network.

Usage:
  python3 bin/test-sync-substack-articles.py
"""
from contextlib import redirect_stderr, redirect_stdout
from email.message import Message
from email.utils import format_datetime
from html import escape
from pathlib import Path
import datetime as dt
import importlib.util
import io
import json
import re
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("sync_substack_articles", ROOT / "bin/sync-substack-articles.py")
sync = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sync)

BASE = "https://beyondbrev.substack.com/p/"
GOLDEN = """# A comment that must survive.
- title: "2027: Vad kommer AI att förändra på riktigt?"
  url: https://beyondbrev.substack.com/p/2027-vad-kommer-ai-att-forandra-pa
  date: '2027-01-01'
  lang: sv
""".encode("utf-8")
SECTIONS = [{"id": 77, "name": "Utanför veckan", "is_private": False}, {"id": 78, "name": "Annat", "is_private": False}]
BODY = "HEMLIG BRÖDTEXT"
OMIT = object()  # as a post field: leave the field out of the page
failures = []


def require(ok, message):
    if not ok:
        failures.append(message)


class Text:
    """One published text: its feed item and its page. Keyword arguments change one source only."""

    def __init__(self, slug, title, when, **changes):
        self.url, self.title, self.changes = BASE + slug, title, changes
        self.when = dt.datetime.fromisoformat(when + "+00:00")

    def item(self):
        c = {"title": self.title, "link": self.url, "guid": self.url, "pubDate": format_datetime(self.when, usegmt=True),
             "extra": "", **self.changes.get("feed", {})}
        return (f'<item><title>{escape(c["title"])}</title><link>{escape(c["link"])}</link>'
                f'<guid isPermaLink="false">{escape(c["guid"])}</guid><dc:creator>Conny Wadbro</dc:creator>'
                f'<pubDate>{c["pubDate"]}</pubDate><description>{BODY}</description>{c["extra"]}</item>')

    def page(self):
        if "html" in self.changes:
            return self.changes["html"]
        iso = self.when.isoformat()
        post = {"publication_id": 12466313, "canonical_url": self.url, "title": self.title,
                "post_date": iso.replace("+00:00", ".412Z"), "language": "sv", "audience": "everyone", "is_published": True,
                "type": "newsletter", "section_id": None, "postTags": [], "hide_from_feed": False,
                "audience_before_archived": None, "meter_type": "none", "body_html": BODY, **self.changes.get("post", {})}
        post = {key: value for key, value in post.items() if value is not OMIT}
        pub = {"id": 12466313, "subdomain": "beyondbrev", "sections": [], **self.changes.get("pub", {})}
        article = {"@context": "https://schema.org", "@type": "NewsArticle", "url": self.url, "headline": self.title,
                   "datePublished": iso, "isAccessibleForFree": True, **self.changes.get("ld", {})}
        script = lambda data: json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
        return (f'<!DOCTYPE html><html><head><link rel="canonical" href="{self.changes.get("canonical", self.url)}">'
                f'<script type="application/ld+json">{script(article)}</script></head><body><p>{BODY}</p>'
                f'<script type="application/json" id="preloads-json">{script({"pub": pub, "post": post})}</script></body></html>')


def golden(**changes):
    return Text("2027-vad-kommer-ai-att-forandra-pa", "2027: Vad kommer AI att förändra på riktigt?", "2027-01-01T16:03:12", **changes)


def second(**changes):
    return Text("en-ny-artikel", 'En "ny" artikel \\ & mer', "2027-01-09T23:30:00", **changes)


def classified(**changes):
    """The second article, in the intended section."""
    return second(**{**changes, "post": {"section_id": 77, **changes.get("post", {})}, "pub": {"sections": SECTIONS, **changes.get("pub", {})}})


def feed(texts):
    return ('<?xml version="1.0" encoding="UTF-8"?><rss xmlns:dc="http://purl.org/dc/elements/1.1/" version="2.0"><channel>'
            "<title>&amp; Beyond</title><link>https://beyondbrev.substack.com</link><language>sv</language>"
            + "".join(t.item() for t in texts) + "</channel></rss>")


WEEKLY = Text("vad-har-ni-redan-beslutat-i-vantan", "Vad har ni redan beslutat i väntan på AI? #5", "2026-12-28T06:00:00")
OLD = Text("gammal-text", "Gammal text", "2026-11-01T06:00:00")
NEW = {"title": 'En "ny" artikel \\ & mer', "url": BASE + "en-ny-artikel", "date": "2027-01-10", "lang": "sv"}  # 00:30 in Sweden


class Result:
    pass


def run(texts, *args, raw_feed=None, data=GOLDEN, beyond=None, before=None):
    """Run the script's main() on a small site. Returns exit code, output, data before and after, and the pages fetched."""
    with tempfile.TemporaryDirectory() as tmp:
        site, result = Path(tmp), Result()
        (site / "_data").mkdir()
        (site / "_beyond").mkdir()
        (site / sync.DATA).write_bytes(data)
        for name, front in (beyond or {}).items():
            (site / "_beyond" / name).write_text(f"---\n{front}\n---\nText.\n", encoding="utf-8")
        result.fetched = []
        pages = {t.url: t.page() for t in texts}

        def fetch(url, kind):
            result.fetched.append(url)
            if kind == "feed":
                return feed(texts) if raw_feed is None else raw_feed
            if url not in pages or pages[url] is None:
                raise sync.SyncError("network")
            return pages[url]

        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            result.code = sync.main(list(args), fetch, site)
        result.out, result.err = out.getvalue(), err.getvalue()
        result.data = (site / sync.DATA).read_bytes()
        result.files = sorted(p.relative_to(site).as_posix() for p in site.rglob("*") if p.is_file())
        require(BODY not in result.out + result.err and BODY.encode() not in result.data, "article text was printed or stored")
        require(result.files == sorted([sync.DATA, *(f"_beyond/{n}" for n in beyond or {})]), f"unexpected files: {result.files}")
        return result


def unchanged(name, result, code, words=""):
    require(result.code == code, f"{name}: expected exit {code}, got {result.code}: {result.out}{result.err}")
    require(words in result.out + result.err, f"{name}: expected {words!r}, got {result.out}{result.err}")
    require(result.data == GOLDEN, f"{name}: the data file changed")


def refused(name, texts, words, *args, **kwargs):
    unchanged(name, run(texts, "--write", *args, **kwargs), 1, words)


def skipped(name, text, words):
    """Left out by discovery, and refused when named as approved."""
    unchanged(f"{name}, discovery", run([text, golden(), OLD], "--write"), 0, words)
    unchanged(f"{name}, approved", run([text, golden(), OLD], "--write", "--published-article", text.url), 1, words)


def added(name, result):
    require(result.code == 0, f"{name}: {result.err}")
    require(result.data.startswith(GOLDEN), f"{name}: the earlier bytes changed")
    require(sync.parse_entries(result.data) == sync.parse_entries(GOLDEN) + [NEW], f"{name}: got {result.data.decode()}")


APPROVED = ("--published-article", second().url)

# the article already listed: checked, nothing changes
unchanged("golden", run([golden(), WEEKLY], "--write"), 0, "no change")
unchanged("golden named as approved", run([golden(), WEEKLY], "--write", "--published-article", golden().url), 0, "no change")
# the real page has no hide_from_feed
real = golden(post={"hide_from_feed": OMIT, "post_date": "2027-01-01T16:03:12.076Z"})
unchanged("golden without hide_from_feed", run([real, WEEKLY], "--write"), 0, "no change")
unchanged("golden without hide_from_feed, approved", run([real, WEEKLY], "--write", "--published-article", real.url), 0, "no change")
aged = run([WEEKLY, OLD], "--write", data=GOLDEN.replace(b"2027-01-01", b"2026-10-01"))
require(aged.code == 0 and "not checked" in aged.out and b"2026-10-01" in aged.data, "an entry too old for the feed was not kept")

# a new article: by its section, or by the approved publishing step
unchanged("dry run", run([classified(), golden(), WEEKLY]), 0, "would add")
result = run([classified(), golden(), WEEKLY], "--write")
added("section", result)
require(WEEKLY.url not in result.fetched, "a numbered letter was fetched")
again = run([classified(), golden(), WEEKLY], "--write", data=result.data)
require(again.code == 0 and again.data == result.data and "no change" in again.out, f"second run: not a no-op: {again.out}{again.err}")
unchanged("approved, dry run", run([second(), golden(), WEEKLY], *APPROVED), 0, "would add")
added("approved", run([second(), golden(), WEEKLY], "--write", *APPROVED))
added("approved and in the section", run([classified(), golden()], "--write", *APPROVED))

# no positive classification: never guessed from a missing number
unchanged("no sections", run([second(), golden(), OLD], "--write"), 0, "not in the section")
unchanged("section exists, text outside it", run([second(pub={"sections": SECTIONS}), golden(), OLD], "--write"), 0, "not in the section")
skipped("section without is_private", classified(pub={"sections": [{"id": 77, "name": "Utanför veckan"}]}), "not in the section")
for value in (True, None, 0, "", "false"):
    skipped(f"section with is_private {value!r}", classified(pub={"sections": [{**SECTIONS[0], "is_private": value}]}), "not in the section")
skipped("another section", classified(post={"section_id": 78}), "not in the section")

# what never belongs on the list, in the right section or not
skipped("weekly", Text("veckobrev", "Ett veckobrev #6", "2027-01-04T06:00:00", post={"section_id": 77}, pub={"sections": SECTIONS}), "numbered")
for name, words, changes in (
        ("English", "Swedish", {"post": {"language": "en"}}),
        ("paid", "open to everyone", {"post": {"audience": "only_paid"}}),
        ("paywalled page", "open to everyone", {"ld": {"isAccessibleForFree": False}}),
        ("metered", "open to everyone", {"post": {"meter_type": "metered"}}),
        ("paid before it was archived", "open to everyone", {"post": {"audience_before_archived": "only_paid"}}),
        ("draft", "not published", {"post": {"is_published": False}}),
        ("hidden", "hidden", {"post": {"hide_from_feed": True}}),
        ("hidden is null", "hidden", {"post": {"hide_from_feed": None}}),
        ("hidden is text", "hidden", {"post": {"hide_from_feed": "false"}})):
    skipped(name, classified(**changes), words)


def other(**post):
    return Text("en-annan-text", "En annan text", "2027-01-08T06:00:00", post=post)


# an unknown language or type stops the whole run, also when a good article is already planned; known English is only skipped
for field, values in (("language", (OMIT, None, "", "de", ["sv"])), ("type", (OMIT, None, "", "podcast", ["newsletter"]))):
    for value in values:
        name = f"{field} {'missing' if value is OMIT else repr(value)}"
        refused(name, [classified(), other(**{field: value}), golden()], f"unknown {field}")
        refused(f"{name}, approved", [second(post={field: value}), golden()], f"unknown {field}", *APPROVED)
added("next to an English text", run([classified(), other(language="en"), golden()], "--write"))

# a page of our own, by address or by title, language and date
TITLE = f"title: {json.dumps(NEW['title'])}"
for name, front in (("address", f"title: Annan\ndate: '2026-12-01'\nsubstack: \"{NEW['url']}\""),
                    ("title and plain date", f"{TITLE}\ndate: '2027-01-10'\nlang: sv\nkind: sunday-column"),
                    ("title and time", f"{TITLE}\ndate: 2027-01-10 00:30:00 +0100")):
    unchanged(f"archived by {name}", run([classified(), golden()], "--write", beyond={"a.md": front}), 0, "page of our own")
    refused(f"archived by {name}, approved", [classified(), golden()], "page of our own", *APPROVED, beyond={"a.md": front})
added("same title in English", run([classified(), golden()], "--write", beyond={"a.md": f"{TITLE}\ndate: '2027-01-10'\nlang: en"}))
refused("broken archive", [classified(), golden()], "_beyond/a.md", beyond={"a.md": "title: a\ntitle: b\ndate: '2027-01-10'"})
twin = Text("en-ny-artikel-2", NEW["title"], "2027-01-09T23:30:00", post={"section_id": 77}, pub={"sections": SECTIONS})
refused("two addresses for one article", [classified(), twin, golden()], "same title and date")

# the listed article has changed: said, never rewritten, and nothing else is added
renamed = golden()
renamed.title = "Ny rubrik"
refused("renamed", [classified(), renamed], "correct it by hand")
moved = golden()
moved.when += dt.timedelta(days=2)
refused("moved", [classified(), moved], "correct it by hand")
refused("closed", [classified(), golden(post={"audience": "only_paid"})], "is now")
refused("withdrawn", [classified(), OLD], "no longer in the feed")

# sources that disagree stop the whole run
for name, words, changes in (
        ("feed title", "titles", {"feed": {"title": "Annan"}}),
        ("headline", "titles", {"ld": {"headline": "Annan"}}),
        ("feed date", "dates", {"feed": {"pubDate": "Fri, 08 Jan 2027 08:00:00 GMT"}}),
        ("datePublished", "dates", {"ld": {"datePublished": "2027-01-08T23:30:00+00:00"}}),
        ("date without zone", "timestamp", {"post": {"post_date": "2027-01-09T23:30:00"}}),
        ("impossible date", "valid time", {"post": {"post_date": "2027-02-30T23:30:00Z"}}),
        ("canonical", "canonical", {"canonical": BASE + "annan"}),
        ("canonical_url", "another address", {"post": {"canonical_url": BASE + "annan"}}),
        ("JSON-LD url", "another address", {"ld": {"url": "https://example.com/p/en-ny-artikel"}}),
        ("post of another publication", "another publication", {"post": {"publication_id": 1}}),
        ("another publication", "another publication", {"pub": {"id": 1}}),
        ("another subdomain", "another publication", {"pub": {"subdomain": "annan"}}),
        ("unknown section", "section_id", {"post": {"section_id": 99}}),
        ("two sections of that name", "two sections", {"pub": {"sections": [SECTIONS[0], {**SECTIONS[0], "id": 79}]}}),
        ("guid", "guid", {"feed": {"guid": BASE + "annan"}}),
        ("two titles in the feed", "title", {"feed": {"extra": "<title>Annan</title>"}}),
        ("bad pubDate", "pubDate", {"feed": {"pubDate": "igår"}}),
        ("no page", "network", {"html": None}),
        ("empty page", "canonical", {"html": "<html></html>"})):
    refused(name, [classified(**changes), golden()], words)
    refused(f"{name}, approved", [classified(**changes), golden()], words, *APPROVED)
for title in ("Två\nrader", "<b>Fet</b>", "Dold \u202e text", " Mellanslag"):
    unsafe = classified()
    unsafe.title = title
    refused(f"title {title!r}", [unsafe, golden()], "plain text")

html = classified().page()
for name, words, broken in (
        ("repeated JSON key", "duplicate key", html.replace('"pub": {', '"pub": {"id": 1, ', 1)),
        ("malformed preloads", "malformed JSON", html.replace('{"pub"', '{pub', 1)),
        ("malformed JSON-LD", "malformed JSON", html.replace('{"@context"', "{", 1)),
        ("two preloads", "preloads-json", html.replace("</body>", '<script type="application/json" id="preloads-json">{}</script></body>')),
        ("no preloads", "preloads-json", html.replace("preloads-json", "other")),
        ("no NewsArticle", "NewsArticle", html.replace("NewsArticle", "WebPage")),
        ("two canonical links", "canonical", html.replace("</head>", f'<link rel="canonical" href="{NEW["url"]}"></head>'))):
    require(broken != html, f"{name}: the fixture did not change")
    refused(name, [classified(html=broken), golden()], words)

# metadata inside an inert element does not count, and does not disturb the active metadata next to it
pieces = [re.search(pattern, html, re.S)[0] for pattern in (
    r'<link rel="canonical"[^>]*>', r'<script type="application/ld\+json">.*?</script>', r'<script type="application/json".*?</script>')]
for tag in sorted(sync.INERT | sync.FOREIGN):
    refused(f"all metadata in {tag}", [classified(html=f"<html><{tag}>{''.join(pieces)}</{tag}></html>"), golden()], "canonical")
    for piece, words in zip(pieces, ("canonical", "NewsArticle", "preloads-json")):
        refused(f"{words} in {tag}", [classified(html=html.replace(piece, f"<{tag}>{piece}</{tag}>")), golden()], words)
        added(f"{words} also in {tag}", run([classified(html=html.replace(piece, f"<{tag}>{piece}</{tag}>{piece}")), golden()], "--write"))
for name, start in (("nested template", "<template><template></template>"), ("self-closed template", "<template/>"),
                    ("end tag as text", "<template><textarea></template></textarea>")):
    refused(name, [classified(html=f"<html>{start}{''.join(pieces)}</template></html>"), golden()], "canonical")

for name, start in (("plaintext", "<plaintext>"), ("plaintext with an end tag", "<plaintext></plaintext>"),
                    ("plaintext in a template", "<template><plaintext></plaintext></template>"),
                    ("svg title left open", "<svg><title></svg>")):
    refused(name, [classified(html=f"<html>{start}{''.join(pieces)}</html>"), golden()], "canonical")
for name, harmless in (("plaintext as text", "<textarea><plaintext></textarea>"),
                       ("icons", '<svg/><svg><title/><path d="M0 0"/></svg><svg><title>Ikon</title></svg><math><mi>x</mi></math>')):
    added(f"{name} before the metadata", run([classified(html=html.replace("<head>", f"<head>{harmless}")), golden()], "--write"))

# the feed itself
good = feed([classified(), golden()])
for name, words, raw in (
        ("malformed XML", "malformed XML", good[:-5]),
        ("document type", "document type", good.replace("<rss", '<!DOCTYPE rss [<!ENTITY a "b">]><rss', 1)),
        ("not RSS", "expected RSS", "<html></html>"),
        ("no items", "items", feed([])),
        ("repeated item", "listed twice", feed([classified(), classified(), golden()])),
        ("another feed", "another publication", good.replace("<link>https://beyondbrev.substack.com<", "<link>https://example.com<", 1))):
    refused(name, [classified(), golden()], words, raw_feed=raw)

# addresses: only https://beyondbrev.substack.com/p/<slug>, in the feed and as input
for url in ("http://beyondbrev.substack.com/p/a", "https://example.com/p/a", "https://beyondbrev.substack.com.example.com/p/a",
            "https://user:pass@beyondbrev.substack.com/p/a", "https://beyondbrev.substack.com:443/p/a", BASE + "a?x=1", BASE + "a#b",
            BASE + "a/comments", BASE + "../feed", BASE + "a\n", BASE, "https://beyondbrev.substack.com/feed"):
    result = run([classified(), golden()], "--write", "--published-article", url)
    unchanged(f"input {url!r}", result, 1, "expected https")
    require(not result.fetched, f"input {url!r}: something was fetched")
    if url.strip() == url:
        refused(f"feed link {url}", [classified(feed={"link": url, "guid": url}), golden()], "expected https")
refused("approved but not in the feed", [golden(), WEEKLY], "not in the feed", *APPROVED)

# a broken data file, and a write that fails at the last step
for name, data in (("repeated key", GOLDEN + b"  lang: sv\n"), ("repeated entry", GOLDEN + GOLDEN), ("extra field", GOLDEN + b"  kind: x\n"),
                   ("impossible date", GOLDEN.replace(b"2027-01-01", b"2027-02-30"))):
    result = run([classified(), golden()], "--write", data=data)
    require(result.code == 1 and result.data == data, f"data file, {name}: expected a refusal without a change")


def fail(*_):
    raise OSError("disk")


replace = sync.os.replace
sync.os.replace = fail
try:
    refused("failed write", [classified(), golden()], "disk")
finally:
    sync.os.replace = replace


# the network layer, with a made-up opener
class Response:
    def __init__(self, body=b"ok", status=200, url=sync.FEED, kind="application/xml"):
        self.stream, self.status, self.url, self.headers = io.BytesIO(body), status, url, Message()
        self.headers["Content-Type"] = f"{kind}; charset=utf-8"
        self.read1 = self.stream.read1

    def geturl(self):
        return self.url

    def __enter__(self):
        return self

    def __exit__(self, *_):
        return False


class Opener:
    def __init__(self, response):
        self.response, self.request = response, None

    def open(self, request, timeout):
        self.request = request
        if isinstance(self.response, Exception):
            raise self.response
        return self.response


def fetch_fails(name, response, url=sync.FEED, kind="feed"):
    try:
        sync.Fetcher(Opener(response))(url, kind)
    except sync.SyncError:
        return
    failures.append(f"fetch, {name}: expected a refusal")


opener = Opener(Response())
require(sync.Fetcher(opener)(sync.FEED, "feed") == "ok", "fetch: a good answer was not returned")
require({name.lower() for name, _ in opener.request.header_items()} <= {"user-agent", "accept-encoding"}, "fetch: unexpected headers")
fetch_fails("status", Response(status=204))
fetch_fails("another address", Response(url="https://example.com/feed"))
fetch_fails("content type", Response(kind="text/html"))
fetch_fails("size", Response(b"x" * (sync.MAX_BYTES + 1)))
fetch_fails("encoding", Response(b"\xff"))
fetch_fails("timeout", TimeoutError())
fetch_fails("redirect", sync.urllib.error.HTTPError(sync.FEED, 302, "Found", Message(), None))
fetch_fails("another host", Response(), "https://example.com/feed")
fetch_fails("another path", Response(), "https://beyondbrev.substack.com/account", "page")
require(sync.NoRedirect().redirect_request(None, None, 302, "Found", {}, sync.FEED) is None, "fetch: a redirect is followed")
limited = sync.Fetcher(Opener(Response()))
limited.requests = sync.MAX_REQUESTS
try:
    limited(sync.FEED, "feed")
    failures.append("fetch: no limit on the number of requests")
except sync.SyncError:
    pass

# the real files can be read
try:
    sync.parse_entries((ROOT / sync.DATA).read_bytes())
    require(sync.load_archive(ROOT), "_beyond/: no texts found")
except sync.SyncError as error:
    failures.append(f"the site's own files: {error}")

if failures:
    print(*failures, sep="\n")
    raise SystemExit(1)
print("ok")
