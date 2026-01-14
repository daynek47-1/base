# Product Guidelines

These guidelines define the aesthetic, functional, and architectural principles for the bonus scraper and analysis engine.

## Design Philosophy
- **Minimalist & Functional:** Prioritize speed and utility. Interfaces should favor high-density information display over decorative elements.
- **Technical & Data-Centric:** Emphasize precision and mathematical clarity. Documentation and UI should provide detailed insights into PV calculations and system states.

## User Interface & Experience (UX)
- **High-Density Information:** Dashboards should maximize the number of visible bonus records and system metrics without excessive whitespace.
- **Visual Status Cues:** Use standard color-coding (Green: Success/Healthy, Yellow: Warning/Expiring, Red: Failure/Blocked) for immediate recognition of system health and bonus urgency.
- **Live Transparency:** Provide real-time streaming of logs and worker statuses to give users immediate feedback on the scraping process.

## Architectural Principles
- **Modularity & Isolation:** Components like the scraper, PV engine, and web server must remain decoupled to ensure that a failure in one does not compromise the entire system.
- **Resilience & Fault Tolerance:** Implement robust error handling, automated session persistence, and state snapshotting to maintain stability during long-running operations.
- **Performance & Concurrency:** Optimize for multi-threaded execution and non-blocking I/O to handle high volumes of concurrent requests and data processing efficiently.
