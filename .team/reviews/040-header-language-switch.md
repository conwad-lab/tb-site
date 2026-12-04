---
id: 040
verdict: approve
---

# Review 040 — A language switch in the header

PR: #120 · 2026-11-29 · code head 3e6a763, response file abcf21d; branch holds master 898a517

Merge route: `merge: auto`. No Human-merge path touched: `index.html` and `sv/index.html` gain one header line each; price, Cal.com URL, contact address, founder claims, footers, `CNAME` and `_config.yml` unchanged (the Proof pins the first three; the built footers are byte-identical). The Judge merges on its word (CLOUD.md § Judge 5, J9).

## Must fix
- none

## Should fix
- none

## Nits
- N1 Builder note on plan step 3: two `\n\n\n` runs remain in the built `/beyond/` (`</header>…<main>`, `</main>…<footer>`), from the outer `{% if page.archive_home %}` blocks that predate 039. I accept the Builder's reading: the story's criterion is 039's blank lines, which are gone (master's build has more runs than this one), and the work order allowed no other line. Whitespace only.
- N2 `_layouts/beyond-base.html:70` — on an English issue page the `nav-r` link "& Beyond" still goes to the Swedish archive `/beyond/`. Pre-existing and outside 040; worth a line in 041, which reworks these headers.
- N3 `.lang-switch` links are about 25 px tall and roughly 20 px wide with an 8 px gap; WCAG 2.5.8 (AA, 24×24 or spacing) is met by the spacing exception, but 041's menu is the place to give them a larger target on phones.

## Evidence
| Acceptance criterion | Shown by | Result |
|---|---|---|
| `/` and `/sv/`: switch after `<nav>` in `.top`; `/` EN current, SV → `/sv/`; `/sv/` SV current, EN → `/` | Built HTML of both pages; Playwright at 390: `/` EN weight 700, SV 500 → `/sv/`; `/sv/` the reverse | pass |
| Archive headers: `/beyond/en/` SV → `/beyond/`, `/beyond/` EN → `/beyond/en/`, current marked | Built HTML: `/beyond/` SV `aria-current`, EN → `/beyond/en/`; `/beyond/en/` EN `aria-current`, SV → `/beyond/` | pass |
| Issue header: "In English"/"På svenska" replaced; other language → `alt_url` or the other archive | Built English #1: SV → `/beyond/2026-48-anthropic-intervjuade-58-bolag/`; Swedish #1: EN → `/beyond/2026-48-anthropic-interviewed-58-companies/`; old link gone; fallback `default:` values read in the Liquid | pass |
| CSS: new rules only; current bold with red underline; AA unchanged | Diff: 4 added lines in `site.css`, 2 in `beyond.css`, none changed. Computed: text `#F8F6F1` on `#0C2233` on every page (same as the header's nav, well above 4.5:1); current 700 with red border; screenshots at 1440 and 390 | pass |
| Judge N1 on 039: Atom alternate only on Swedish pages | Built pages: `atom+xml` count 1 on `/beyond/` and the Swedish issue, 0 on `/beyond/en/`, the English issue and the home pages | pass |
| Judge N2 on 039: no blank-line runs from `{% if en %}` in built `/beyond/` | Diff of master's and this build of `/beyond/`: the switch line added, seven blank lines removed, nothing else; two older runs remain (N1) | pass |
| `bin/test-lang-switch.py` green; Test before commit and other tests green | `check_html.py` exit 0; all seven `bin/test-*.py` exit 0; `pr-check` success on abcf21d | pass |
| Screenshots of the header on six pages at both widths; link check on every switch link | Builder's evidence branch `evidence/040-screenshots`; my own Playwright header shots of all six pages at 1440×900 and 390×844 (switch visible, wraps under the menu at 390 as the plan foresaw, no horizontal scroll); every internal link on the six pages returns 200 | pass |
| Footers, price, Cal.com URL, contact address, founder claims, CNAME unchanged; no new script or font | `diff -rq` of the two builds: only the six pages, two CSS files and the feed's `<updated>` differ; footers identical; no `<script>` or font link added | pass |

## Codex findings
- Codex review on 3e6a763 (the last commit outside `.team/reviews/**`): "Didn't find any major issues." Summary state shows abcf21d completed with no findings. Nothing to rule on.

## What I checked
- tests run: `check_html.py`, the seven `bin/test-*.py`, Jekyll 4.4.1 builds of this head and master 898a517 compared file by file, Playwright at both widths (computed colour, weight, overflow, internal links).
- tried to break: an issue without `alt_url` (Liquid falls back to the other archive); `page.url` on the archives and issues resolves root-relative; `/prenumerera/` and `404.html` builds unchanged; `{%-` trimming only to the left, so the switch line keeps its indentation; the English pages no longer advertise the Swedish feed while the Swedish ones still do.
- scope vs story: six planned files plus the response file; nothing outside the work order's May touch list.
- sync gate: `git merge-base --is-ancestor origin/master abcf21d` → yes.

## Papercuts
2026-11-29 | reviewer | `gh pr checkout` needs GraphQL, refused here | fetched the branch by name over REST | open

— Judge (Claude) on behalf of Conny
