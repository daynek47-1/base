# Initial Concept
A multi-threaded casino bonus scraper and analysis engine that discovers mirrors, extracts bonus data, and ranks them by "beatability" using a custom value algorithm.

# Product Vision
A comprehensive tool for identifying, extracting, and analyzing casino bonuses across a vast network of mirror sites, providing actionable insights for players, marketers, and analysts.

## Target Audience
- **Individual Players:** Seeking the highest value and most beatable bonuses.
- **Affiliate Marketers:** Monitoring mirror site networks and competitor promotions.
- **Data Analysts:** Researching trends in casino promotions and mathematical "toughness".

## Primary Goals
1. **Bonus Ranking:** Calculate and rank bonuses using a sophisticated Perceived Value (PV) algorithm to identify the best opportunities.
2. **Automated Discovery:** Continuously find and scrape new casino mirror URLs and their associated bonus data.
3. **Site Lifecycle Management:** Automatically track site health and manage transitions between Active, Purgatory, and Pruned states to ensure scraping efficiency.
4. **Auto-Healing Network:** Proactively maintain high availability by automatically rotating burned proxies and managing incremental cooling periods for unstable IPs.
5. **Manual Auditing & Research:** Provide a structured workflow for human verification of site accessibility and parser accuracy to close gaps in automated discovery.
6. **System Monitoring:** Maintain high availability and performance through real-time health and status monitoring.

## Key Features
- **Real-Time Dashboards:** Web-based monitoring and a rich Textual-based TUI (Terminal User Interface) providing live worker matrix, success/fail trend graphs, and system controls.
- **Manual Research Lab:** A dedicated auditing interface to review "cold" mirror URLs, mark them as verified or broken, and trigger parser refactors.
- **Advanced PV Algorithm:** A multi-factor mathematical formula to rank bonuses by amount, rollover requirements, and withdrawal limits.
- **Resilient Scraping Engine:** Multi-threaded workers with proxy rotation, session persistence, and smart deduplication to handle large-scale data extraction.
- **Active IP Defense:** Automated proxy rotation engine integrated with AbuseIPDB, featuring persistent health tracking and intelligent cooling cycles.
- **Priority Engine:** Intelligent URL selection that prioritizes successful domains and manages automated retests for failed mirrors.
