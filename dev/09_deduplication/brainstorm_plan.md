# Brainstorm: Feature 9 - Database Deduplication

## Objective
Identify identical bonuses across mirror sites and consolidate them.

## Technical Strategy
- **Hashing:** SHA-256 of normalized fields (name, amount, rollover).
- **Storage:** New `fp` (fingerprint) and `mirrors` (comma-separated URLs) columns in `b` table.
- **Logic:**
  1. Generate `fp` for bonus.
  2. Check DB for `fp`.
  3. If exists: Update `mirrors` column with new URL if not already present.
  4. If new: Insert as usual.

# Plan: Feature 9 - Deduplication

## Step 1: DB Schema Update
- Add `fp` and `mirrors` to `b` table in `db.py`.

## Step 2: Implementation
- Add `gen_fp(bonus)` to `filter.py`.
- Update `main.py` worker to use `gen_fp` and handle duplicates.

## Step 3: Verification
- Process two different sites with the same bonus.
- Verify only 1 row exists in `b` but `mirrors` contains both URLs.
