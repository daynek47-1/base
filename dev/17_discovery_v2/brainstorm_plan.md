# Brainstorm: Discovery v2 (Recursive Crawling)

## Objective
Expand the discovery horizon by crawling deeper into affiliate networks.

## Logic
- **Current:** Scrapes Seed URL -> Extracts Links -> Saves.
- **New (Depth 2):**
  - Scrapes Seed URL -> Extracts Links.
  - Identify "Listicle" pages (urls containing `top`, `best`, `review`).
  - Visit those pages immediately.
  - Extract links from *them*.
- **Safety:** Strict domain filtering to avoid crawling the entire web.

## Tech Stack
- `discover.py` recursion logic.
