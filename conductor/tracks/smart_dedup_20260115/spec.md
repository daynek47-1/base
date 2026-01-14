# Specification: Smart Deduplication v2 (Fuzzy Matching)

## 1. Overview
This feature enhances the existing deduplication logic in the bonus scraper. Currently, deduplication relies on exact matching or hardcoded rules. "Smart Deduplication v2" introduces fuzzy string matching to identify and merge bonuses that are semantically identical but have slight naming variations (e.g., "Welcome Bonus" vs "Welcome Offer"). This will reduce database clutter and provide a cleaner dataset for analysis.

## 2. Goals
- **Reduce Duplicate Records:** Consolidate multiple entries for the same bonus into a single record.
- **Improve Data Accuracy:** ensure that minor text variations do not skew bonus counts or PV rankings.
- **Maintain Performance:** Implement the fuzzy matching efficiently so it does not significantly slow down the scraping pipeline.

## 3. Technical Requirements
- **Algorithm:** Use Levenshtein distance (or a similar string similarity metric) to compare bonus names.
- **Threshold:** Define a similarity threshold (e.g., > 85% similarity) for considering two names as a match.
- **Context Awareness:** The comparison should likely be scoped per merchant/casino to avoid merging "Welcome Bonus" from Casino A with "Welcome Bonus" from Casino B (though the existing `uid` structure likely handles this, we must ensure fuzzy matching respects it).
- **Library:** Use the `thefuzz` (formerly `fuzzywuzzy`) or Python's built-in `difflib` for string comparison. `difflib` is preferred to avoid extra dependencies if it suffices.

## 4. User Stories
- As a **Data Analyst**, I want the database to treat "100% Match" and "100% Match Bonus" as the same offer so that I can accurately track the unique number of promotions.
- As a **Player**, I don't want to see the same bonus listed five times with slightly different names in the dashboard.

## 5. Implementation Details
- **Module:** `filter.py` (or a new module `deduplication.py` if `filter.py` becomes too large).
- **Integration:** The `worker` function in `main.py` needs to call this new fuzzy check before inserting/updating records in the database.
- **Database:** No schema changes expected, but the `mirrors` column will be updated more frequently as duplicates are merged.

## 6. Acceptance Criteria
- [ ] Two bonuses with names "First Deposit Bonus" and "1st Deposit Bonus" from the same merchant are identified as duplicates.
- [ ] The `mirrors` field in the database correctly aggregates URLs for these merged bonuses.
- [ ] The system does not falsely merge distinct bonuses (e.g., "First Deposit Bonus" vs "Second Deposit Bonus").
- [ ] Unit tests cover various similarity scenarios (exact match, slight variation, distinct strings).
