# Brainstorm: Global Search v2 (Export)

## Objective
Enable data portability from the CLI search tool.

## Features
- **Argument:** Add `--export [format]` flag to `search.py`.
- **Formats:** `csv`, `json`.
- **Output:** Save search results to `data/exports/search_query_timestamp.csv`.
- **Use Case:** searching for "no deposit" and exporting the list to send to a friend or import into Excel.

## Tech Stack
- `csv` module.
- `json` module.
