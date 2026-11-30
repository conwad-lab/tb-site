---
id: 041
title: "A menu button on mobile"
---

## Outcome
At narrow widths (≤ 860 px, checked at 390 px) the `.top` header on `/`, `/sv/`, `/beyond/` and `/beyond/en/` shows the name and a menu button instead of the wrapping row of links. The button opens and closes a panel with the same links as the desktop menu and the SV | EN switch from 040. It is a `<button>` with `aria-expanded` and `aria-controls`, works with keyboard (Enter/Space toggles, Escape closes and returns focus to the button), and the panel's text meets WCAG AA. Without JavaScript the links show as today. Desktop is unchanged.

## Why
Conny's ORDER row "& Beyond på engelska och språkval" (2026-11-29), story 3 of 3: "Hamburgarmeny i mobilen (390 px) med samma länkar och språkvalet; knapp med `aria-expanded`, tangentbord, AA-kontrast." Today the header wraps into two or three lines of links on a phone.

## Signal
- After merge, on a phone or at 390 px: the header is one line with the name and the menu button; the menu opens with all links and the language switch.
- The Coordinator logs seen / not seen here.

## Acceptance criteria
- [ ] At 390×844 the four pages' headers show the name and the menu button on one line; at 1440×900 they look as before.
- [ ] The button toggles `aria-expanded` and the panel; Escape closes it and focus returns to the button; Tab reaches every link in the panel.
- [ ] Without JavaScript the links are visible as today (the button is hidden until the script runs).
- [ ] The script is inline in the page (or one same-origin file), no third-party script, no new font; AA contrast for the button and the panel.
- [ ] Screenshots at 390×844 closed and open on the four pages, and at 1440×900; Test before commit green.
- [ ] Judge N2 on 040: on an English issue page the header link "& Beyond" goes to `/beyond/en/`.
- [ ] Price, Cal.com URL, contact address, founder claims and CNAME unchanged.

## Out of scope
- The issue pages' header (`nav-r`, two links and the switch, fits a phone already) and `404.html`.

## Open for the plan
- "Inga nya skript" in the row: the plan reads it as no new third-party or external script; a few lines of inline script for the toggle are needed for `aria-expanded`. If Conny meant no script at all, the plan uses `<details>`/`<summary>` instead and says so.

## Vad blir publikt?
On phones the header becomes a name and a menu button that opens the links and the language switch.

## Log
- 2026-11-29 the Coordinator's thread: written from the Kö row "& Beyond på engelska och språkval", story 3 of 3; parked until 040 merges, since both change the same header lines. Plan written after 040 merges.
- 2026-11-30 unparked (040 merged as #120). Plan written; folds in Judge N2 and N3 on 040. The plan reads "inga nya skript" as no external script and uses one same-origin file.

— Coordinator (Claude) on behalf of Conny
