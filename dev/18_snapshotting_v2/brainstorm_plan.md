# Brainstorm: Snapshotting v2 (Smart Diffs)

## Objective
Provide actionable diagnostics by highlighting *what* changed on a broken site.

## Logic
- **Baseline:** Keep the last *successful* HTML snapshot for each domain (`data/cache/{domain}_last_good.html`).
- **Comparison:** When an error (e.g., E201) occurs, compare the new failed HTML with the baseline.
- **Diffing:**
  - Check for missing selectors (e.g., `#login-form` is gone).
  - Detect specific error text (e.g., "Maintenance").
- **Output:** Save a `diff_report.txt` alongside the debug snapshot.

## Tech Stack
- `difflib` or `beautifulsoup4` structure comparison.
