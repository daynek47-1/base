# Comprehensive Codebase Review

## 1. Project Overview

**Project Name:** Bonus Intelligence Engine (Gemini Scraper)
**Vision:** A high-performance, multi-threaded casino bonus scraper and analysis engine designed to discover mirror sites, extract bonus data, and rank opportunities using a sophisticated Perceived Value (PV) algorithm.

**Key Capabilities:**
- **Automated Discovery:** Crawls affiliate sites to find new casino mirrors.
- **Smart Deduplication:** Identifies identical bonuses across different URLs using fuzzy matching and fingerprinting.
- **Resilience:** Features auto-healing proxy rotation, session persistence, and rigorous error handling.
- **Analysis:** Ranks bonuses by "beatability" (PV) and tracks expiration dates.
- **Interface:** Offers both a rich CLI TUI and a WebSocket-based Web Dashboard.

---

## 2. Core System Architecture (Root Directory)

These files constitute the runtime engine of the application.

### Entry Points & Orchestration
- **`main.py`**: The central orchestrator.
    - **Function:** Initializes the database, starts the web server, and manages the thread pool of scraper workers.
    - **Key Logic:** Implements the scrape loop, handles success/failure transitions (Active -> Purgatory -> Pruned), integrates deduplication (`p_dd`), and manages global metrics.
- **`ui.py`**: The Terminal User Interface (TUI) module.
    - **Function:** Renders real-time status updates to the console using `rich`. Calculates rolling averages for ETA and formats output with health gradients and status icons.
    - **Key Logic:** Sends async updates to the local web server (`localhost:8000`) for the web dashboard.
- **`help.py`**: CLI Help module.
    - **Function:** Displays the main help menu and detailed "MANPAGE" documentation using `rich`.

### Data & persistence
- **`db.py`**: Database Interface.
    - **Function:** Manages SQLite connections to `data/base.db`.
    - **Key Logic:** Defines schema (`I` function) for targets (`t`), bonuses (`b`), metrics (`m`), and logs (`l`). Provides helper functions for querying (`Q`) and manual audit workflows.
- **`models.py`**: Data Models & Schema.
    - **Function:** Defines CSV headers and data structures.
    - **Key Logic:** Includes `extract_config` to flatten complex JSON `claimconfig` fields and `rw` to map internal scraper keys to standardized CSV headers.
- **`shared_state.py`**: Thread-safe State Manager.
    - **Function:** Manages global flags for Pause, Resume, and Stop signals using `threading.Event`.
- **`io_manager.py`**: Input/Output Manager.
    - **Function:** Handles file operations for session caching, CSV logging, and error logging.

### Network & Scraping
- **`network.py`**: Network Request Wrapper.
    - **Function:** Wraps `cloudscraper` and `requests` to handle anti-bot protection.
    - **Key Logic:** Manages proxy assignment and handles specific JS redirects (e.g., ParkLogic).
- **`network_health.py`**: IP Reputation Monitor.
    - **Function:** Checks the scraper's current IP against AbuseIPDB to prevent blacklisting.
    - **Key Logic:** Implements local caching (`ip_cache` table) to minimize API usage.
- **`parser.py`**: HTML/JS Parser.
    - **Function:** Extracts `MERCHANTID` and `MERCHANTNAME` from raw HTML or referenced JS bundles.
- **`api.py`**: API Endpoint Constructor.
    - **Function:** Generates standard API paths (`/api/v1/index.php`) and payload structures for scraping.
- **`auth.py`**: Authentication Handler.
    - **Function:** Manages login requests (`/users/login`) and retrieves session tokens.

### Logic & Algorithms
- **`filter.py`**: Core Algorithms.
    - **Function:** Calculates Perceived Value (PV) using a logarithmic formula, generates fingerprints, and computes global site priority (`g_up`).
- **`deduplication.py`**: Fuzzy Matching Engine.
    - **Function:** Identifies duplicate bonuses using text normalization (`c_nm`) and `difflib` similarity (`c_sm`, `i_fm`).
- **`error_definitions.py`**: Error Dictionary.
    - **Function:** Maps numeric error codes (1xx-5xx) to human-readable "brief" and "verbose" descriptions.
- **`research_threshold.py`**: Research Analysis Tool.
    - **Function:** Groups bonuses by core financial parameters (Amount, Rollover, Withdraw limits) to identify identical bonuses with slightly different names (fuzzy match candidates).

### Configuration & Support
- **`config.py`**: Configuration Loader.
    - **Function:** Reads `in/config.ini`, parses proxy lists, and manages site exclusion logic based on DB status.
- **`requirements.txt`**: Dependency List.
    - **Function:** Lists python packages required: `requests`, `cloudscraper`, `rich`, `fastapi`, `uvicorn`, `beautifulsoup4`, `psutil`.
- **`dictionary.md`**: Codebase Abbreviation Reference.
    - **Function:** Maps short variable/module names (e.g., `au`, `nm`, `pv`) to their full meanings.
- **`LEGEND.md`**: TUI Symbol Reference.
    - **Function:** Explains the icons (💎, ✅, 🐌) and color gradients used in the console interface.
- **`check_schema.py`**: Diagnostic script to print the current columns of the `b` (bonuses) table.
- **`check_stats_and_bonuses.py`**: Diagnostic script to show recent run stats and the latest discovered bonuses.
- **`get_bonuses.py`**: Legacy/Simple script to fetch top bonuses (often used for quick debugging).
- **`scraper.log`**: Runtime log file containing critical errors and status updates.
- **`crash.log`**: Log file specifically for unhandled exceptions that cause worker crashes.
- **`cleanup_backup_20260122.tar.gz`**: Backup archive of the project state from Jan 22, 2026.
- **`sp.db`**: Secondary SQLite database (likely "Setup Features" or "Spec Plan").
    - **Content:** Contains a `features` table tracking expansion ideas like "Auto-Login", "Global Search", "Heatmap", etc.

### Web & Dev Tools
- **`web_server.py`**: FastAPI Backend.
    - **Function:** Serves the Web Dashboard (`templates/index.html`) and handles WebSocket connections for real-time monitoring.
- **`simulate_ui_real.py`**: Development Simulation.
    - **Function:** Mocks the scraping loop and UI updates to test the `rich` TUI layout without network requests.
- **`simulate_output.py`**: Older TUI Simulation.
    - **Function:** A simpler version of UI simulation, likely deprecated in favor of `simulate_ui_real.py`.
- **`test_proxy.py`**: Network Connectivity Tester.
    - **Function:** Validates proxy connection settings in `in/proxies.txt` against an IP echo service.

---

## 3. Utility Scripts (`util/`)

Helper scripts for maintenance, data migration, and expansion.

### Data Management
- **`util/export_history.py`**: Exports all non-zero bonuses from the DB to `data/all_time_bonuses.csv`.
- **`util/ingest_bonuses.py`**: Bulk imports external CSV data into `data/bonuses.db`.
- **`util/bundler.py`**: Merges temporary CSV worker files (`data/tmp_*.csv`) into the master `data/bonuses.csv`.
- **`util/seed_db.py`**: Populates the database with initial URLs from `in/urls.txt`.
- **`util/analyze_custom_bonuses.py`**: Statistical analysis of `conf_customBonus` fields.

### Network & Proxies
- **`util/fetch_proxies.py`**: Fetches live authenticated IPs from BrightData API.
- **`util/fix_and_expand_proxies.py`**: Normalizes `in/proxies.txt` and expands it with new session IDs.
- **`util/generate_sessions.py`**: Generates fresh session-based proxies for rotation.
- **`util/migrate_proxy_health.py`**: Creates and populates the `proxy_health` table.

### Discovery & Research
- **`util/discover.py`**: Crawls seed affiliate sites to discover new casino URLs.
- **`util/search.py`**: CLI tool for Full-Text Search of bonuses in the local DB.
- **`util/gep/`**: Genetic Expression Programming Module.
    - **`gep.py`**: The core engine for generating "Achievement Matrices" using emoji sets and algorithmic scoring patterns. Used for gamification research.
    - **`achievement_matrix.md`**: Output sample of the GEP engine.

### Migrations
- **`util/migrate_health_columns.py`**: Schema migration for tracking site health (`failure_count`, `status`).
- **`util/migrate_bonus_audit.py`**: Schema migration for manual audit columns (`verified`, `manual_note`).

---

## 4. Configuration & Data Structure

### Input (`in/`)
- **`config.ini`**: Main configuration file (credentials, delays, API keys).
- **`proxies.txt`**: List of HTTP proxies.
- **`urls.txt`**: Seed list of target URLs.

### Data (`data/`)
- **`base.db`**: Primary SQLite database (Targets, Bonuses, Metrics).
- **`bonuses.csv`**: Flat-file export of scraped data.
- **`debug/`**: Storage for HTML snapshots of error pages.
- **`raw_responses/`**: Storage for full JSON API responses (when `--raw` is active).
- **`staging_urls.txt`**: Output for discovered URLs.
- **`temp_debug.html`**: Temporary file used for analyzing specific HTML snippets during debugging.

---

## 5. Documentation & Planning

### Documentation (`docs/`)
- **`CLI.md`**: User guide for command-line arguments.
- **`FEATURES.md`**: Technical breakdown of system capabilities.
- **`cliref.md`**: Detailed CLI reference.
- **`FAILURE_ANALYSIS.md`**: Troubleshooting guide for common errors.

### Project Management (`conductor/`)
- **`product.md`**: High-level product vision and goals.
- **`tracks.md`**: Index of development tracks (features/refactors).
- **`tracks/`**: Detailed implementation plans for specific features (e.g., Smart Deduplication, Web Dashboard).
- **`dev/`**: Archive of brainstorming plans and prototypes (e.g., `01_etc`, `03_workers`, `09_deduplication`).

---

## 6. Testing (`tests/`)

- **`test_deduplication.py`**: Unit tests for fuzzy matching logic.
- **`test_main_integration.py`**: Integration tests for the main scraping loop and DB interaction.
- **`test_proxy_db.py`**: Tests for proxy health tracking.
- **`test_auto_healing.py`**: Tests for the self-healing proxy logic.
- **`test_scheduler.py`**: Tests for the retest scheduling logic (Purgatory/Pruned cycles).
- **`test_audit_actions.py`**: Tests for the manual audit workflow actions.
- **`performance_db.py`**: Script to benchmark database query performance.
- **`verify_lifecycle.py`**: Verification script for site status transitions (Active -> Purgatory).