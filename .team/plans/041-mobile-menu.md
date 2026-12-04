---
id: 041
verdict: plan
---

# Plan 041 — A menu button on mobile

Story: `.team/backlog/041-mobile-menu.md`

## Approach
In the four `.top` headers (`index.html`, `sv/index.html`, and the two archive headers in `_layouts/beyond-base.html`) the `<nav>` and the `.lang-switch` are wrapped in `<div class="menu" id="site-menu">`, and a `<button class="menu-btn">` with `aria-expanded="false"`, `aria-controls="site-menu"` and the `hidden` attribute goes between the name and the menu. One new same-origin file, `assets/menu.js` (deferred), adds the class `js-menu` to `<html>`, removes `hidden`, toggles `aria-expanded` and the class `open`, closes on Escape (focus back to the button) and on a link click. CSS: on desktop `.menu{display:contents}`, so the header's flex row is exactly as today; at ≤ 860 px, and only with `.js-menu`, the header is one 72 px row with the name and the button, and the menu is a navy panel under it with the links stacked and 44 px tap targets (Judge N3 on 040). Without JavaScript the button stays hidden and the links wrap as today.

"Inga nya skript" in the ORDER row is read as no third-party or external script: a same-origin file is the smallest way to get a real `aria-expanded` button, as the row asks. If Conny meant no script at all, the fallback is `<details>`/`<summary>`; say so on the PR.

Also Judge N2 on 040: on an English issue page the `nav-r` link "& Beyond" goes to `/beyond/en/` instead of the Swedish archive.

Touches the price block: no. Booking CTA: no. Footer: no.

## Baseline
`master` at 99623b6 (#120), run by the Coordinator 2026-11-30 before handing off: Test before commit exits 0; `bin/test-*.py` green; Jekyll 4.4.1 build; Playwright screenshots of `/`, `/sv/`, `/beyond/`, `/beyond/en/` at 1440×900 and 390×844 (first screen, and full page after scrolling) on branch `evidence/041-baseline` (870140a, folder `baseline-041/`). At 390 px the header wraps to four rows (name; three links; two links; SV | EN) above the hero. Link check on the same build: every same-origin link 200 (`/`, `/sv/`, both archives, both #1 issue pages, `/beyond/feed.xml`, `/prenumerera/`, all `#` anchors); external links (cal.com, dignami.com, mondmodel.com, the r2.dev memo PDF) **not checked**: the planning container's network blocks them. Google Fonts are blocked there too, so the shots use fallback fonts; the Builder's before/after pair must come from one environment.

## Estimate
size: S
risk: plain
files: 7
codex-rounds: 1
builder: codex-cli — markup, script and CSS are settled in the work order
codex-model: astra
model: light — Codex builds; the Builder thread runs the Jekyll build, screenshots (closed and open) and a keyboard check in Playwright

## Files
- `index.html`, `sv/index.html` — button, wrapper, script tag.
- `_layouts/beyond-base.html` — the same in both archive headers; script tag on archive pages; N2 link.
- `assets/menu.js` — new.
- `assets/site.css` — new rules.
- `bin/test-mobile-menu.py` — new Proof test.
- `.team/**` — response file, papercuts (Builder only).

## Copy strings (old → new)
- New button text: "Menu" on English pages, "Meny" on Swedish pages.

## Steps (Builder thread)
1. Open issue `041: A menu button on mobile`.
2. Post the work order unchanged with `Branch: feat/041-mobile-menu`, `Model: astra`, label `codex-cli`. Reminders at about 15 min and at the hour.
3. On `done`: Test before commit, every `bin/test-*.py`, Jekyll build; Playwright at 390×844 on `/`, `/sv/`, `/beyond/`, `/beyond/en/`: screenshot closed, click the button, screenshot open, check `aria-expanded="true"`, press Escape and check focus is on the button and `aria-expanded="false"`, Tab through the open panel to the last link; at 1440×900 the four headers match master's shots; one run with JavaScript disabled at 390×844 shows the links. Link check. `@codex review`.
4. Response file with `built-by: codex-cli` and the Hinder line.

## Work order
```
Goal: Give the four .top headers a menu button on phones that opens the links and the language switch, without changing the desktop header, and point the English issue pages' "& Beyond" link to the English archive.
May touch:
index.html
sv/index.html
_layouts/beyond-base.html
assets/menu.js
assets/site.css
bin/test-mobile-menu.py
Steps:
1. index.html, inside <header class="top w">: directly after the line with <a class="name" ...>, insert the line
  <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-menu" hidden>Menu</button>
   then put the <nav ...>…</nav> line and the <p class="lang-switch">…</p> line inside a new wrapper: the line "  <div class=\"menu\" id=\"site-menu\">" before the nav line and "  </div>" after the lang-switch line. The nav and lang-switch lines themselves do not change. Directly before "</body>" add the line <script src="/assets/menu.js" defer></script>
2. sv/index.html: the same as step 1, with the button text "Meny".
3. _layouts/beyond-base.html, the two <header class="top w"> blocks: the same as step 1 (button after the name line, wrapper around the nav line and the "{{ lang_switch }}" line), with button text "Menu" in the {%- if en %} block and "Meny" in the Swedish block. Directly before "</body>" add the lines
{% if page.archive_home %}<script src="{{ '/assets/menu.js' | relative_url }}" defer></script>{% endif %}
4. _layouts/beyond-base.html, issue header: the line "      <a href=\"{{ '/beyond/' | relative_url }}\">&amp; Beyond</a>" inside <nav class="nav-r"> becomes
      {% if en %}<a href="{{ '/beyond/en/' | relative_url }}">&amp; Beyond</a>{% else %}<a href="{{ '/beyond/' | relative_url }}">&amp; Beyond</a>{% endif %}
5. New file assets/menu.js, exactly:
(function () {
  var btn = document.querySelector('.menu-btn');
  var menu = document.getElementById('site-menu');
  if (!btn || !menu) return;
  document.documentElement.classList.add('js-menu');
  btn.hidden = false;
  function set(open) {
    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    menu.classList.toggle('open', open);
  }
  btn.addEventListener('click', function () {
    set(btn.getAttribute('aria-expanded') !== 'true');
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && btn.getAttribute('aria-expanded') === 'true') {
      set(false);
      btn.focus();
    }
  });
  menu.addEventListener('click', function (e) {
    if (e.target.closest('a')) set(false);
  });
})();
6. assets/site.css: directly after the line starting ".lang-switch a[aria-current=\"page\"]{font-weight:700}", add:
.menu{display:contents}
.menu-btn{display:none}
   and directly after the existing line starting "@media(max-width:860px){.top{flex-wrap:wrap;", add:
@media(max-width:860px){.js-menu .top{flex-wrap:nowrap;height:72px;padding-top:0}.js-menu .menu-btn{display:inline-flex;align-items:center;min-height:44px;padding:0 16px;font:inherit;font-size:15px;font-weight:600;color:var(--on-blue);background:transparent;border:1px solid var(--on-blue);border-radius:0;cursor:pointer}.js-menu .menu{display:none;position:absolute;top:100%;left:0;right:0;flex-direction:column;align-items:flex-start;padding:4px 16px 20px;background:var(--blue)}.js-menu .menu.open{display:flex}.js-menu .menu nav{flex-direction:column;gap:0;font-size:17px}.js-menu .menu nav a{padding:12px 0;min-height:44px;box-sizing:border-box}.js-menu .menu .lang-switch{font-size:16px;gap:16px;padding-top:8px}.js-menu .menu .lang-switch a{display:inline-flex;align-items:center;min-height:44px;min-width:44px;justify-content:center}}
7. New file bin/test-mobile-menu.py, python3 stdlib only, executable, one line per failure and exit 1, else "ok" and exit 0. Checks on the source files:
   a. index.html: inside <header class="top w"> exactly one '<button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-menu" hidden>Menu</button>', exactly one '<div class="menu" id="site-menu">', and the "</nav>" and '<p class="lang-switch">' both after that div opening and before "</header>"; the file contains '<script src="/assets/menu.js" defer></script>' before "</body>".
   b. sv/index.html: the same with ">Meny</button>".
   c. _layouts/beyond-base.html: exactly two 'class="menu-btn"', two 'id="site-menu"', one ">Menu</button>", one ">Meny</button>", "'/assets/menu.js' | relative_url", and "'/beyond/en/' | relative_url" inside the nav-r block.
   d. assets/menu.js exists and contains "aria-expanded", "Escape", "btn.focus()", "classList.add('js-menu')" and no "http".
   e. assets/site.css contains ".menu{display:contents}", ".menu-btn{display:none}", ".js-menu .menu.open{display:flex}" and "min-height:44px".
   f. index.html still contains "75 000 SEK ex VAT", "contact@transformationbeyond.se" and "https://cal.com/conny-wadbro-impk9g/architecture-review".
Proof: bin/test-mobile-menu.py — python3 bin/test-mobile-menu.py
Must not: commit or push; touch any file not under May touch; add dependencies; weaken a check to make it pass; change any visible text other than the new button, the footers, the price, the Cal.com URL, the contact address, any founder claim, assets/beyond.css, 404.html, prenumerera/, _config.yml or CNAME; load anything from another host. If an anchor line is not found as written, stop and list it under Hinder.
```

## Tests
- `bin/test-mobile-menu.py` (Proof), Test before commit, the other `bin/test-*.py` (`bin/test-lang-switch.py` reads the switch after `</nav>` and before `</header>`, which still holds).
- Builder: step 3.

## Risks / watch out for
- `.hero` keeps its ≤ 860 px `padding-top` sized for the old wrapping header; with a one-row header there is more space above the headline on phones. Fine for this story; the 390 px shots show it, and a follow-up row can tighten it.
- `display:contents` on `.menu`: supported in all current browsers; the wrapper has no role, so the accessibility tree keeps the `nav` landmark.
- The panel is `position:absolute` inside `.top`, which is itself absolute; it overlays the hero film while open.

## Out of scope
- Issue-page header beyond the N2 link, `404.html`, `/prenumerera/`.

## Plan attack
- Codex M1 (#122, baseline missing before planning): changed in plan — the Baseline section now records the screenshots, the build and the link check run on master before hand-off.
