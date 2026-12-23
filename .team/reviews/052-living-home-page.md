---
id: 052
verdict: request-changes
---

# Review 052 — Levande startsida med case och krönika

PR: #151 · 2026-12-23 · round 2, code head ce6c0f2 (round 1: approve on 357ffd9)

**Not a merge request.** Conny's orders of 2026-12-23 forbid a merge before Conny approves this candidate. No Codex review has finished either (see below). The PR stays a draft.

N1 from round 1 is fixed: the importer refuses missing and invalid topics in both languages, for letters and columns. The two Must fixes are about what came with the fix.

## Must fix
- M1 `bin/test-home-editorial.py:88` — the fixtures have fixed dates, 2027-01-04 and 2027-01-05, and this PR makes the test part of the required check. As soon as `_beyond/` holds a real text dated after 2027-01-04, the fixture is no longer the newest and `pr-check` fails, on that PR and on every later one. Reproduced with real imports with valid topics: letters dated 2026-12-28 and 2027-01-04 pass, letters dated 2027-01-11 fail ("the newest letter is not in the letter surface"), columns dated 2027-01-10 fail ("the newest column is not the lead article"). Suggested fix: derive the fixture dates from the newest date in `_beyond/` (or put them as far ahead as `bin/test-import-beyond.py` does), and show that an import dated 2027-01-11 passes the build test.
- M2 `AGENTS.md:33` — this story is not a `Rulebook story.`, and any other PR that touches `AGENTS.md` gets a Must fix (`team/TEAM.md` § The rulebook; same ruling in review pr39). Conny's order names `pr-check`, not `AGENTS.md`. The new sentence is correct, but it belongs in a rulebook story. Fix: restore the line, take `AGENTS.md` out of the plan's file list, and name the needed update in the PR text. `README.md` already describes the tests.

## Should fix
- S1 `bin/import-beyond.py:226` — `--allow-draft --out <the repo>` writes a draft into `_beyond/` with exit 0, although the message on the next line says a draft is never written into the repo. The file gets no `published: false`, so it would be built and `pr-check` would not notice. The hole is older than this PR, but Conny's order for this fix says never to publish drafts. Suggested fix: refuse `--allow-draft` when `--out` resolves to the site itself, with a case in `bin/test-import-beyond.py`.

## Nits
- N1 (round 1, the importer writes no `topics:`) — fixed in 3741a6d.
- N2 `_includes/beyond-topics.html` — the chosen topic is shown by colour only through `:target`; a screen reader hears no state. The list itself is filtered correctly for it. Script would be needed to do more.
- N3 `_includes/latest-letter-cover.html` — the cover holds the same title and lead as the text beside it, so both are read twice. `illustration:` in the column replaces it once Conny has an approved picture.
- N4 `sv/index.html`, case 1 — "Arbetet gick ut på att gå från" repeats the verb. A wording point for Conny, who approves the text.
- N5 `bin/import-beyond.py:300` — topics are reused from whatever page `alt_url:` names, also one in the same language or about another text. An English letter pointing at English #1 got its topics without a word. The build test in `pr-check` then stops it ("does not link back"), so nothing wrong is published. A check that the page has the other language would say it at once.
- N6 `.github/workflows/pr-check.yml:29` — `ruby/setup-ruby@v1` is a third-party action on a moving tag in the required check. The job has `contents: read` only.
- N7 `.team/PAPERCUTS.md` — `pr-check` failed on 3741a6d because Jekyll read the gems in `vendor/`. AGENTS.md § Papercuts asks for a line about it.

## Evidence
| Acceptance criterion | Shown by (test, command + output, screenshot) | Result |
|---|---|---|
| Import requires valid topics, both languages, letter and column; clear message; nothing written | `bin/test-import-beyond.py` with a Jekyll build: ok. Own inputs refused: wrong case, trailing space, mapping, number, null, nested, `alt_url:` to a page that does not exist. Nine changed versions (the old importer, a guessed topic, unknown keys let through, conflicts ignored, `published: false` ignored, status ignored, topics not written, wrong language, broken archive classes): the test fails on each | met |
| A text added by hand without topics is stopped too | `topics:` removed from #4 in a copy: `bin/test-home-editorial.py` exit 1, names the file | met |
| `pr-check` tests the import and the pages | Job log on ce6c0f2: both scripts ran with the Jekyll build and printed ok. The check breaks with the first text dated after 2027-01-04 | **not met → M1** |
| Existing data, feed, links, metadata, both languages and design unchanged by the fix | Jekyll builds of 6df40b5 and ce6c0f2 compared with `diff -r`: no difference in any file. The rows below, measured in round 1, therefore still hold | met |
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
| Required check | `pr-check` success on ce6c0f2 (failed on 3741a6d). HTML check exit 0. All `bin/test-*.py` exit 0. The head contains `origin/master` (2fa77c5) | met |

## Codex findings
- None to rule on. The one `@codex review` on 357ffd9 failed and Codex answered that the usage limit is reached. § Judge 5 (c) does not hold and § Human approval applies: the PR waits. The PR 150 exception does not cover this PR. The plan attack asked for in the same comment has not run either. The state is the same in round 2: no Codex review of ce6c0f2 exists.

## What I checked
- tests run, round 2: the HTML check, all `bin/test-*.py`, the two Jekyll tests with github-pages 233 from the lock file, builds of 6df40b5 and ce6c0f2.
- tried to break: the importer and its test as in the table, imports dated 2026-12-28 to 2027-01-11, a draft written with `--out`, a wrong `alt_url:`.
- real source: the one file in ai-insikter with status `publicerad` (`2026-V48-publicering-B.md`) is refused, not only for topics: it has no `publiceras:` date and no `# Substack / LinkedIn-artikel` section. No published letter can go through the importer today. Letters are added by hand, and there the build test in `pr-check` guards the topics. The Builder says the same in the response file.
- scope vs story: the importer, its test and `pr-check` follow Conny's order. `AGENTS.md` does not (M2). `.github/workflows/pr-check.yml` is a Human-merge path, so round 1's line that none is touched no longer holds. The PR already waits for Conny.
- round 2 did not repeat: screenshots, external links and contrast, since the built site is identical to the one measured in round 1.
- not checked: production after deploy, browsers other than Chromium, a screen reader, external links in older letters (unchanged by this PR).
- for the merge step: once this PR is marked ready, `Auto-merge: agreed` can merge it by itself when the Judge approves and a clean Codex review is in place. Marking it ready must therefore wait for Conny's yes.

## Papercuts
- 2026-12-23 | reviewer | Codex review of the head failed on the usage limit, second story in a row | reviewed the whole diff without it and recorded the state | open
- 2026-12-23 | reviewer | substack.com, cal.com and dignami.com were blocked in the cloud environment | Conny allowed the three hosts | open

— Judge (Claude) on behalf of Conny Wadbro
