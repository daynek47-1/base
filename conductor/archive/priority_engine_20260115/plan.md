# Plan: Priority Engine & Site Lifecycle (Purgatory/Pruned)

## Phase 1: Database Schema & Model Updates [checkpoint: 83b95f7]
- [x] Task: Create a migration script `util/migrate_health_columns.py` to add `status`, `failure_count`, `retest_count`, `username`, and `alts_tried` to the `discovered_urls` table. b2dbdd8
- [x] Task: Update `models.py` (or the relevant DB access layer in `db.py`) to include the new fields and default values. 83b95f7
- [x] Task: Write unit tests in `tests/test_db_schema.py` to verify the new columns exist and handle JSON/text for `alts_tried` correctly. 83b95f7
- [x] Task: Conductor - User Manual Verification 'Database Schema & Model Updates' (Protocol in workflow.md) 83b95f7

## Phase 2: Priority Engine - Active Site Ranking [checkpoint: ccbf91d]
- [x] Task: Write unit tests in `tests/test_priority_engine.py` for a new `get_next_urls` function that ranks sites by historical success. ccbf91d
- [x] Task: Implement the prioritization logic in `db.py` or `io_manager.py` using a query that favors domains with existing bonus records. ccbf91d
- [x] Task: Update the worker's URL fetching logic to use the new prioritized selection instead of simple FIFO. ccbf91d
- [x] Task: Conductor - User Manual Verification 'Priority Engine - Active Site Ranking' (Protocol in workflow.md) ccbf91d

## Phase 3: Lifecycle State Machine & Authentication Tracking [checkpoint: 4485791]
- [x] Task: Write tests for the state transition logic (e.g., `test_state_transitions.py`) covering Active -> Purgatory and Purgatory -> Pruned (with username exhaustion). 4485791
- [x] Task: Update `main.py` worker loop to catch scrape failures and increment `failure_count`. 4485791
- [x] Task: Implement the logic to attempt all `config.ini` usernames and record failures in `alts_tried`. 4485791
- [x] Task: Implement the transition to `purgatory` after 5 failures and `pruned` after 5 retests + exhaustion. 4485791
- [x] Task: Conductor - User Manual Verification 'Lifecycle State Machine & Authentication Tracking' (Protocol in workflow.md) 4485791

## Phase 4: Retest Scheduling Logic [checkpoint: 70f5b7f]
- [x] Task: Write tests for the retest scheduler in `tests/test_scheduler.py` to verify execution at the 5th and 125th cycles. 70f5b7f
- [x] Task: Implement a cycle counter in the main loop or `shared_state.py` to track scrape runs. 70f5b7f
- [x] Task: Integrate the "Retest All Purgatory" trigger on every 5th cycle. 70f5b7f
- [x] Task: Integrate the "Retest All Pruned" trigger on every 125th cycle. 70f5b7f
- [x] Task: Conductor - User Manual Verification 'Retest Scheduling Logic' (Protocol in workflow.md) 70f5b7f

## Phase 5: Verification & Optimization [checkpoint: 36366cf]
- [x] Task: Manual verification of the site lifecycle using a controlled set of failing URLs. 36366cf
- [x] Task: Verify that `active` sites are indeed being prioritized by checking logs/dashboard. 36366cf
- [x] Task: Run a performance check on the selection query with a simulated large dataset. 36366cf
- [x] Task: Conductor - User Manual Verification 'Verification & Optimization' (Protocol in workflow.md) 36366cf
