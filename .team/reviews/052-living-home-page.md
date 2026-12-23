---
id: 052
verdict: approve
---

# Review 052 — Levande startsida med case och krönika

PR: #151 · 2026-12-23 · code head 357ffd9

**Not a merge request.** Conny's order of 2026-12-23 and the ORDER row forbid a merge before Conny approves this candidate. No Codex review has finished either (see below). The PR stays a draft.

## Must fix
- none

## Should fix
- none

## Nits
- N1 `bin/import-beyond.py:281` — the importer writes no `topics:`. A letter imported with it is on the home page and under Alla/All, but in no topic, until someone adds the line. README says every text needs it and `bin/test-home-editorial.py` fails without it, but `pr-check` does not run that test. The recent letters were not added with the importer, so nothing is wrong today.
- N2 `_includes/beyond-topics.html` — the chosen topic is shown by colour only through `:target`; a screen reader hears no state. The list itself is filtered correctly for it. Script would be needed to do more.
- N3 `_includes/latest-letter-cover.html` — the cover holds the same title and lead as the text beside it, so both are read twice. `illustration:` in the column replaces it once Conny has an approved picture.
- N4 `sv/index.html`, case 1 — "Arbetet gick ut på att gå från" repeats the verb. A wording point for Conny, who approves the text.

## Evidence
| Acceptance criterion | Shown by (test, command + output, screenshot) | Result |
|---|---|---|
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
| Required check | `pr-check` success on 357ffd9. Test before commit exit 0. All `bin/test-*.py` exit 0. The head contains `origin/master` (2fa77c5) | met |

## Codex findings
- None to rule on. The one `@codex review` on 357ffd9 failed and Codex answered that the usage limit is reached. § Judge 5 (c) does not hold and § Human approval applies: the PR waits. The PR 150 exception does not cover this PR. The plan attack asked for in the same comment has not run either. The Builder has one retry left under § Builder 3.

## What I checked
- tests run: Test before commit, all `bin/test-*.py`, the fixture build, Jekyll builds of master and the head, Chromium at 1440×900 and 390×844 with full-page screenshots after scrolling to the bottom.
- tried to break: four mutations of the build test's inputs (oldest instead of newest, unknown topic key, unpublished texts built, hreflang without itself); all caught.
- scope vs story: the diff stays inside the plan's file list. Story and plan in the same PR instead of a board PR is explained and follows from Conny's order. No rulebook file and no Human-merge path is touched; the founder claims are a human-merge matter through Conny's approval.
- not checked: production after deploy, browsers other than Chromium, a screen reader, external links in older letters (unchanged by this PR).
- for the merge step: once this PR is marked ready, `Auto-merge: agreed` can merge it by itself when a clean Codex review is in place. Marking it ready must therefore wait for Conny's yes.

## Papercuts
- 2026-12-23 | reviewer | Codex review of the head failed on the usage limit, second story in a row | reviewed the whole diff without it and recorded the state | open
- 2026-12-23 | reviewer | substack.com, cal.com and dignami.com were blocked in the cloud environment | Conny allowed the three hosts | open

— Judge (Claude) on behalf of Conny Wadbro
