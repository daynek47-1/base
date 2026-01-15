# Specification: Bonus Acquisition Audit & Manual Research Track

## Overview
This investigative R&D track aims to improve the accuracy and breadth of bonus acquisition by establishing a manual "double-checking" workflow. It addresses the issue of missed sites (like enjoy11aus and galaxy96au) and incorrect parsing by providing a structured way for a human to audit URLs, record findings in the database, and trigger corrective actions.

## Functional Requirements
- **Research Dashboard:** Implement a new view in the UI specifically for manual site auditing.
- **Database Schema Update:** Add `manual_verified_at` and `verification_status` columns to the main database to track progress.
- **Auditing Workflow:**
    - Display "Cold" sites (longest time since scrape) and "High Error" sites first.
    - Allow the user to verify: URL Accessibility, Parser Accuracy, and Bonus Existence.
- **Actionable Outcomes:**
    - **Parser Refactor Flag:** A button to generate a diagnostic report (including raw HTML) for sites with incorrect parsing.
    - **Manual Overwrite:** Ability to manually input correct bonus data to bypass/fix current scraper errors.
    - **URL Discovery:** A mechanism to add newly discovered URLs directly into the system's "staging" queue.

## Non-Functional Requirements
- **Performance:** The Research Dashboard should load site data efficiently even with a large backlog.
- **Data Integrity:** Manual overwrites must be clearly marked so they aren't accidentally wiped by the next automated scrape.

## Acceptance Criteria
- [ ] A "Research" tab exists in the dashboard.
- [ ] Database columns for manual verification are present and updated upon user audit.
- [ ] Users can trigger a "Parser Fix Needed" report from the UI.
- [ ] Newly manually added URLs appear in the system's staging workflow.

## Out of Scope
- Implementation of automated AI parsing logic.
- Broad external web crawling beyond the defined site list and manual discovery.
