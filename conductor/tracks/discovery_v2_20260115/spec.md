# Specification: Discovery v2 (Recursive Crawling)

## Overview
Enhance the discovery pipeline by implementing a two-tier recursive crawler. The system will identify "Mirror Lists" based on specific Australian PayID keywords, isolate the relevant content containers, and extract mirrors using both standard link extraction and obfuscation-aware text scanning.

## Functional Requirements
### 1. Keyword-Driven Identification
- The crawler will search for pages containing the following high-value keywords:
    - `aussie payid casino`
    - `australian payid pokies`
    - `slots`
- A page is only considered a "Deep Crawl" candidate if at least one of these keywords is present in the text or title.

### 2. Recursive "Level 2" Crawling
- **Tier 1 (Seed):** Visit defined Seed URLs. Identify candidate "List Page" links.
- **Tier 2 (List Page):** Visit identified list pages. Search for mirrors within the relevant content container.
- **Limit:** Recursion is strictly capped at Level 2 to prevent infinite crawling.

### 3. Container-Based & Obfuscated Extraction
- **Container Isolation:** Identify the specific HTML block (e.g., `<article>`, `.forum-post`, `<table>`) that contains the target keywords.
- **Extraction Logic:**
    - Standard `href` link extraction.
    - Regex scanning for unlinked or obfuscated URLs (e.g., `example[.]com`, `site-a . com`).
- **Domain Filtering:** Exclude common non-casino domains (Social Media, Big Tech, Ad Networks) using a blacklist.

### 4. Workflow Integration
- **Output:** Extracted candidates must be added to a new file: `data/found_links.txt`.
- **Metadata:** Each entry should include the mirror URL and the `source_url` (where it was found) in a CSV-like format within the text file.

## Non-Functional Requirements
- **Performance:** Multi-threaded crawling to minimize latency.
- **Politeness:** Respect `robots.txt` and implement randomized delays between Tier 2 requests.

## Acceptance Criteria
- [ ] Crawler successfully identifies a list page based on specified keywords.
- [ ] Regex extraction finds unlinked "text" URLs on the list page.
- [ ] Found mirrors are correctly appended to `data/found_links.txt`.
- [ ] Recursion stops exactly at Level 2.

## Out of Scope
- Automated registration or login during discovery.
- Advanced AI-based content classification.
