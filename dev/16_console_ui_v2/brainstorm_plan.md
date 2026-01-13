# Brainstorm: Console UI v2 (Thread Matrix)

## Objective
Visualize the parallel execution of worker threads in the CLI.

## Design
- **Current:** Single log stream (interleaved).
- **New:** 
  - Reserved section at the bottom of the terminal.
  - One row per worker: `[Worker 1] 🟢 Scraping example.com (5s elapsed)`
  - Status colors: 🟢 Active, 🟡 Retrying, 🔴 Error, ⚪ Sleeping.

## Tech Stack
- `rich.live` layout.
- `rich.table`.
