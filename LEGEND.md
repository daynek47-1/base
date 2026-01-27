# CLI Legend

## **Primary Summary (Line 1)**
`[ProxyH][Count][H][S/F][H][Run%]💎[B>0Site/TB>0Run]✅[Status]⏱️ [Est. Duration/ETA]🌐[URL]`

*   `[ProxyH]`: **Proxy Health** - Quality of the proxy used.
*   `[Count]`: **Attempt Count** - The sequential number of this scrape attempt.
*   `[H]`: **Run Health** - Overall success rate of the current run.
*   `[S/F]`: **Success/Fail Count** - Successful and failed scrapes this run.
*   `[H]`: **Historical Health** - The historical success rate for this specific target.
*   `[Run%]`: **Run Percentage** - The exact success percentage of the run.
*   `💎[Bonuses/TotalBonusesRun]`: **Bonuses** - Bonuses found on this site / Total bonuses found this run.
*   `✅[StatusText]`: **Status** - The result of this specific scrape.
*   `⏱️[Est. Duration/ETA]`: **Timing** - Elapsed time / Estimated total duration @ ETA.
*   `🌐[URL]`: **Target URL** - The site that was scraped.

## **Performance & Diagnostics (Line 2 - Hidden in Compact Mode)**
*   `[CPU]`: **CPU Usage** - The current processor load (e.g., `🖥️65%`).
*   `💾[Mem]`: **Memory Usage** - RAM being consumed by the process (e.g., `💾812m`).
*   `📶[LatCurrent]/[LatAvg]`: **Latency** - Response time for this request vs. the average (e.g., `📶0.5/0.8`).
*   `🚀[ThruCurrent]/[ThruAvg]`: **Throughput** - Current scrapes per second vs. the average (e.g., `🚀8.1/7.5`).
*   `👷[Wid]`: **Worker ID** - The identifier for the specific thread that ran this scrape (e.g., `👷3`).
