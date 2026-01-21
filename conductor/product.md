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
3. **Site Lifecycle & Priority:** Automatically manage site health (Active/Purgatory/Pruned) and prioritize successful domains for scraping.
4. **Auto-Healing Network:** Proactively maintain high availability via automated proxy rotation and intelligent cooling cycles.
5. **Data Integrity & Manual R&D:** Establish a "human-in-the-loop" audit workflow to verify data accuracy, import raw JSON, and investigate mirrors.
6. **System Monitoring:** Maintain performance through real-time health, latency, and progress tracking.

## Key Features
- **Multi-Lens Dashboards:** Web-based monitoring and a rich Textual TUI featuring a live worker matrix, trend graphs, and an interactive **Audit & Research** interface.
- **Advanced PV Algorithm:** A multi-factor mathematical formula to rank bonuses by amount, rollover requirements, and withdrawal limits.
- **Resilient Scraping Engine:** Multi-threaded workers with proxy rotation, session persistence, and smart deduplication to handle large-scale data extraction.
- **Active IP Defense:** Automated proxy rotation engine integrated with AbuseIPDB, featuring persistent health tracking and intelligent cooling cycles.
- **Priority Engine:** Intelligent URL selection that prioritizes successful domains and manages automated retests for failed mirrors.