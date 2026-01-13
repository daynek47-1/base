# Application Features

This document outlines the core features of the application, which have been developed from the prototypes in the `dev/` directory.

## Core Architecture

### 1. Multi-Threaded Scraping (`dev/03_workers`)
- **Concurrency:** Uses `ThreadPoolExecutor` to process multiple sites simultaneously.
- **Safety:** Each worker writes to isolated temporary files (`data/tmp_X.csv`) which are merged upon completion to ensure data integrity.
- **Proxies:** configured to support proxy rotation (if configured).

### 2. Session Persistence (`dev/07_session_persistence`)
- **State Management:** Automatically saves and restores user sessions (cookies, tokens) to the SQLite database.
- **Efficiency:** Reduces login frequency by reusing valid sessions (TTL 6 hours).

### 3. Smart Deduplication (`dev/09_deduplication`)
- **Fingerprinting:** Generates a unique SHA-256 fingerprint for every bonus based on its core attributes.
- **Mirror Handling:** Detects identical bonuses across different mirror sites and consolidates them into a single database record, tracking all source URLs.

### 4. Priority Engine & Shuffle Mode (`dev/08_priority_engine`)
- **Priority:** By default, sites are sorted by their historical "Perceived Value" (PV) yield, ensuring high-value targets are scraped first.
- **Shuffle Mode:** controlled via `--shuffle` (or internal logic), randomizes execution order to ensure broader coverage and discovery.

## Data Intelligence

### 5. IP Health Monitoring (`dev/05_ip_health`)
- **Real-time Checks:** Monitors the scraper's IP reputation against AbuseIPDB.
- **UI Feedback:** Displays color-coded health status (Green/Yellow/Red) in the console to warn of potential blocks.

### 6. Bonus Expiration Tracking (`dev/02_expiration_tracker`)
- **Regex Parsing:** Automatically extracts expiration dates from bonus descriptions.
- **Urgency:** Flags expiring bonuses in the database and UI (⏳ symbol).

### 7. Global Search (`dev/06_global_search`)
- **FTS5:** Utilizes SQLite's Full-Text Search extension for instant querying of thousands of bonuses.
- **CLI:** Accessible via `search.py`.

## User Interface

### 8. Web Dashboard (`dev/10_web_ui`)
- **Live Monitor:** A WebSocket-based real-time dashboard served at `http://localhost:8000`.
- **Status:** Displays active workers, success rates, and live logs.

### 9. Console UI & ETC (`dev/01_etc`)
- **Progress:** Rolling average calculation for accurate "Estimated Time of Completion" (ETC).
- **Visuals:** Rich console output with color-coded success rates and error reporting.

## Utilities

### 10. URL Discovery (`dev/11_discovery`)
- **Crawler:** `discover.py` scans seed affiliate sites to find and extract new casino mirror URLs.

## Fundamental Core Features

### 11. Perceived Value Algorithm (PV)
- **Logic:** A sophisticated formula in `filter.py` that ranks bonuses based on amount, rollover, withdrawal limits, and "toughness".
- **Math:** Uses logarithmic scaling for rewards and exponential penalties for difficult terms to prioritize "beatabale" bonuses.

### 12. Error Snapshotting & Diagnostics
- **Automated Debugging:** When specific errors (E201, E202, E302, E303) occur, the system automatically saves a raw HTML snapshot of the page to `data/debug/`.
- **Purpose:** Allows for post-mortem analysis of layout changes, Cloudflare blocks, or broken sessions without needing to reproduce the error live.

### 13. Network & Proxy Resilience
- **Cloudscraper:** Bypasses basic bot protections using `cloudscraper` (via `network.py`).
- **Proxy Support:** Automatically loads proxies from `in/proxies.txt` if available, allowing for IP rotation and anonymous scraping.
