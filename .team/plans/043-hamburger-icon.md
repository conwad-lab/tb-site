---
id: 043
verdict: plan
---

# Plan 043 — A hamburger icon for the mobile menu

Story: `.team/backlog/043-hamburger-icon.md`

## Approach
The button's text "Menu"/"Meny" becomes two spans: an empty `<span class="menu-ico" aria-hidden="true">` and `<span class="vh">Menu</span>` (a visually hidden label, so the accessible name stays "Menu"/"Meny"). The icon is pure CSS: the span is the middle line, `::before` and `::after` the outer two, all `currentColor` (`var(--on-blue)`, the white of today's frame and text), 20 × 2 px with 6 px between. CSS keys the cross off the attribute the script already sets: `.menu-btn[aria-expanded="true"] .menu-ico` hides the middle line and rotates the outer two to ±45°. So `assets/menu.js` does not change and no file is added. The button becomes a 44 × 44 px square with the same 1 px white border. Judge nit 1 on 041 is the panel's side padding, which takes the header's `.w` inset (`max(var(--pad),env(safe-area-inset-left,0px))`). All new CSS goes in new lines after the 041 rule. The desktop is untouched because `.menu-btn{display:none}` stands and the new button rules sit under `≤ 860px` and `.js-menu`.

Touches the price block: no. Booking CTA: no. Footer: no.

**Prototype.** Before handing off, the Coordinator applied exactly this markup and CSS to a scratch copy of master, built it and shot it at 390 × 844:
- The button measured 44 × 44 at x=326, y=14 on all four pages.
- The first panel link sat at x=20, matching the name, where master has 16.
- `getByRole('button', {name: 'Meny'})` found the button on `/sv/`.
- Escape returned focus to the button.
- At 1440 the button computed `display:none`.

The same prototype also tried a lower hero padding on phones (Judge nit 3). It pulled the English `h1` up into the red `&` glyph, which row 038 forbids, so that nit is left out.

## Baseline
`master` at 5f40539 (#124), run by the Coordinator 2026-11-30 before handing off:
- Test before commit exits 0, and all eight `bin/test-*.py` pass on Jekyll 4.4.1.
- Playwright shots of `/`, `/sv/`, `/beyond/` and `/beyond/en/` at 1440 × 900 (closed) and at 390 × 844 (closed and open) are on branch `evidence/043-baseline` (bd029f4, folder `baseline-043/`).
- At 390 px on master, the button measures about 71 × 44 at x≈298 with the text "Menu"/"Meny", and the panel's first link sits at x=16 while the name sits at x=20.
- Link check on the same build: every same-origin link returns 200. That covers `/`, `/sv/`, both archives, both #1 issue pages, `/beyond/feed.xml`, `/prenumerera/` and all `#` anchors.
- External links are **not checked** because this container's network blocks them: cal.com, dignami.com, mondmodel.com and the r2.dev memo PDF.

## Estimate
size: S
risk: plain
files: 7
codex-rounds: 1
builder: codex-cli — markup, CSS and test edits are settled in the work order
codex-model: astra
model: light — Codex builds; the Builder thread runs the Jekyll build, the screenshots (closed and open), and the keyboard and accessible-name checks in Playwright

## Files
- `index.html`, `sv/index.html` — the button's content.
- `_layouts/beyond-base.html` — the same in both archive headers.
- `assets/site.css` — three new lines.
- `bin/test-mobile-menu.py` — button strings follow the new markup.
- `bin/test-menu-icon.py` — new Proof test.
- `.team/**` — response file and papercuts (Builder only).

## Copy strings (old → new)
- Visible button text "Menu"/"Meny" → none (icon). The same words stay as the hidden label, so there is no new copy.

## Steps (Builder thread)
1. Open issue `043: A hamburger icon for the mobile menu`.
2. Post the work order unchanged, with `Branch: feat/043-hamburger-icon`, `Model: astra` and the label `codex-cli`. Set reminders at about 15 min and at the hour.
3. On `done`, run these checks:
   - Test before commit, every `bin/test-*.py`, and a Jekyll build.
   - Playwright at 390 × 844 on `/`, `/sv/`, `/beyond/` and `/beyond/en/`:
     - Screenshot the closed button (☰). Check the button is 44 × 44 and that `getByRole('button', {name: 'Menu'})`, or `'Meny'` on `/sv/` and `/beyond/`, finds it.
     - Click the button, screenshot it open (×), and check `aria-expanded="true"`. Check the left edge of the first `#site-menu nav a` equals the left edge of `.top .name`.
     - Press Escape. Check focus is back on the button and `aria-expanded` is `"false"`.
   - At 1440 × 900 the four headers match `baseline-043/*-1440-closed.png`.
   - One run with JavaScript disabled at 390 × 844 shows the links.
   - With `reducedMotion: 'reduce'`, check the icon's `transition-duration` computes to `0s`.
   - Link check, then `@codex review`.
4. Write the response file with `built-by: codex-cli` and the Hinder line.

## Work order
```
Goal: Replace the visible "Menu"/"Meny" text on the mobile menu button with a CSS-drawn hamburger icon that turns into a cross when open, keep "Menu"/"Meny" as a visually hidden label, and align the open panel's side padding with the header.
May touch:
index.html
sv/index.html
_layouts/beyond-base.html
assets/site.css
bin/test-mobile-menu.py
bin/test-menu-icon.py
Steps:
1. index.html: in the line
  <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-menu" hidden>Menu</button>
   replace ">Menu</button>" with "><span class=\"menu-ico\" aria-hidden=\"true\"></span><span class=\"vh\">Menu</span></button>". Nothing else in the line or the file changes.
2. sv/index.html: the same as step 1 for ">Meny</button>" (label "Meny").
3. _layouts/beyond-base.html: the same as step 1 in both button lines, ">Menu</button>" with label "Menu" and ">Meny</button>" with label "Meny". Nothing else in the file changes.
4. assets/site.css: directly after the existing line that starts with "@media(max-width:860px){.js-menu .top{", add these three lines exactly:
.vh{position:absolute;width:1px;height:1px;margin:-1px;padding:0;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;border:0}
@media(max-width:860px){.js-menu .menu-btn{justify-content:center;width:44px;height:44px;padding:0}.menu-ico,.menu-ico::before,.menu-ico::after{display:block;width:20px;height:2px;background:currentColor;transition:transform .2s,background-color .2s}.menu-ico{position:relative}.menu-ico::before,.menu-ico::after{content:"";position:absolute;left:0}.menu-ico::before{top:-6px}.menu-ico::after{top:6px}.menu-btn[aria-expanded="true"] .menu-ico{background:transparent}.menu-btn[aria-expanded="true"] .menu-ico::before{transform:translateY(6px) rotate(45deg)}.menu-btn[aria-expanded="true"] .menu-ico::after{transform:translateY(-6px) rotate(-45deg)}.js-menu .menu{padding-left:max(var(--pad),env(safe-area-inset-left,0px));padding-right:max(var(--pad),env(safe-area-inset-right,0px))}}
@media(prefers-reduced-motion:reduce){.menu-ico,.menu-ico::before,.menu-ico::after{transition:none}}
   No existing line in the file changes.
5. bin/test-mobile-menu.py: the button markup it pins changes with steps 1–3, so update exactly these strings and nothing else:
   a. in check_home, the second line of the button string, f'aria-controls="site-menu" hidden>{label}</button>', becomes f'aria-controls="site-menu" hidden><span class="menu-ico" aria-hidden="true"></span><span class="vh">{label}</span></button>'
   b. in the layout counts, (">Menu</button>", 1) becomes ('<span class="vh">Menu</span></button>', 1) and (">Meny</button>", 1) becomes ('<span class="vh">Meny</span></button>', 1).
   No check is removed or loosened.
6. New file bin/test-menu-icon.py, python3 stdlib only, executable, one line per failure and exit 1, else "ok" and exit 0. Checks on the source files:
   a. index.html contains exactly one '<span class="menu-ico" aria-hidden="true"></span><span class="vh">Menu</span></button>' and no ' hidden>Menu</button>'.
   b. sv/index.html: the same with "Meny".
   c. _layouts/beyond-base.html contains exactly two '<span class="menu-ico" aria-hidden="true"></span>', one '<span class="vh">Menu</span></button>' and one '<span class="vh">Meny</span></button>'.
   d. assets/site.css contains ".vh{position:absolute;", '.menu-btn[aria-expanded="true"] .menu-ico::before{transform:', '.menu-btn[aria-expanded="true"] .menu-ico::after{transform:', ".js-menu .menu-btn{justify-content:center;width:44px;height:44px;", "background:currentColor", ".js-menu .menu{padding-left:max(var(--pad)" and "@media(prefers-reduced-motion:reduce){.menu-ico"; and still contains ".menu-btn{display:none}" and ".js-menu .menu.open{display:flex}".
   e. assets/menu.js does not contain "menu-ico" (the icon is CSS only) and still contains "aria-expanded".
   f. No file under assets/ has a name containing "menu" other than menu.js, and assets/site.css contains no "url(" in the lines added for .menu-ico.
   g. index.html still contains "75 000 SEK ex VAT", "contact@transformationbeyond.se" and "https://cal.com/conny-wadbro-impk9g/architecture-review".
Proof: bin/test-menu-icon.py — python3 bin/test-menu-icon.py
Must not: commit or push; touch any file not under May touch; change assets/menu.js; add dependencies, images, icon fonts or any new file other than bin/test-menu-icon.py; weaken or remove a check to make it pass; change any visible text, the footers, the price, the Cal.com URL, the contact address, any founder claim, assets/beyond.css, assets/archive.css, the .hero or .motion rules, 404.html, prenumerera/, _config.yml or CNAME; load anything from another host. If an anchor line is not found as written, stop and list it under Hinder.
```

## Tests
- `bin/test-menu-icon.py` (Proof), Test before commit, and the other `bin/test-*.py`. `bin/test-mobile-menu.py` gets its button strings updated in step 5 and keeps all its checks.
- Builder: step 3.

## Risks / watch out for
- `.vh` is a new global class name. Nothing on the site uses `vh` as a class today (`grep 'class="vh"'` finds nothing on master).
- `.js-menu .menu` gets its padding twice: the 041 shorthand, then the new left and right padding later in the file at the same specificity. The later rule wins, and the 4 px top and 20 px bottom stay.
- The accessible name comes from the hidden span. Clipping with `clip:rect(0 0 0 0)` keeps it in the accessibility tree, unlike `display:none`. The Builder confirms it with `getByRole`.

## Out of scope
- The hero's top padding on phones (see Approach: it collides with the `&` glyph).
- A "Close"/"Stäng" label.
- Issue pages, `404.html` and `/prenumerera/`.
