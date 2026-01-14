# Plan: Web Dashboard v2 (Command & Control) [checkpoint: 1951431]

## Phase 1: Thread Control Infrastructure
- [x] Task: Create a `shared_state.py` module to hold thread synchronization primitives (Pause Event, Stop Flag) to avoid circular imports between `main.py` and `web_server.py`. 92eb693
- [x] Task: Update `main.py` to check the shared state at the start of each worker loop iteration. 92eb693
- [x] Task: Update `web_server.py` to import the shared state and add API endpoints (`POST /api/control/pause`, `resume`, `stop`) that modify it. 92eb693
- [x] Task: Create a test script `tests/test_control_api.py` to verify the state changes via API. 92eb693

## Phase 2: Frontend Controls
- [x] Task: Modify `templates/index.html` to add a "Control Panel" section with Play/Pause/Stop buttons. 92eb693
- [x] Task: Implement JavaScript logic to send requests to the control API and update the button states based on the response. 92eb693
- [x] Task: Add a visual indicator for the current system state (e.g., "Status: PAUSED" in yellow). 92eb693

## Phase 3: Configuration Management
- [x] Task: Implement `GET /api/config` and `POST /api/config` in `web_server.py` to safely read/write `in/config.ini` using `configparser`. 92eb693
- [x] Task: Create a "Settings" modal or panel in `templates/index.html` with form fields for `MIN_DELAY`, `MAX_DELAY`, and `TO` (Timeout). 92eb693
- [x] Task: Implement the "Save" functionality that posts the new config and optionally triggers a "hot reload" (or just updates the live variables if possible). 92eb693

## Phase 4: Verification & Polish
- [x] Task: Manual verification of the full control loop (Pause -> Logs stop -> Resume -> Logs start). 1951431
- [x] Task: Verify config changes persist after restart. 1951431
- [x] Task: Conductor - User Manual Verification (Protocol in workflow.md) 1951431
