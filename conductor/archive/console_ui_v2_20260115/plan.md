# Plan: Console UI v2 (Textual TUI)

## Phase 1: Prototyping & Layout Selection [checkpoint: demo_ui_created]
- [x] Task: Create `demo_ui.py` using Textual to implement Layout Option A (Sidebar + Split Main).
- [x] Task: Update `demo_ui.py` to include Layout Option B (Tabbed Interface).
- [x] Task: Present the demo to the user for selection and feedback.
- [x] Task: Conductor - User Manual Verification 'Prototyping & Layout Selection' (Protocol in workflow.md)

## Phase 2: Core TUI Infrastructure [checkpoint: tui_core_impl]
- [x] Task: Create the main Textual App class `tui.py` based on the selected layout.
- [x] Task: Implement the `WorkerMatrix` widget (DataTable) with the required columns.
- [x] Task: Implement the `LogViewer` widget (Textual Log) and a custom logging handler to redirect Python logs to it.
- [x] Task: Conductor - User Manual Verification 'Core TUI Infrastructure' (Protocol in workflow.md)

## Phase 2.5: Visual Enhancements (Refinement) [checkpoint: tui_refined]
- [x] Task: Update `tui.py` to expand Worker Matrix columns with icons and rich data.
- [x] Task: Update `tui.py` to fix Worker Matrix to 5 rows (Local + 4 Proxies) and add pagination controls (placeholder).
- [x] Task: Add `Sparkline` widgets to the Sidebar for Success/Fail trends.
- [x] Task: Conductor - User Manual Verification 'Visual Enhancements' (Protocol in workflow.md)

## Phase 3: Integration with Main Loop [checkpoint: tui_integration]
- [x] Task: Refactor `main.py` to initialize the Textual App and run the scraper in a background thread.
- [x] Task: Update `wrk` in `main.py` to emit detailed status events (Status, Metrics, Network) to the UI bridge.
- [x] Task: Wire up the Sparklines to receive real-time data updates.
- [x] Task: Conductor - User Manual Verification 'Integration with Main Loop' (Protocol in workflow.md)

## Phase 4: Polish & System Controls [checkpoint: tui_polish_complete]
- [x] Task: Implement "Pause/Resume/Stop" buttons or keybindings in the TUI.
- [x] Task: Add aggregate statistics to the Sidebar.
- [x] Task: Verify handling of terminal resizing.
- [x] Task: Conductor - User Manual Verification 'Polish & System Controls' (Protocol in workflow.md)