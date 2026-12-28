# transformationbeyond.se

Static one-pager for Transformation & Beyond AB (Commercial OS Tier 1, Item 1).
Source comp: dignify-rebuild/design-comps/tb-onepager-concept-v5-en.html (v5, 2026-07-06),
promoted 2026-07-19: band images + OG on R2 (brand/tb/), Architecture Review offer block,
booking CTA (mailto now; set CALCOM_URL in index.html when the Cal.com account exists),
viewport + OG + schema.org added; proof metrics verified truthful.

Hosting: GitHub Pages — DEPLOYED 2026-07-19 (repo conwad-lab/tb-site, branch master,
build green, custom domain transformationbeyond.se configured on the GitHub side,
content verified served at the Pages edge: 27,374-byte HTML, favicon 200, sample-PDF
link present). NOTE: the conwad-lab account carries a stale user-level Pages custom
domain (mondmodel.com), so github.io project URLs redirect account-wide — harmless
for this repo (its own custom domain overrides), but worth cleaning up separately.

Operator gate G1 — registrar side only (the GitHub side is done):
  1. Buy transformationbeyond.se; DNS: A records @ -> 185.199.108.153 / 185.199.109.153 / 185.199.110.153 / 185.199.111.153, CNAME www -> conwad-lab.github.io
  2. Wait for the cert to issue, then tick "Enforce HTTPS" in the repo's Pages settings
  3. Same session: email routing for contact@transformationbeyond.se (the booking CTA mailto)
  4. G2: set CALCOM_URL in index.html when the Cal.com account exists

## & Beyond (the weekly letter, story 016)

Letters live in `_beyond/` (one Markdown file per issue) and are built by the Jekyll that GitHub Pages runs:
`/beyond/` (archive), `/beyond/<year>-v<week>/` (one letter) and `/beyond/feed.xml` (Atom). `index.html` has
empty front matter, so Jekyll fills in its includes.

Every page has the same frame (story 064): `_includes/site-head.html` (fonts, icons, `site.css`), `site-header.html`
(name, menu, language switch) and `site-footer.html`. Colours, fonts and the frame are styled only in `assets/site.css`;
`archive.css` (overviews) and `beyond.css` (text pages, 404) hold the rest. Change the menu or footer in the includes.
`/prenumerera/` is a redirect without a frame.

Add a letter only after Conny has published it and set `status: publicerad` in conwad-lab/ai-insikter:

    python3 bin/import-beyond.py ../ai-insikter/veckor/2026-V44-publicering.md

Columns have `kind: sunday-column`. `/sv/artiklar/` and `/insights/` list the columns, `/beyond/` and `/beyond/en/`
list only the weekly letters, newest first. The number at the end of a title (` #4`) is shown in its own column. The
newest column leads the home page in its language, and the newest letter is the smaller surface below it. All of it is
picked at build time; every text keeps its `/beyond/<name>/` address, and the feed holds both kinds. Every text needs
`topics:` with keys from `_data/beyond_topics.yml`. `illustration:` in a column is its picture on the home page and
the articles page. Without it the column shows its motif, if `_includes/column-art.html` has one, and otherwise no
picture; its cover is never shown there. A weekly letter's title must end with its number. A text with
`published: false` is not built; a future date does not hold it back (`future: true`).
Tests, both also in `pr-check`: `JEKYLL="bundle exec jekyll" JEKYLL_DIR=.github/pages python3 bin/test-home-editorial.py`
and the same with `bin/test-import-beyond.py`.
`node bin/test-browser.js` with the same variables follows every topic link and tries the mobile menu with a keyboard in
Chromium. It needs Playwright and is not in `pr-check`: run it after a change to the menu, the topic links or the lists.

The importer reads `topics:` from the letter's front matter and stops if there is none, if a key is unknown, or if the
site already has other topics for the same text. It never guesses. `lang: en`, `kind: sunday-column` and `alt_url:` are
described at the top of the script.

The script (Python 3 with PyYAML) copies the article section and its images, and refuses drafts, malformed front matter, missing or unsupported images, a missing source list
and internal material. Merging the PR publishes the letter. Local build (Pages versions):
`export BUNDLE_GEMFILE=$PWD/.github/pages/Gemfile; bundle install`, then
`LC_ALL=C.UTF-8 PAGES_REPO_NWO=conwad-lab/tb-site bundle exec jekyll build`.
