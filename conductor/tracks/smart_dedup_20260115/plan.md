# Plan: Smart Deduplication v2 (Fuzzy Matching) [checkpoint: 492cce6]

## Phase 1: Foundation & Research [checkpoint: 14e4972]
- [x] Task: Create a research script to analyze existing bonus name variations in the database to determine an optimal similarity threshold. 7e10758
- [x] Task: Select a string similarity library (Evaluate `difflib` vs `thefuzz`) and prototype a comparison function. 74411de
- [x] Task: Create a dedicated test suite `tests/test_deduplication.py` with test cases for matching and non-matching strings. b065f05

## Phase 2: Implementation
- [x] Task: Implement the fuzzy matching logic in a new function `is_fuzzy_duplicate(new_name, existing_names, threshold)` in `filter.py`. 458b778
- [x] Task: Refactor the `main.py` worker loop to use the new fuzzy matching logic during the deduplication step. 1dff378
  - [x] Subtask: Write unit tests for the integration logic.
  - [x] Subtask: Implement the refactored logic.
- [x] Task: Update the database update logic to merge records (update `mirrors` and `sl` timestamp) when a fuzzy match is found, instead of inserting a new row. 1dff378

## Phase 3: Validation & Optimization
- [x] Task: Run the scraper in a dry-run or staging mode to verify that duplicates are being merged correctly without false positives. 4a5fc9b
- [x] Task: Measure the performance impact of fuzzy matching on the scraping speed and optimize if necessary (e.g., by limiting the pool of comparison candidates). 4a5fc9b
- [x] Task: Conductor - User Manual Verification 'Validation & Optimization' (Protocol in workflow.md) 492cce6
