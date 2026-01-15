# Plan: IP Health v2 (Auto-Healing Proxies)

## Phase 1: Database & Model Setup [checkpoint: db_proxy_health_ready]
- [x] Task: Create a migration script `util/migrate_proxy_health.py` to create the `proxy_health` table.
- [x] Task: Update `db.py` to include the `proxy_health` table in the `I()` initialization function.
- [x] Task: Write unit tests in `tests/test_proxy_db.py` to verify CRUD operations for proxy health and status.
- [x] Task: Conductor - User Manual Verification 'Database & Model Setup' (Protocol in workflow.md) 26953 (tests passed)

## Phase 2: Core Auto-Healing Logic [checkpoint: auto_healing_core_ready]
- [x] Task: Implement `get_next_healthy_proxy()` in a new or existing module (e.g., `network.py`) that queries the DB for available proxies, respecting cooling periods.
- [x] Task: Implement `mark_proxy_burned(proxy)` which calculates the incremental 12h cooling period and updates the DB.
- [x] Task: Write unit tests in `tests/test_auto_healing.py` to verify the cooling math and state transitions (Active -> Cooling -> Blacklisted).
- [x] Task: Conductor - User Manual Verification 'Core Auto-Healing Logic' (Protocol in workflow.md) 27057 (tests passed)

## Phase 3: AbuseIPDB Integration & Caching [checkpoint: abuseipdb_ready]
- [x] Task: Refactor the AbuseIPDB check in `network_health.py` to return a boolean "is_burned" based on the >50 threshold.
- [x] Task: Implement a simple file-based or DB-based cache for AbuseIPDB results (1-hour TTL) to save API credits.
- [x] Task: Update the proxy selection logic to trigger this check only when a proxy is "pulled" for use.
- [x] Task: Conductor - User Manual Verification 'AbuseIPDB Integration & Caching' (Protocol in workflow.md)

## Phase 4: Scraper Integration [checkpoint: scraper_healing_integrated]
- [x] Task: Refactor `main.py` and the `wrk` function to request a fresh proxy from the new engine instead of using a fixed list.
- [x] Task: Implement the "Immediate Rotation" loop: if a selected proxy fails the health check, automatically mark it burned and try the next one.
- [x] Task: Implement a "Pool Exhausted" exception that triggers a system-wide pause via `shared_state`.
- [x] Task: Conductor - User Manual Verification 'Scraper Integration' (Protocol in workflow.md)

## Phase 5: Verification & Polish [checkpoint: ip_health_v2_complete]
- [x] Task: Manual verification using a mock AbuseIPDB response to simulate proxy burning and rotation.
- [x] Task: Verify that cooling periods persist after a full application restart.
- [x] Task: Add a "Burned Proxies" count to the TUI Sidebar.
- [x] Task: Conductor - User Manual Verification 'Verification & Polish' (Protocol in workflow.md) 27640 (tests passed)
