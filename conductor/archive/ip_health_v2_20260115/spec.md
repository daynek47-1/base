# Specification: IP Health v2 (Auto-Healing Proxies)

## Overview
Transform the IP monitoring system from passive warnings into an active defense mechanism. The system will automatically rotate proxies when they are flagged as "Burned" (AbuseIPDB score > 50) and implement a persistent, incremental cooling period for failing IPs.

## Functional Requirements
### 1. Persistent Proxy Health Tracking
- **Database Table:** `proxy_health`
    - `proxy`: TEXT PRIMARY KEY (e.g., "1.2.3.4:8080")
    - `burn_count`: INTEGER (Number of times flagged as burned)
    - `last_burn_ts`: DATETIME (Timestamp of the most recent burn)
    - `status`: TEXT ('active', 'cooling', 'blacklisted')

### 2. Burn Check Logic
- Trigger a health check via AbuseIPDB **whenever a proxy is pulled from the pool** for a new scraping task.
- **Threshold:** Abuse Score > 50 = "Burned".

### 3. Auto-Healing & Rotation
- If a proxy is found to be "Burned":
    1.  Increment its `burn_count`.
    2.  Update `last_burn_ts`.
    3.  Calculate the cooling period: `burn_count * 12 hours`.
    4.  Set `status` to 'cooling' (or 'blacklisted' if `burn_count` exceeds a safety threshold, e.g., 10).
    5.  **Action:** Immediately discard the proxy and pull the next available "Active" or "Expired Cooling" proxy from the database.
    6.  Repeat until a healthy proxy is found or the pool is exhausted.

### 4. Pool Management
- Proxies in the `cooling` state are unavailable for use until `last_burn_ts + (burn_count * 12h) < current_ts`.
- The system must prioritize proxies that have never been burned or have the longest "clean" streak.

## Non-Functional Requirements
- **API Efficiency:** Optimize AbuseIPDB calls to avoid exceeding daily limits (cache results for 1 hour).
- **Concurrency:** Ensure the proxy rotation logic is thread-safe.

## Acceptance Criteria
- [ ] `proxy_health` table created and populated from `in/proxies.txt`.
- [ ] Scraper automatically replaces a burned proxy without user intervention.
- [ ] Cooling periods are accurately calculated and persisted across restarts.
- [ ] System pauses if no healthy or recovered proxies are available.

## Out of Scope
- Mobile/Airplane Mode toggling.
- Automated proxy sourcing (fetching new proxies from web).
