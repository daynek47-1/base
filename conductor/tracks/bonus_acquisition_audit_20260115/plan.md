# Implementation Plan: Bonus Acquisition Audit & Manual Research

## Phase 1: Database Schema & Core Data Access (TDD) [checkpoint: 915ac26]
- [x] Task: Create migration script to add `manual_verified_at` and `verification_status` to `bonuses` table.
- [x] Task: Implement TDD for `get_research_backlog()` in `db.py` to fetch "Cold" and "High Error" sites.
- [x] Task: Implement TDD for `update_verification_status()` to record audit results.
- [x] Task: Conductor - User Manual Verification 'Phase 1: Database Schema & Core Data Access' (Protocol in workflow.md)

## Phase 2: Research Dashboard UI (TUI/Web) [checkpoint: 58f644b]
- [x] Task: Scaffold the "Research" view in `app/interface/dashboard.py` (or equivalent UI file).
- [x] Task: Implement the "Backlog Table" with sorting by "Last Scraped" and "Error Count".
- [x] Task: Implement the "Audit Modal" to display URL details and verification checkboxes.
- [x] Task: Conductor - User Manual Verification 'Phase 2: Research Dashboard UI' (Protocol in workflow.md)

## Phase 3: Actionable Outcomes & Workflow Integration
- [~] Task: Implement TDD for "Parser Fix Needed" logic to export HTML and log diagnostic data.
- [ ] Task: Implement "Manual Overwrite" functionality in the UI to save user-provided bonus data.
- [ ] Task: Implement "URL Staging" shortcut to add discovered links to `data/staging_urls.txt`.
- [ ] Task: Conductor - User Manual Verification 'Phase 3: Actionable Outcomes & Workflow Integration' (Protocol in workflow.md)

## Phase 4: Verification & Polishing
- [ ] Task: Perform end-to-end testing of the manual audit flow.
- [ ] Task: Verify data persistence of manual overwrites across scraper cycles.
- [ ] Task: Final code cleanup and documentation update.
- [ ] Task: Conductor - User Manual Verification 'Phase 4: Verification & Polishing' (Protocol in workflow.md)
