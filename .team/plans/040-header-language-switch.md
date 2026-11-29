---
id: 040
verdict: plan
---

# Plan 040 — A language switch in the header

Story: `.team/backlog/040-header-language-switch.md`

## Approach
One markup pattern, "SV | EN", goes into every header: two links and a hidden bar, the current language's link pointing to the page itself with `aria-current="page"`, the other to its counterpart. On the two home pages it is static HTML after the `<nav>` in `.top`. In `_layouts/beyond-base.html` it is Liquid: the archives use their `alt_url` (set by 039), the issue pages use `alt_url` or fall back to the other archive, and on the issue pages it replaces today's single "In English" / "På svenska" link in `nav-r`. Styles are new rules only: `site.css` for `.top` (home pages and archives load it), `beyond.css` for `nav-r` (issue pages). The Judge's nits on 039 are two small edits in the same layout: the Atom alternate wrapped in `{% unless en %}`, and whitespace control on the six inner `{% if en %}` / `{% else %}` / `{% endif %}` lines. Touches the price block: no. Booking CTA: no. Footer: no.

## Baseline
`master` at bd9d680 (#117): Test before commit exits 0; `bin/test-*.py` green; `/beyond/en/` live with `lang="en"` (fetched 2026-11-29). No Jekyll in the planning container; the Builder takes "before" header shots on a Jekyll build of `master`.

## Estimate
size: S
risk: plain
files: 7
codex-rounds: 1
builder: codex-cli — markup, Liquid and CSS are settled in the work order
codex-model: astra — host default, as in plans 029–039
model: light — Codex builds; the Builder thread runs the Jekyll build, screenshots and the link check

## Files
- `index.html`, `sv/index.html` — the switch after `</nav>` in `.top`.
- `_layouts/beyond-base.html` — the switch in both archive headers and the issue header; Atom alternate on Swedish pages only; whitespace control.
- `assets/site.css`, `assets/beyond.css` — new rules for `.lang-switch`.
- `bin/test-lang-switch.py` — new Proof test.
- `.team/**` — response file, papercuts (Builder only).

## Copy strings (old → new)
- New in every header: "SV", "|" (`aria-hidden`), "EN"; accessible names via `aria-label` "Svenska" and "English" (they contain the visible text, WCAG 2.5.3).
- Issue pages' header: "In English" / "På svenska" → the switch.

## Steps (Builder thread)
1. Open issue `040: A language switch in the header`.
2. Post the work order below unchanged as one comment with the header lines the poller reads, `Branch: feat/040-header-language-switch`, `Model: astra`, then the label `codex-cli`. Reminders at about 15 min and at the hour; fallback per `team/CODEX-CLI.md` [K6].
3. On `done`: Test before commit and every `bin/test-*.py` on the poller's head; Jekyll build; screenshots of the header at 1440×900 and 390×844 on `/`, `/sv/`, `/beyond/`, `/beyond/en/`, `/beyond/2026-48-anthropic-interviewed-58-companies/`, `/beyond/2026-48-anthropic-intervjuade-58-bolag/`; in `_site`, every switch link resolves to an existing page, `/beyond/index.html` has no `\n\n\n` run and differs from master's build only in the header switch, and `/beyond/en/index.html` has no `application/atom+xml`. Link check. `@codex review`.
4. Response file with `built-by: codex-cli` and the run's Hinder line quoted.

## Work order
```
Goal: Put an "SV | EN" language switch in the header of the home pages, the & Beyond archives and the issue pages, linking to the same page in the other language, and fix two whitespace/feed nits in the & Beyond layout.
May touch:
index.html
sv/index.html
_layouts/beyond-base.html
assets/site.css
assets/beyond.css
bin/test-lang-switch.py
Steps:
1. index.html: directly after the first "</nav>" (inside <header class="top w">), insert on its own line:
  <p class="lang-switch"><a href="/sv/" hreflang="sv" lang="sv" aria-label="Svenska">SV</a><span aria-hidden="true">|</span><a href="/" hreflang="en" lang="en" aria-label="English" aria-current="page">EN</a></p>
2. sv/index.html: directly after the first "</nav>" (inside <header class="top w">), insert on its own line:
  <p class="lang-switch"><a href="/sv/" hreflang="sv" lang="sv" aria-label="Svenska" aria-current="page">SV</a><span aria-hidden="true">|</span><a href="/" hreflang="en" lang="en" aria-label="English">EN</a></p>
3. _layouts/beyond-base.html: directly before the first line "{% if page.archive_home %}" after "<body>", insert these two lines:
{%- if en -%}{%- assign sv_url = page.alt_url | default: '/beyond/' -%}{%- assign en_url = page.url -%}{%- else -%}{%- assign sv_url = page.url -%}{%- assign en_url = page.alt_url | default: '/beyond/en/' -%}{%- endif -%}
{%- capture lang_switch -%}<p class="lang-switch"><a href="{{ sv_url | relative_url }}" hreflang="sv" lang="sv" aria-label="Svenska"{% unless en %} aria-current="page"{% endunless %}>SV</a><span aria-hidden="true">|</span><a href="{{ en_url | relative_url }}" hreflang="en" lang="en" aria-label="English"{% if en %} aria-current="page"{% endif %}>EN</a></p>{%- endcapture -%}
4. _layouts/beyond-base.html, archive headers: in both <header class="top w"> blocks, directly after the "</nav>" insert the line "  {{ lang_switch }}".
5. _layouts/beyond-base.html, issue header: replace the whole line that starts with "      {%- if page.alt_url %}<a href=\"{{ page.alt_url | relative_url }}\"" (the "In English" / "På svenska" link inside <nav class="nav-r">) with the line "      {{ lang_switch }}".
6. _layouts/beyond-base.html, head: wrap the line starting '<link rel="alternate" type="application/atom+xml"' as "{%- unless en %}" on the line before and "{%- endunless %}" on the line after.
7. _layouts/beyond-base.html, whitespace: the two lines that are exactly "{% if en %}" become "{%- if en %}". In each of those two blocks, the first line after it that is exactly "{% else %}" becomes "{%- else %}" and the first line after that which is exactly "{% endif %}" becomes "{%- endif %}". No other line changes.
8. assets/site.css: directly after the line starting ".top nav a:hover{", add:
.lang-switch{display:flex;gap:8px;align-items:center;margin:0;font-size:14px;font-weight:500}
.lang-switch a{text-decoration:none;border-bottom:2px solid transparent;padding-bottom:2px}
.lang-switch a:hover,.lang-switch a[aria-current="page"]{border-color:var(--red)}
.lang-switch a[aria-current="page"]{font-weight:700}
9. assets/beyond.css: directly after the line starting ".nav-r a:hover{", add:
.nav-r .lang-switch{display:flex;gap:8px;align-items:center;margin:0}
.nav-r .lang-switch a[aria-current="page"]{font-weight:700;border-color:var(--red)}
10. New file bin/test-lang-switch.py, python3 stdlib only, executable, one line per failure and exit 1, else "ok" and exit 0. Checks on the source files:
   a. index.html contains the exact line from step 1 after "</nav>" and before "</header>", and still contains '<a href="/sv/" hreflang="sv" lang="sv">På svenska</a>' in the footer.
   b. sv/index.html contains the exact line from step 2 after "</nav>" and before "</header>", and still contains its footer link with hreflang="en".
   c. _layouts/beyond-base.html contains "capture lang_switch", "default: '/beyond/'", "default: '/beyond/en/'", exactly three occurrences of "{{ lang_switch }}", no "In English{% else %}" or ">På svenska{% else %}" text in the header (the footers' "På svenska"/"In English" links stay), "{%- unless en %}" on the line before the atom+xml link, and no line that is exactly "{% if en %}".
   d. assets/site.css contains ".lang-switch{" and 'a[aria-current="page"]'; assets/beyond.css contains ".nav-r .lang-switch{".
   e. index.html still contains "75 000 SEK ex VAT", "contact@transformationbeyond.se" and "https://cal.com/conny-wadbro-impk9g/architecture-review".
Proof: bin/test-lang-switch.py — python3 bin/test-lang-switch.py
Must not: commit or push; touch any file not under May touch; add dependencies; weaken a check to make it pass; change the footers, the price, the Cal.com URL, the contact address, any founder claim, prenumerera/, 404.html, _config.yml or CNAME; add scripts or fonts. If an anchor line is not found as written, stop and list it under Hinder.
```

## Tests
- `bin/test-lang-switch.py` (Proof), Test before commit, the other `bin/test-*.py` (039's `bin/test-beyond-en-archive.py` checks lines this order touches; it must stay green, and if one of its checks pins the removed "In English" link the Builder reports it rather than loosening it).
- Builder: step 3 (Jekyll build, screenshots, link check, the `_site` checks).

## Risks / watch out for
- `.top` gets a third flex child; at ≤ 860 px it wraps with the menu until story 041 adds the menu button. The 390 px shots show it.
- `page.url` on an issue is its permalink; on the archives `/beyond/` and `/beyond/en/`. `relative_url` keeps them root-relative.
- Whitespace control with `{%-` only trims to the left; the Builder compares the built `/beyond/` with master's.

## Out of scope
- Mobile menu (041), `/prenumerera/`, `404.html`, footers.
