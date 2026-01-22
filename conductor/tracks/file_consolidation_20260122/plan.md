# Implementation Plan: Unnecessary File Consolidation or Removal

## Phase 1: Discovery & Backup
- [x] Task: Identify all candidate files for removal in `dev/01_etc/`, `data/`, `util/gep/`, and `util/`.
- [x] Task: Create a pre-cleanup backup archive: `cleanup_backup_20260122.tar.gz`.
- [x] Task: Verify the contents of the backup archive to ensure safety.
- [x] Task: Conductor - User Manual Verification 'Discovery & Backup' (Protocol in workflow.md)

## Phase 2: Data & GEP Cleanup
- [x] Task: Present a dry-run list of proposed removals for `data/` and `util/gep/` to the user.
- [x] Task: Remove approved temporary CSV, JSON, and log artifacts from `data/`.
- [x] Task: Remove intermediate matrix outputs and temporary scripts from `util/gep/`.
- [x] Task: Conductor - User Manual Verification 'Data & GEP Cleanup' (Protocol in workflow.md)

## Phase 3: Dev & Util Consolidation
- [x] Task: Present a dry-run list of proposed removals/merges for `dev/01_etc/` and `util/`.
- [x] Task: Consolidate redundant layout simulators or utility snippets in `dev/01_etc/` into a single module.
- [x] Task: Delete legacy migration scripts and outdated utilities from `util/`.
- [x] Task: Conductor - User Manual Verification 'Dev & Util Consolidation' (Protocol in workflow.md)

## Phase 4: Final Verification
- [x] Task: Execute `python main.py -h` and run a sample scrape to ensure no broken dependencies.
- [x] Task: Verify that the directory structure is clean and only active tools remain.
- [x] Task: Conductor - User Manual Verification 'Final Verification' (Protocol in workflow.md)
