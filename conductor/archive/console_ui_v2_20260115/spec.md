# Specification: Console UI v2 (Textual TUI)

## Overview
Replace the existing scrolling log output with a full-screen Terminal User Interface (TUI) using the **Textual** framework. The new UI will provide high-level visibility into the multi-threaded scraper, featuring a "Worker Matrix" to monitor individual threads, a real-time log viewer, and a sidebar for system controls and aggregate statistics.

## Functional Requirements
### 1. UI Layout
- **Sidebar (Left, 20%):** 
    - Aggregate stats (Total Success/Fail, Active Threads).
    - **Graphs:** Sparklines for "Success Rate (last 60s)" and "Latency".
    - System Controls (Pause/Stop).
- **Main Area (Right, 80%):** 
    - **Worker Matrix (Top):** Fixed height. Displays "Scraper 0" (Local) + 4 Proxy rows.
    - **Live Logs (Bottom):** Fills remaining vertical space.

### 2. Worker Matrix (DataTable)
- **Rows:** Fixed 5 rows initially (1 Local + 4 Proxies).
- **Pagination:** Support for "Pages" of workers (Future: 10/25 rows).
- **Columns (Rich Content & Icons):**
    - `ID`: e.g., "🏠 Local", "🤖 Proxy 1"
    - `Status`: Extensive iconography (🟢 Active, 🟡 Retry, 🔴 Error, ⚪ Sleep, 🔒 Auth, 💾 Saving).
    - `Target`: Domain + Path (truncated smart).
    - `Metrics`: "✅ 5 | ❌ 0 | ⏳ 1.2s" (Success/Fail/Elapsed).
    - `Network`: Proxy IP + Flag (if geo-located) + Latency.
    - `Details`: Current action description (e.g., "Extracting bonuses...").

### 3. Graphs & Visuals
- **Sparklines:** Real-time trend lines in the Sidebar for:
    - Successes/minute.
    - Failures/minute.
    - Average Latency.
- **Progress Bars:** Visual indicator for batch progress (if applicable).

### 4. Log Viewer
- Scrollable area filling the bottom half of the main screen.
- Color-coded log levels.

### 5. Integration
- Refactor `main.py` to launch the Textual `App`.
- Bridge state updates from `wrk` to UI via `call_from_thread`.

## Non-Functional Requirements
- **Performance:** UI updates must not block scraping.
- **Responsiveness:** Handle terminal resizing.

## Acceptance Criteria
- [ ] Worker Matrix shows 5 rows (Local + 4 Proxies).
- [ ] Matrix columns use rich icons and detailed stats.
- [ ] Sidebar includes at least 2 Sparkline graphs.
- [ ] Logs fill the remaining space.