# Brainstorm: Priority Engine v2 (Dynamic Decay)

## Objective
Prevent the scraper from wasting cycles on high-priority sites that are currently broken or blocking us.

## Logic
- **Tracking:** Maintain a `consecutive_failures` counter for each domain in the `t` (merchants) table.
- **Decay Rule:** 
  - If `failures >= 3`: Apply a 0.1x multiplier to its Priority Score.
  - If `failures >= 10`: Temporarily blacklist for 24 hours.
- **Recovery:** 
  - Successful scrape resets `consecutive_failures` to 0.

## Tech Stack
- SQL column update in `db.py`.
- Logic update in `filter.get_url_priority`.
