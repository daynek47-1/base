# Brainstorm: Feature 6 - Global Search in Dashboard

## Objective
Provide a fast, fuzzy search interface for the entire bonus database.

## Technical Strategy
- **SQLite FTS5:** Use a virtual table for full-text indexing.
- **Columns to Index:** `eid`, `u` (URL), `raw` (contains bonus names/terms).
- **Interface:** Standalone `search.py` script.

## SQL Components
- `CREATE VIRTUAL TABLE b_fts USING fts5(uid UNINDEXED, eid, u, raw);`
- Triggers to keep it in sync:
  - `AFTER INSERT ON b`
  - `AFTER UPDATE ON b`
  - `AFTER DELETE ON b`

# Plan: Feature 6 - Global Search

## Step 1: DB Schema Update
- Update `db.py` to initialize the FTS5 table and triggers.

## Step 2: Search Script
- Create `search.py`.
- Support queries like `search.py "welcome bonus"` or `search.py --pv 50`.

## Step 3: Verification
- Insert mock data.
- Search for specific keywords and verify result quality.
