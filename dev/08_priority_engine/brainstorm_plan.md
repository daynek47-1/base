# Brainstorm: Feature 8 - Scraping Priority Engine

## Objective
Prioritize URLs that have historically yielded higher bonus values.

## Technical Strategy
- **Metric:** `SUM(pv)` per URL.
- **SQL:** `SELECT u, SUM(pv) as total_pv FROM b GROUP BY u ORDER BY total_pv DESC`
- **Logic:**
  - Fetch scores from DB.
  - Create a mapping `{url: score}`.
  - Sort `urls.txt` using this mapping.
  - URLs not in DB get a score of 0.

## Refinement
- The user mentioned "what?" for discovery mode. I'll include a small chance (e.g., 10%) to shuffle the order to ensure new sites are discovered.

# Plan: Feature 8 - Priority Engine

## Step 1: Ranking Logic
- Add `get_url_priority()` to `filter.py`.

## Step 2: Config Update
- Modify `config.parse()` to apply the sorting logic.

## Step 3: Verification
- Create mock DB entries with different PV sums.
- Verify `config.parse()` returns them in the correct order.
