# GEMINI.md - Bonus Intelligence Engine (BIE) Context

This document provides a comprehensive overview of the "Bonus Intelligence Engine" (BIE) project, derived from an analysis of its codebase and documentation. It serves as instructional context for interactions with the Gemini CLI agent.

## Project Overview

The Bonus Intelligence Engine (BIE) is a high-performance, multi-threaded Python application designed for scraping and analyzing casino bonuses, primarily targeting Android/Termux environments. Its core purpose is to discover, deduplicate, rank, and monitor casino bonuses based on their "Perceived Value" (PV) and Return on Investment (ROI). The project emphasizes efficiency, resilience, and security.

**Key Features:**
*   **Multi-threaded Scraping:** Utilizes a concurrent worker pool for efficient bonus discovery.
*   **Smart Deduplication:** Employs fuzzy matching and fingerprinting to identify unique bonuses across various domains.
*   **Self-Healing Proxies:** Integrates automatic proxy health monitoring and rotation, leveraging AbuseIPDB for reputation checks.
*   **Perceived Value (PV) Algorithm:** Ranks bonuses based on their beatability and potential ROI.
*   **Web Dashboard:** Provides real-time monitoring and control via a FastAPI and WebSockets-based interface.
*   **Persistence:** Manages state using an SQLite database with thread-safe operations and WAL mode enabled.

**Main Technologies:**
*   **Python:** Primary programming language.
*   **FastAPI:** For building the web dashboard and control API.
*   **Uvicorn:** ASGI server for FastAPI.
*   **WebSockets:** For real-time communication in the dashboard.
*   **SQLite:** For persistent data storage (`data/base.db`).
*   **requests, cloudscraper, aiohttp:** HTTP client libraries for scraping.
*   **BeautifulSoup4:** For HTML parsing.
*   **pydantic:** For data validation, especially in API configurations.
*   **configparser:** For handling `.ini` configuration files.

## Building and Running

The project is designed to run in a Python environment.

1.  **Dependencies:** Ensure you have Python 3.8+ installed. Install project dependencies using `pip`:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Configuration:** Copy the example configuration and populate it with your specific details and API keys.
    ```bash
    cp meta/config.ini.example in/config.ini
    # Edit in/config.ini to update credentials, API keys, and other settings.
    # IMPORTANT: Change default ui_user and ui_pass for security.
    ```
    Place target URLs in `in/urls.txt` and proxies in `in/proxies.txt`.

3.  **Database Setup:** Initialize the SQLite database:
    ```bash
    python main.py --init
    ```

4.  **Running the Scraper:** To start the bonus scraping and analysis engine:
    ```bash
    python main.py
    ```

5.  **Running the Web Dashboard:** To launch the real-time monitoring dashboard (accessible via `http://127.0.0.1:8000` by default):
    ```bash
    python main.py dash
    ```

## Development Conventions

*   **Configuration:** All dynamic settings are managed via `in/config.ini`. Avoid hardcoding sensitive information or frequently changed parameters directly in the code.
*   **Security:**
    *   Authentication for the web dashboard and control API is handled via Basic Auth; default credentials (`admin:password`) *must* be changed in `in/config.ini`.
    *   API configuration updates utilize Pydantic for strict input validation.
    *   Session storage uses JSON instead of Pickle to mitigate RCE vulnerabilities.
    *   The web server binds to `127.0.0.1` by default for local access.
*   **Code Structure:**
    *   `main.py`: Acts as the orchestrator.
    *   `network.py`: Handles resilient HTTP requests and anti-bot bypass.
    *   `db.py`: Provides the thread-local database interface.
    *   `ui.py`: Manages the rich console interface.
    *   `filter.py`: Contains algorithms for PV calculation and deduplication.
    *   `util/`: Houses various maintenance, migration, and discovery tools.
*   **Error Handling:** `crash.log` is used for logging runtime errors.
*   **Python Best Practices:** Adherence to common Python idioms and modular design.

## Directory Structure Overview

*   `./`: Core application files (Python scripts, main entry points).
*   `.gemini/`: Gemini CLI specific temporary files and configurations.
*   `data/`: Contains the SQLite database (`base.db`), CSV exports, and debug snapshots.
*   `dev/`: Development-related scripts and possibly older versions or experiments.
*   `docs/`: Documentation, technical references, and audit reports.
*   `in/`: Input files, including `config.ini`, `proxies.txt`, `urls.txt`, and credentials for scraping targets.
*   `meta/`: Metadata, including `config.ini.example`.
*   `templates/`: HTML templates for the web dashboard (e.g., `index.html`).
*   `tests/`: Unit and integration tests for various modules and functionalities.
*   `util/`: Utility scripts for maintenance, data export, discovery, etc.
