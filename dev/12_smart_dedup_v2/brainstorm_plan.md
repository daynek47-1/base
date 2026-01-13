# Brainstorm: Smart Deduplication v2 (Fuzzy Matching)

## Objective
Identify redundant bonuses that are effectively identical but have minor naming variations (e.g., "Welcome Bonus" vs "Welcome Offer 100%").

## Logic
- **Current State:** Exact SHA-256 hash of specific fields.
- **New Logic:** 
  - Calculate `Levenshtein Distance` or `Token Sort Ratio` on the bonus name.
  - If `similarity > 90%` AND `amount` is identical AND `rollover` is identical:
    - Flag as a potential duplicate.
    - Merge into the existing record but append the new name to a `aliases` list.

## Tech Stack
- `thefuzz` or `python-Levenshtein` library.
