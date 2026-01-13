# Brainstorm: Web Dashboard v2 (Command & Control)

## Objective
Upgrade the read-only dashboard to a fully interactive control panel.

## Features
1.  **Control Buttons:** 
    - [STOP]: Gracefully shut down workers.
    - [PAUSE]: Hold execution (sleep loops).
    - [RESTART]: Reload config and restart threads.
2.  **Config Editor:**
    - HTML form populated by `config.ini` values.
    - "Save" POST request updates the `.ini` file and triggers a hot-reload.
3.  **Live Preview:**
    - Serve `data/debug/latest.html` in an iframe.

## Tech Stack
- `FastAPI` (add new POST endpoints).
- `React` / `HTML+JS` frontend updates.
