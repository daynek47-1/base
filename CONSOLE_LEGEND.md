# Console Status Legend

This document defines the fields in the single-line status updates produced by the scraper engine (e.g., `556 TIME🐌 ❌2 40 50 45 42 51 69% 20.3% 💎0|113 ⏱️ 0m00.000s 🌐zombies9.com`).

| Component | Example | Description |
| :--- | :--- | :--- |
| **Index** | `556` | The current site number being processed. |
| **Status** | `🐌TIME` | The HTTP status/result. Icon first, followed by text (e.g., `✅DONE`, `🐌TIME`, `👻E404`). |
| **Streak** | `❌02` | Current success/fail streak with leading zero for alignment. |
| **R5** | `40` | Success rate (%) over the last **5** attempts (Current Volatility). |
| **R10** | `50` | Success rate (%) over the last **10** attempts. |
| **R20** | `45` | Success rate (%) over the last **20** attempts. |
| **R50** | `42` | Success rate (%) over the last **50** attempts. |
| **R100** | `51` | Success rate (%) over the last **100** attempts (Baseline). |
| **Cumulative**| `69%` | Overall success rate for the entire session. |
| **Yield** | `20.3%` | **Value Yield**: `(Total Bonuses Found / Total Processed) * 100`. |
| **Bonuses** | `💎0\|113` | new bonuses greater than 0 | new bonuses greater than zero total this run. |
| **Timing** | `⏱️ 0m...` | Estimated time remaining (ETA). **Note:** This is the only field preceded by a visible space separator (after the emoji). |
| **Target** | `🌐zomb...` | The domain URL currently being scraped. |

### Layout Example
`556🐌TIME❌02 40 50 45 42 51 069% 20.3%💎0|113⏱️ 0m00.000s🌐zombies9.com`
*(Note: Spaces added after streak, between metrics, and after cumulative rate)*
