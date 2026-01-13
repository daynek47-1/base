# Brainstorm: Feature 1 - ETC

## Objective
Provide a live-updating countdown and finish timestamp for the scraping session.

## Core Logic
- **Sampling:** Track the duration of the last 10 successful scrapes.
- **Rolling Average:** Use `statistics.mean` on the sample window.
- **Delay Estimation:** Factor in `(MIN_DELAY + MAX_DELAY) / 2` for remaining sites.
- **Remaining Work:** `N (Total Sites) - idx (Current Index)`.
- **Formatting:** 
  - Countdown: `HH:MM:SS`
  - Finish Time: `HH:MM (GMT+11)`

## Integration Points
- `main.py`: Pass `start_time` and `N` to the UI.
- `ui.py`: Maintain a stateful list of durations.

## Edge Cases
- **First Scrape:** No average yet; use a default or estimate from delay.
- **Large Spikes:** One slow site shouldn't skew the whole estimate (handled by rolling window).
- **Rate Limiting:** If the script sleeps, the ETC must pause or adjust.

# Plan: Feature 1 - ETC

## Step 1: UI State Management
- Add a `deque` to `ui.py` with `maxlen=10` to store scrape durations.
- Add a `start_time` variable to track session beginning.

## Step 2: Implementation
- Modify `ui.update` to receive `elapsed` (time for the last site) and `start_time`.
- Calculate `avg_duration`.
- Calculate `rem_time = (avg_duration + avg_delay) * (N - idx)`.

## Step 3: Verification
- Run a simulated session with 5 URLs.
- Verify the countdown decreases linearly.
- Check GMT+11 timestamp accuracy.
