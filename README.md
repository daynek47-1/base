# Bonus Intelligence Engine (BIE)

A high-performance, multi-threaded casino bonus scraper and analysis engine designed for Android/Termux environments.

## Features
- **Multi-threaded Scraping:** Concurrent worker pool for high-throughput discovery.
- **Smart Deduplication:** Fuzzy matching and fingerprinting to identify identical bonuses across domains.
- **Self-Healing Proxies:** Automatic health monitoring and rotation via AbuseIPDB reputation checks.
- **Perceived Value (PV) Algorithm:** Ranks bonuses based on beatability and ROI.
- **Web Dashboard:** Real-time monitoring via FastAPI and WebSockets.
- **Persistence:** SQLite-backed state management with thread-safe operations and WAL mode enabled.

## Quick Start
1. **Configure:** Copy `meta/config.ini.example` to `in/config.ini` and fill in your credentials and API keys.
   - **SECURITY WARNING:** You MUST change the default `ui_user` and `ui_pass` in `in/config.ini` to secure your dashboard.
2. **Setup DB:** Initialize the database and seed URLs.
   ```bash
   python main.py --init
   ```
3. **Run:** Start the scraper.
   ```bash
   python main.py
   ```
4. **Dashboard:** Launch the web interface standalone.
   ```bash
   python main.py dash
   ```
   Then open `http://127.0.0.1:8000` in your browser.

## Security
- **Local Binding:** The web server binds to `127.0.0.1` by default.
- **Authentication:** Control API endpoints require Basic Auth. Default credentials are `admin:password`, which must be changed in `config.ini`.
- **Input Validation:** API configuration updates are strictly validated using Pydantic schemas.
- **Safe Serialization:** Uses JSON for session storage instead of Pickle to prevent RCE vulnerabilities.

## Directory Structure
- `in/`: Input configuration, proxies, and seed URLs.
- `data/`: SQLite database, CSV exports, and debug snapshots.
- `util/`: Maintenance, migration, and discovery tools.
- `docs/`: Technical references and audit reports.

## Architecture
- **`main.py`**: Core orchestrator and worker management.
- **`network.py`**: Resilient HTTP client with anti-bot bypass.
- **`db.py`**: Thread-local database interface.
- **`ui.py`**: Rich console interface.
- **`filter.py`**: Algorithm suite for PV and deduplication.

## License
Proprietary / Research Only.
