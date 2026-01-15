# Technology Stack

This document outlines the core technologies used in the bonus scraper and analysis engine.

## Core Language & Runtime
- **Python:** The primary language for scraping logic, data processing, and system management.

## Concurrency & Performance
- **Multi-threading:** Utilizes `ThreadPoolExecutor` from `concurrent.futures` for efficient parallel scraping of multiple sites.
- **Non-blocking I/O:** Optimized for high-volume network requests and database operations.

## Data Extraction & Networking
- **Requests & Cloudscraper:** Standard and specialized libraries for making resilient HTTP requests and bypassing basic bot protections.
- **Parsing (Regex & HTML):** Custom logic and potentially BeautifulSoup for extracting structured data from raw HTML and API responses.

## Data Storage & Persistence
- **SQLite:** A lightweight, self-contained database for bonus records, mirror URLs, and session states.
- **FTS5 (Full-Text Search):** Enabled for fast, global querying of the bonus database.
- **Diagnostic Reporting:** Automated export of raw HTML snapshots for manual parser debugging and refactoring.
- **Local Filesystem:** Used for CSV data exports, JSON configuration files, and raw response snapshots.

## User Interfaces
- **Web Dashboard:** A real-time monitoring interface served via a lightweight web server (e.g., Flask or FastAPI) using WebSockets.
- **Console TUI:** A full-screen Terminal User Interface built with the **Textual** framework, featuring multi-threaded worker monitoring, sparkline trend graphs, and interactive system controls.
- **Research Dashboard:** An integrated auditing module within the TUI for manual URL verification, status tracking, and manual data overwrites.
