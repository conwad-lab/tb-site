# Response 052 — Levande startsida med case och krönika

## Tone and difference pass — 2026-12-23
| Conny's brief | On the page | Why |
|---|---|---|
| återkommande intäkter | "Erbjudandena byggdes för återkommande intäkter" | Describes the work. No result is claimed, since none is documented here. |
| tydligt leveransansvar | "med ett tydligt ansvar för leveransen" | Plain Swedish |
| CCO/säljchefsansvar | "Som CCO och säljchef ledde jag förändringen" | A verb instead of an abstract noun |
| tidigare samverkan sälj, leverans och avtal | "Sälj, leverans och avtal kom samman tidigare, medan pris och löften fortfarande gick att ändra" | Says what the timing was for, as in the published column |
| standardisera huvuddelen | "standardiserade vi huvuddelen" | Not everything standard, and nothing about adapting everything |
| kunden själv äger möjlighet att förändra | "så att kunden själv äger möjligheten att förändra" | Kept |

Removed: "a security offering that was changed so the customer kept control of its environment and data". Case 3 replaces it. No numbers, no company names, no adjectives of praise. The English is written as English, not word by word.

## Codex round 1
- Requested when the PR opened, on 357ffd9. Not run: Codex answered that the usage limit for code reviews was reached. No exception is approved for this PR, so a finished Codex review is still needed.

## Judge round 1 — 2026-12-23
- N1 (`bin/import-beyond.py` writes no `topics:`) — fixed in the commit that adds this line, on Conny's order the same day ("rätta importen först"). The importer takes topics from the letter's front matter, or reuses those already given to the same text on the site (an earlier import, or the other language through `alt_url:`). None, an unknown key, or two different sets stop the import with a message, and nothing is written. It never guesses.
- It could only write Swedish letters. It now also reads `lang:` (or `språk:`) and `kind: sunday-column`, so a column or an English letter gets its own address and lands in the right list.
- `published: false` in the source is refused, besides every status other than `publicerad`.
- `bin/test-import-beyond.py` (new) runs the real script on a copy of the site: letter and column in both languages, missing, empty and invalid topics, drafts. With a Jekyll build it then reads the home pages, archives, feed, sitemap and pages. It fails against the old importer.
- `pr-check` runs that test and `bin/test-home-editorial.py`, both with the Jekyll build from `.github/pages/`. The job name is unchanged, since the ruleset requires it.
- Site output: a build before and after this commit is identical, apart from the build time in the feed.
- N2, N3, N4 — not changed. N4 is a wording choice for Conny.
- Not verified: an import of a real published letter. The published sources in ai-insikter since #1 have another layout (no `# Substack / LinkedIn-artikel` section), and the importer refuses them, as before. The V44 draft is refused for both its status and its missing topics.

## Judge round 2 — 2026-12-23 (on ce6c0f2)
- M1 (fixture dates 2027-01-04 and 2027-01-05 stop being newest) — fixed in the commit that adds this line: the fixtures are dated 7 and 8 days after the newest text in `_beyond/`. Shown with real imports of a letter dated 2027-01-11 and a column dated 2027-01-10 in a copy of the site: the build test passes there, and the old version of the test fails on the same copy.
- M2 (`AGENTS.md` changed outside a rulebook story) — fixed: the line is restored to master's, and the file is out of the plan's list. The needed update is named in the PR text.
- S1 (`--allow-draft --out <the repo>` wrote a draft into `_beyond/`) — fixed: refused for the site itself, a folder in it, and any other clone. Tested, with a scratch folder still allowed.
- N5 (`alt_url:` to a page in the same language) — fixed: refused at once, tested. A page about another text in the right language is still not detected by the importer; the build test stops it.
- N6 (`ruby/setup-ruby` on a moving tag) — fixed: pinned to a commit.
- N7 (papercut) — added.
- N2, N3, N4 — unchanged, see round 1.

## Outcome
built-by: claude
model: claude-opus-5-6
parts: none
missed: the newest published column was missing from the site
