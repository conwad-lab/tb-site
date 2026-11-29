---
id: 039
verdict: plan
---

# Plan 039 — An English & Beyond archive

Story: `.team/backlog/039-beyond-english-archive.md`

## Approach
A second archive page, `beyond/en/index.html`, mirrors `beyond/index.html` with English copy and lists the `lang: en` issues. The shared layout's `archive_home` header and footer are Swedish today; they get an English branch chosen by the existing `en` flag (`page.lang == "en"`), copied from the English home page's header and footer. Both archives get `alt_url`, so the layout's existing `hreflang` line links them. Three links that send English readers to the Swedish archive are repointed: the cover's "All letters", the English issue's back link, and the English home page's menu and footer links. No CSS changes: `assets/archive.css` styles the English page as it does the Swedish one. The Swedish archive, the feed and `/sv/` are untouched. Touches the price block: no. Booking CTA: no. Footer: the English home page's & Beyond footer link (href and "(in Swedish)" dropped); the Swedish archive footer unchanged.

## Baseline
`master` at 32a10a5 (#114): Test before commit exits 0; `bin/test-*.py` all green. No Jekyll in the planning container, so no baseline screenshots; the Builder takes the "before" shots of `/beyond/`, `/` and the English issue on a Jekyll build of `master` first.

## Estimate
size: S
risk: plain
files: 7
codex-rounds: 1
builder: codex-cli — every string and every edit is settled in the work order
codex-model: astra — host default, as in plans 029–035
model: light — Codex builds; the Builder thread posts the order, runs the Jekyll build, screenshots and the link check

## Files
- `beyond/en/index.html` — new English archive.
- `beyond/index.html` — front matter: `alt_url` only.
- `_layouts/beyond-base.html` — English branch of the `archive_home` header and footer.
- `_layouts/beyond-letter.html` — English back link.
- `_includes/latest-letter-cover.html` — English "All letters" URL.
- `index.html` — two hrefs and one footer text.
- `bin/test-beyond-en-archive.py` — new Proof test.
- `.team/**` — response file, papercuts (Builder only).

## Copy strings (old → new)
- New page `/beyond/en/`:
  - description: "& Beyond is Conny Wadbro's weekly letter on the borderland between technology and business: AI, governance and the work around it. Every Monday."
  - tag: "Weekly letter · Every Monday"
  - intro: "A weekly letter on the borderland between technology and business: what the week's studies and reports mean for a Nordic leadership team. Written by Conny Wadbro, Transformation & Beyond."
  - form label "Your email address", button "Subscribe", note "The letter is sent via Substack. You confirm your subscription there."
  - list line "{year} · week {week} · {d Month yyyy}"
  - empty state: "The first English issue is posted here once it is published."
- `index.html` footer: "& Beyond — weekly letter (in Swedish)" → "& Beyond — weekly letter".
- All other strings on the English archive's header and footer are copied from `index.html` as they stand.

## Steps (Builder thread)
1. Open issue `039: An English & Beyond archive`.
2. Post the work order below unchanged as one comment with the header lines the poller reads, `Branch: feat/039-beyond-english-archive`, `Model: astra`, then add the label `codex-cli`. Reminders at about 15 min and at the hour; fallback per `team/CODEX-CLI.md` [K6].
3. On `done`: Test before commit and every `bin/test-*.py` on the poller's head; a Jekyll build (`jekyll build` or the `github-pages` gem); screenshots before/after at 1440×900 and 390×844 of `/beyond/en/`, `/beyond/`, `/beyond/2026-48-anthropic-interviewed-58-companies/` and `/`; check in the built `_site` that `/beyond/en/index.html` lists #1 and that `/beyond/index.html` lists only the Swedish #1; link check. `@codex review`.
4. Response file with `built-by: codex-cli` in its Outcome and the run's Hinder line quoted.

## Work order
```
Goal: Add an English & Beyond archive at /beyond/en/ and point the English home page and English issues to it, leaving the Swedish archive and feed as they are.
May touch:
beyond/en/index.html
beyond/index.html
_layouts/beyond-base.html
_layouts/beyond-letter.html
_includes/latest-letter-cover.html
index.html
bin/test-beyond-en-archive.py
Steps:
1. beyond/index.html: in the front matter, add the line "alt_url: /beyond/en/" directly after the line "archive_home: true". Nothing else in the file changes.
2. New file beyond/en/index.html. Copy beyond/index.html and change exactly this:
   a. Front matter: keep "layout: beyond-base" and "archive_home: true"; add "lang: en" and "alt_url: /beyond/"; title stays "& Beyond"; description becomes "& Beyond is Conny Wadbro's weekly letter on the borderland between technology and business: AI, governance and the work around it. Every Monday."
   b. <p class="tag"> text: "Weekly letter · Every Monday".
   c. The hero-foot <p> text: "A weekly letter on the borderland between technology and business: what the week's studies and reports mean for a Nordic leadership team. Written by Conny Wadbro, Transformation &amp; Beyond."
   d. The form keeps its action, method, input type/name/required/autocomplete and aria-describedby. Ids become "signup-email-en" and "signup-note-en" (label for, input id, aria-describedby, note id). Label text "Your email address", button text "Subscribe", note text "The letter is sent via Substack. You confirm your subscription there."
   e. Delete the whole <p class="follow">…</p> block (the RSS feed holds Swedish issues only).
   f. The list filter becomes: {%- assign letters = site.beyond | where: "lang", "en" | sort: "date" | reverse %}
   g. The <span class="wk"> line becomes: <span class="wk">{{ l.year }} · week {{ l.week }} · <time datetime="{{ l.date | date: '%Y-%m-%d' }}">{{ l.date | date: "%-d %B %Y" }}</time></span>  and remove the line that assigns m (the Swedish month lookup).
   h. The empty state <p class="empty"> text: "The first English issue is posted here once it is published."
3. _layouts/beyond-base.html, the first {% if page.archive_home %} block in <body> (the <header class="top w">): wrap the existing header in {% else %} … {% endif %} under a new {% if en %} branch holding exactly:
<header class="top w">
  <a class="name" href="/">Transformation &amp; Beyond</a>
  <nav aria-label="Primary"><a href="/#praktiken">What we do</a><a href="/#arbetssatt">How we work</a><a class="keep" href="/#review">The review</a><a class="keep" href="/#grundaren">Who you get</a><a class="keep" href="/beyond/en/" aria-current="page">&amp; Beyond</a></nav>
</header>
   The Swedish header's bytes stay as they are.
4. _layouts/beyond-base.html, the {% if page.archive_home %} footer (<footer class="w">): the same way, a new {% if en %} branch holding exactly:
<footer class="w">
  <span>© {{ site.time | date: "%Y" }} Transformation &amp; Beyond AB</span>
  <span>reg. no 559411-1634 · Lomma, Sweden</span>
  <a href="https://www.dignami.com/en" target="_blank" rel="noopener">Assurance &amp; Platform → Dignami ↗</a>
  <a href="{{ page.alt_url | default: '/sv/' }}" hreflang="sv" lang="sv">På svenska</a>
</footer>
   and the existing Swedish footer unchanged under {% else %}.
5. _layouts/beyond-letter.html: in the <p class="back"> line, the English branch's href "{{ '/beyond/' | relative_url }}" becomes "{{ '/beyond/en/' | relative_url }}". The Swedish branch is unchanged.
6. _includes/latest-letter-cover.html: in the English assign line (the one that assigns all = "All letters"), also assign allurl = "/beyond/en/"; in the Swedish assign line also assign allurl = "/beyond/". In the <p class="lk"> the second link's href "{{ '/beyond/' | relative_url }}" becomes "{{ allurl | relative_url }}". Nothing else changes.
7. index.html: in <nav aria-label="Primary"> change only href="/beyond/" to href="/beyond/en/". In the footer, the line <a href="/beyond/">&amp; Beyond — weekly letter (in Swedish)</a> becomes <a href="/beyond/en/">&amp; Beyond — weekly letter</a>. Nothing else in the file changes.
8. New file bin/test-beyond-en-archive.py, python3 stdlib only, executable, prints one line per failure and exits 1, else prints "ok" and exits 0. It reads the source files (no Jekyll) and checks:
   a. beyond/en/index.html exists; its front matter has "layout: beyond-base", "archive_home: true", "lang: en", "alt_url: /beyond/"; it contains 'where: "lang", "en"', "Your email address", ">Subscribe<", 'action="https://beyondbrev.substack.com/subscribe"', 'method="get"', 'name="email"', "week {{ l.week }}", '"%-d %B %Y"'; it does not contain "l.lang != 'en'", "beyond_months", "vecka", "Prenumerera" or 'class="follow"'.
   b. beyond/index.html front matter has "alt_url: /beyond/en/" and the file still contains "l.lang != 'en'", "Din e-postadress" and 'class="follow"'.
   c. _layouts/beyond-base.html contains '<a class="keep" href="/beyond/en/" aria-current="page">' and still contains '<a class="keep" href="/beyond/" aria-current="page">' and 'aria-label="Huvudmeny"'; it contains "reg. no 559411-1634 · Lomma, Sweden" and "org.nr 559411-1634 · Lomma, Skåne".
   d. _layouts/beyond-letter.html contains "'/beyond/en/' | relative_url" and "Alla nummer av".
   e. _includes/latest-letter-cover.html contains "allurl | relative_url" and both '"/beyond/en/"' and '"/beyond/"'.
   f. index.html contains '<a class="keep" href="/beyond/en/">&amp; Beyond</a>' and '<a href="/beyond/en/">&amp; Beyond — weekly letter</a>', does not contain 'href="/beyond/"' or "(in Swedish)</a>", and still contains "75 000 SEK ex VAT", "contact@transformationbeyond.se" and "https://cal.com/conny-wadbro-impk9g/architecture-review".
   g. beyond/feed.xml still contains "l.lang != 'en'".
Proof: bin/test-beyond-en-archive.py — python3 bin/test-beyond-en-archive.py
Must not: commit or push; touch any file not under May touch; add dependencies; weaken a check to make it pass; change any CSS, the feed, sv/index.html, prenumerera/, 404.html, sitemap.xml, _config.yml, CNAME, the price, the Cal.com URL, the contact address or any founder claim; add scripts or fonts. If a step's anchor text is not found as written, stop and list it under Hinder.
```

## Tests
- `bin/test-beyond-en-archive.py` (Proof), Test before commit, the other `bin/test-*.py`.
- Builder: step 3 (Jekyll build, screenshots, link check, the built lists).

## Risks / watch out for
- `where: "lang", "en"` versus the Swedish `where_exp`: an issue without `lang` stays Swedish-only, as today.
- Header and footer duplication in the layout: the English branch is a copy of `index.html`'s; story 2 (the SV | EN switch on every page) will touch these same lines, so it waits for this to merge.
- `alt_url` on `/beyond/` adds a `hreflang="en"` alternate to the Swedish archive's head; that is the only change to the Swedish archive's output.

## Out of scope
- Header language switch, hamburger menu, English RSS, English Substack text.
