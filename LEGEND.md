# CLI Legend

## **Primary Status Line**
`[Index][Status][Streak] [R5 R10 R20 R50 R100] [Cumul%] [Yield%]💎[Site|Total]⏱️ [ETA]🌐[URL]`

*   `[Index]`: **Site Index** - 3-digit number of the site (e.g., `556`). Turns green if bonuses are found.
*   `[Status]`: **Result** - Icon first, followed by HTTP status code or error name (e.g., `✅DONE`, `🐌TIME`, `👻E404`).
*   `[Streak]`: **Run Streak** - `✅XX` or `❌XX` indicating current consecutive success/fail count (fixed 2-digit).
*   `[R5...R100]`: **Moving Averages** - Five rolling success rates from short-term (5) to long-term (100). Displays `AA` if 100%.
*   `[Cumul%]`: **Session Rate** - Overall success percentage for the current session.
*   `[Yield%]`: **Value Rate** - (Total Bonuses / Sites Processed) * 100.
*   `💎[Site|Total]`: **Bonuses** - New bonuses found on this site / Total bonuses found this session.
*   `⏱️ [ETA]`: **Timing** - Estimated time remaining. The only field with a separator space (after the emoji).
*   `🌐 [URL]`: **Target** - The domain being processed (stripped of protocol/www).

## **Status Icons**
*   `✅ DONE` : Success (200 OK)
*   `👻 E404` : Not Found
*   `🚫 E403` : Forbidden / Blocked
*   `🐌 TIME` : Timeout / Lag (408/104)
*   `🚚 E301` : Redirect
*   `💥 E500` : Server Error
*   `💻 EXXX` : Other system/network errors
