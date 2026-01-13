# Brainstorm: Feature 2 - Bonus Expiration Tracker

## Objective
Identify bonuses nearing expiration and reflect this in the Perceived Value (PV) and UI.

## Logic
- **Regex Extraction:** Scan `name`, `claimcondition`, and other text fields for date patterns.
  - `Valid until: 2026-01-20`
  - `Ends: 15/01`
  - `Expires in 2 days`
- **Calculation:**
  - Convert found strings to `datetime`.
  - Assume GMT+11.
  - Calculate `delta = (expire_date - now)`.
- **Impact:**
  - If `delta < 48h`, add an "Urgency" multiplier to PV? No, user said "affects the PV calculation", but also "flag bonuses". 
  - Implementation: Add an `expiry` field to normalized bonus and a symbol in UI.

## Patterns to Support
1. `YYYY-MM-DD`
2. `DD/MM/YYYY`
3. `DD-MM-YYYY`
4. `DD/MM` (assume current year)

# Plan: Feature 2 - Expiration Tracker

## Step 1: Regex & Parsing Logic
- Add `extract_expiry(text)` to `filter.py`.
- Use `dateutil` or `datetime.strptime` with multiple formats.

## Step 2: Main Logic Update
- In `main.py`, pass bonus text to `extract_expiry`.
- Store `expiry` in the DB (`b` table).

## Step 3: UI Update
- Display a ⏳ icon if the bonus expires soon (< 48h).

## Step 4: Review
- Test with various date strings.
