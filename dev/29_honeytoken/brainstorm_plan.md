# Brainstorm: Honeytoken Detection

## Objective
Avoid banning by detecting "Trap" bonuses.

## Logic
- **Concept:** Casinos sometimes inject high-value bonuses (PV > 100) that are invisible to humans (CSS `display: none`) but visible to scrapers.
- **Detection:** 
  - Check for `style="display:none"` or `visibility:hidden` on the bonus container.
  - Check for `0x0` pixel tracking images.
- **Action:** If detected, SKIP the bonus and flag the site.

## Tech Stack
- `BeautifulSoup` attribute analysis.
