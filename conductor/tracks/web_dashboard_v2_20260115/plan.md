# Plan: Web Dashboard v2 (Command & Control)

## Phase 1: Thread Control Infrastructure
- [ ] Task: Create a `shared_state.py` module to hold thread synchronization primitives (Pause Event, Stop Flag) to avoid circular imports between `main.py` and `web_server.py`.
- [ ] Task: Update `main.py` to check the shared state at the start of each worker loop iteration.
- [ ] Task: Update `web_server.py` to import the shared state and add API endpoints (`POST /api/control/pause`, `resume`, `stop`) that modify it.
- [ ] Task: Create a test script `tests/test_control_api.py` to verify the state changes via API.

## Phase 2: Frontend Controls
- [ ] Task: Modify `templates/index.html` to add a "Control Panel" section with Play/Pause/Stop buttons.
- [ ] Task: Implement JavaScript logic to send requests to the control API and update the button states based on the response.
- [ ] Task: Add a visual indicator for the current system state (e.g., "Status: PAUSED" in yellow).

## Phase 3: Configuration Management
- [ ] Task: Implement `GET /api/config` and `POST /api/config` in `web_server.py` to safely read/write `in/config.ini` using `configparser`.
- [ ] Task: Create a "Settings" modal or panel in `templates/index.html` with form fields for `MIN_DELAY`, `MAX_DELAY`, and `TO` (Timeout).
- [ ] Task: Implement the "Save" functionality that posts the new config and optionally triggers a "hot reload" (or just updates the live variables if possible).

## Phase 4: Verification & Polish
- [ ] Task: Manual verification of the full control loop (Pause -> Logs stop -> Resume -> Logs start).
- [ ] Task: Verify config changes persist after restart.
- [ ] Task: Conductor - User Manual Verification (Protocol in workflow.md)
