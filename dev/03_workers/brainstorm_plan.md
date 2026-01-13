# Brainstorm: Feature 3 - Multi-Threaded Workers

## Objective
Enable parallel scraping of multiple sites to increase throughput.

## Technical Strategy
- **Worker Management:** Use `concurrent.futures.ThreadPoolExecutor`.
- **I/O Strategy:** 
  - Each thread writes to its own temporary CSV.
  - After all threads finish, merge temp files into the main CSV.
- **State Management:**
  - Thread-safe counters (index, successes, failures, total_bonuses) using `threading.Lock`.
  - Shared `ui.update` calls protected by a lock to prevent interleaved prints.
- **Database:** Standard SQLite file locking handles concurrency, but keep calls short.

## Challenges
- **UI:** Keeping the progress display clean while multiple threads report.
- **Proxies:** Each worker needs its own IP if possible (for now, assume session-based).
- **Graceful Shutdown:** Ensure temp files are merged even if a thread fails.

# Plan: Feature 3 - Workers

## Step 1: Thread-Safe I/O
- Update `io_manager.py` to allow writing to specific filenames.

## Step 2: Main Loop Refactoring
- Define a `process_site(url, account, worker_id)` function.
- Split `urls.txt` into chunks.
- Use `ThreadPoolExecutor`.

## Step 3: UI Thread Safety
- Add a lock to `ui.py`'s `update` function.

## Step 4: Finalization
- Implement a `merge_csvs(worker_ids)` function.
- Clean up temp files.
