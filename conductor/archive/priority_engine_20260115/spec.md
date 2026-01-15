# Specification: Priority Engine & Site Lifecycle (Purgatory/Pruned)

## Overview
Implement a priority-based URL selection engine that manages the lifecycle of scraped sites. This includes a state-machine logic for handling site failures by moving them through "Active", "Purgatory", and "Pruned" states. A key component is ensuring that all configured usernames are attempted before a site is finally moved to the "Pruned" state.

## Functional Requirements
### 1. Database Schema Updates
- **Table:** `discovered_urls`
    - Add `status` (TEXT): `active` (default), `purgatory`, `pruned`.
    - Add `failure_count` (INTEGER, default 0): Tracks consecutive failures in `active` state.
    - Add `retest_count` (INTEGER, default 0): Tracks consecutive failed retests in `purgatory` state.
    - Add `username` (TEXT, nullable): Stores the successfully validated username.
    - Add `alts_tried` (TEXT/JSON, default '[]'): Stores a JSON list of usernames that have failed authentication.

### 2. Priority Engine
- **Active Site Ranking:** Prioritize `active` sites that belong to domains/hosts with a history of successful bonus extraction.
- **Selection Logic:** Implement a mechanism to select the next "best" site to scrape based on historical success rates.

### 3. Lifecycle State Machine
- **Active -> Purgatory:**
    - A site is moved to `purgatory` after 5 consecutive failed scrape attempts.
- **Purgatory Retesting:**
    - Every 5th main scrape cycle, the system triggers a retest of **ALL** sites in `purgatory`.
    - **Username Exhaustion Strategy:** During a retest, the worker must attempt **ALL** configured usernames (from `config.ini`) that are not already in `alts_tried`.
- **Purgatory -> Active:**
    - If a login/scrape is successful with *any* username:
        - `status` -> `active`
        - `username` -> [Successful Username]
        - `failure_count` -> 0
        - `retest_count` -> 0
- **Purgatory -> Pruned:**
    - A site is moved to `pruned` ONLY if:
        1.  It has failed 5 consecutive retest cycles (retest_count >= 5).
        2.  **AND** All configured usernames have been recorded in `alts_tried` (i.e., we have run out of credentials to try).
- **Pruned Retesting:**
    - Every 125th main scrape cycle, retest **ALL** sites in `pruned` using all configured usernames.
    - If successful -> `active`.
    - If failed -> remains `pruned`.

## Non-Functional Requirements
- **Performance:** Database queries for URL selection must be optimized.
- **Resilience:** State transitions must be atomic.

## Acceptance Criteria
- [ ] Schema updated with `status`, `failure_count`, `retest_count`, `username`, `alts_tried`.
- [ ] Sites failing 5 times in a row move to `purgatory`.
- [ ] Purgatory retests try ALL remaining usernames in a single session.
- [ ] Sites move to `pruned` only after 5 failed retest cycles AND all usernames exhausted.
- [ ] Every 5th scrape cycle triggers Purgatory retest.
- [ ] Every 125th scrape cycle triggers Pruned retest.

## Out of Scope
- Automated proxy rotation management.
- UI for manual state override.
