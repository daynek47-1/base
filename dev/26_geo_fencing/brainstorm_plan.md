# Brainstorm: Geo-Fencing Validator

## Objective
Warn the user if they are scraping a site that strictly bans their country.

## Logic
- **Database:** Maintain a list of "Restricted ISO Codes" per merchant (parsed from T&C).
- **Check:** 
  - Detect user's current GeoIP (via `ident.me` or similar).
  - Compare against the merchant's ban list.
- **Action:** Log a warning: "⚠️ You are scraping from US, but this site bans US players."

## Tech Stack
- `GeoIP2` (optional) or external API.
