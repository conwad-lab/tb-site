---
id: 052
verdict: approve
---

# Review 052 — Levande startsida med case och krönika

PR: #151 · 2026-12-23 · round 3, code head 28a41dc (round 1: approve on 357ffd9, round 2: request-changes on ce6c0f2)

**Not a merge request.** Conny's orders of 2026-12-23 forbid a merge before Conny approves this candidate. No Codex review has finished either (see below). The PR stays a draft.

## Must fix
- none open
- Round 2 M1 (fixed fixture dates in the required check) — fixed in 28a41dc: the fixtures follow the newest text in `_beyond/`.
- Round 2 M2 (`AGENTS.md` changed outside a rulebook story) — fixed: the file is identical to master's, and the PR text names the update that a rulebook story must make.

## Should fix
- none open
- Round 2 S1 (`--allow-draft --out <the repo>` wrote a draft into the site) — fixed: refused for the site, a folder in it and another clone, with tests.

## Nits
- N1, N5, N6, N7 — fixed (topics in the importer, `alt_url:` in the same language, the pinned action, the papercut).
- N2 `_includes/beyond-topics.html` — the chosen topic is shown by colour only through `:target`; a screen reader hears no state. The list itself is filtered correctly for it. Script would be needed to do more.
- N3 `_includes/latest-letter-cover.html` — the cover holds the same title and lead as the text beside it, so both are read twice. `illustration:` in the column replaces it once Conny has an approved picture.
- N4 `sv/index.html`, case 1 — "Arbetet gick ut på att gå från" repeats the verb. A wording point for Conny, who approves the text.

## Evidence
| Acceptance criterion | Shown by (test, command + output, screenshot) | Result |
|---|---|---|
| Import requires valid topics, both languages, letter and column; clear message; nothing written | `bin/test-import-beyond.py` with a Jekyll build: ok. Own inputs refused: wrong case, trailing space, mapping, number, null, nested, `alt_url:` to a page that does not exist. Nine changed versions (the old importer, a guessed topic, unknown keys let through, conflicts ignored, `published: false` ignored, status ignored, topics not written, wrong language, broken archive classes): the test fails on each | met |
| A text added by hand without topics is stopped too | `topics:` removed from #4 in a copy: `bin/test-home-editorial.py` exit 1, names the file | met |
| `pr-check` tests the import and the pages | Job log on 28a41dc: both scripts ran with the Jekyll build and printed ok. Imports in both languages dated 2026-12-28, 2027-01-11 and 2031-06-02 (letters) and 2027-01-10 (columns) pass the build test; on ce6c0f2 the two January dates failed. A leaked draft still fails it | met |
| A draft never enters the repo through the importer | `--allow-draft --out` at the site and at `_beyond/`: exit 1, no file changed. With the new guard removed, `bin/test-import-beyond.py` fails | met |
| Existing data, feed, links, metadata, both languages and design unchanged by the fix | Jekyll builds of 6df40b5, ce6c0f2 and 28a41dc compared with `diff -r`: no difference except the build time in the feed. The rows below, measured in round 1, therefore still hold | met |
| Experience before methods, menus too | Order in both built pages: praktiken, grundaren, arbetssatt, review. Same order in the menus of the home pages and the archives; all five links visible in the opened mobile menu at 390 | met |
| Three cases, no company names, figures or promised results | Read both languages against Conny's message of 2026-12-23. The added clause on price and promises matches the published column ("redan före offerten" / "before the quote went out"). "Huvuddelen" / "most of", and nothing about adapting everything | met |
| Newest column is the lead article; no empty frame without a picture | Built page shows the 20 December column with lead, link, author, date and cover. Substack's archive lists no newer column. Fixture build: a newer column without a picture takes over with `no-art` and no image element | met |
| Newest letter is a separate, smaller surface | #4 (21 December) in its own band under the column, both languages | met |
| Topic entries, each text once, no new pages | Clicked every topic in both archives at both widths: sv 5/2/3/3 and en 6/2/4/3 rows for all/commercial/AI/governance. Only the two column pages are new in the build | met |
| Built from `_beyond/`; `published: false` shows nowhere | `bin/test-home-editorial.py` with a github-pages 232 build: ok. With `unpublished: true` forced into the config the same test fails, so it does detect a leaked draft | met |
| Unchanged parts | Build of master against the head: letter bodies identical in all nine texts; `CNAME`, `_config.yml`, `/prenumerera/` and 404 identical; the feed gains one entry and the sitemap two addresses, none lost; Cal.com URL and contact address unchanged. Old anchors end in view at both sizes on both pages, measured after scrolling stopped | met |
| Metadata | Author, date, canonical, hreflang to itself, the other language and x-default, and parsed Article data on the letter pages; reciprocity checked by the build test | met |
| No horizontal scroll; internal links | `scrollWidth` equals the viewport at 1440 and 390 on seven pages, and at 320; home pages also at 768, 861 and 1024. No broken image and no page error. Internal links and anchors resolve in the build test | met |
| New excerpts are published text | Every excerpt paragraph, title, lead and date compared with the two Substack pages: identical | met |
| External links | 200: both new Substack links, the Cal.com booking page, `www.dignami.com/en` | met |
| Contrast (WCAG AA) | Lowest computed value in the new parts: 4.98 (topic link on a letter page), 5.94 (date line) | met |
| No merge before Conny's approval | PR is a draft; no `agent-team-merge` line posted; not marked ready | holds |
| Required check | `pr-check` success on 28a41dc. HTML check exit 0. All `bin/test-*.py` exit 0. The head contains `origin/master` (2fa77c5) | met |

## Codex findings
- None to rule on. The one `@codex review` on 357ffd9 failed and Codex answered that the usage limit is reached. § Judge 5 (c) does not hold and § Human approval applies: the PR waits. The PR 150 exception does not cover this PR. The plan attack asked for in the same comment has not run either. The state is the same in round 3: no Codex review of 28a41dc exists.

## What I checked
- tests run, rounds 2 and 3: the HTML check, all `bin/test-*.py`, the two Jekyll tests with github-pages 233 from the lock file, builds of 6df40b5, ce6c0f2 and 28a41dc.
- tried to break: the importer and its test as in the table, imports with later dates, a draft written with `--out`, a wrong `alt_url:`. The nine changed versions in the table ran on ce6c0f2.
- real source: the one file in ai-insikter with status `publicerad` (`2026-V48-publicering-B.md`) is refused, not only for topics: it has no `publiceras:` date and no `# Substack / LinkedIn-artikel` section. No published letter can go through the importer today. Letters are added by hand, and there the build test in `pr-check` guards the topics. The Builder says the same in the response file.
- scope vs story: the importer, its test and `pr-check` follow Conny's order. No rulebook file is changed. `.github/workflows/pr-check.yml` is a Human-merge path, so round 1's line that none is touched no longer holds. The PR already waits for Conny.
- rounds 2 and 3 did not repeat: screenshots, external links and contrast, since the built site is identical to the one measured in round 1.
- not checked: production after deploy, browsers other than Chromium, a screen reader, external links in older letters (unchanged by this PR).
- for the merge step: once this PR is marked ready, `Auto-merge: agreed` can merge it by itself when the Judge approves and a clean Codex review is in place. Marking it ready must therefore wait for Conny's yes.

## Papercuts
- 2026-12-23 | reviewer | Codex review of the head failed on the usage limit, second story in a row | reviewed the whole diff without it and recorded the state | open
- 2026-12-23 | reviewer | substack.com, cal.com and dignami.com were blocked in the cloud environment | Conny allowed the three hosts | open

— Judge (Claude) on behalf of Conny Wadbro
