---
id: 043
title: "A hamburger icon for the mobile menu"
---

## Outcome
On phones (≤ 860 px) the menu button in the four `.top` headers (`/`, `/sv/`, `/beyond/`, `/beyond/en/`) shows a hamburger icon (☰) instead of the word "Menu"/"Meny": three white lines in a 44 × 44 px square with the same white 1 px frame as today. When the menu is open the lines turn into a cross (×). Screen readers still hear the button as "Menu" (English pages) or "Meny" (Swedish pages), with `aria-expanded` telling them whether it is open. The open panel's links line up with the name "Transformation & Beyond" above them. The desktop header does not change.

## Why
Conny 2026-11-30 in the 041 Builder thread: "varför meny istället för hamburgare?" and then "ja" to a hamburger icon in the same white line style, no new scripts or fonts, a hidden label for screen readers and a cross when open. The cross is also the Judge's nit on 041 (the button kept "Menu" when open); the panel's side padding is the Judge's other nit (`.team/reviews/041-mobile-menu.md`).

## Signal
- After merge, on the live site at phone width: the button shows ☰, turns into × when tapped, and the links start under the name's first letter.
- The Coordinator logs seen / not seen here.

## Acceptance criteria
- [ ] In the four headers the button's content is a decorative icon (`<span class="menu-ico" aria-hidden="true"></span>`) and a visually hidden label (`<span class="vh">Menu</span>` on English pages, `Meny` on Swedish pages). The button's attributes are unchanged.
- [ ] The icon is drawn in CSS only (no image, no icon font, no character glyph, no new file): three 2 px lines, 20 px wide, in `var(--on-blue)`, centered in a 44 × 44 px button with the existing white 1 px border.
- [ ] With `aria-expanded="true"` the icon shows a cross; with `"false"` three lines. `assets/menu.js` is unchanged. The animation is off under `prefers-reduced-motion`.
- [ ] The accessible name of the button is "Menu"/"Meny" on the respective pages (Playwright `getByRole('button', {name})`).
- [ ] The open panel's side padding equals the header's `.w` inset, so the first link's left edge lines up with the name at 390 px.
- [ ] At 1440 × 900 the four headers match master's shots; with JavaScript off at 390 px the links show as today.
- [ ] `bin/test-mobile-menu.py` follows the new button markup (no check removed); new `bin/test-menu-icon.py` green; Test before commit and the other `bin/test-*.py` green.
- [ ] Price, Cal.com URL, contact address, founder claims and CNAME unchanged; no new script, font or host.

## Out of scope
- The hero's top padding on phones (Judge nit 3 on 041). A prototype with a lower padding pulled the English `h1` into the red `&` glyph, which row 038 rules out. A separate row if Conny wants the space tightened together with the glyph.
- A "Close"/"Stäng" label when open: the cross and `aria-expanded` carry the state.
- Issue pages, `404.html`, `/prenumerera/` (no menu button there).

## Vad blir publikt?
On phones the menu button on the home pages and the & Beyond archives becomes a hamburger icon that turns into a cross when the menu is open, and the menu's links line up with the name.

## Log
- 2026-11-30 the Coordinator's thread (relay of Conny's "ja" in the 041 Builder thread): written as row "Hamburgarikon i mobilmenyn", builder codex-cli.

— Coordinator (Claude) on behalf of Conny
