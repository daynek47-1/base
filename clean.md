# Project File Manifest

This document lists all files in the project recursively, providing a brief description of their purpose.

## Root Directory (`/`)

*   **`api.py`**: Defines API endpoints or client logic for external communication.
*   **`auth.py`**: Handles authentication logic, likely for the web dashboard or scraper access.
*   **`bundle.py`**: Script for bundling the application for distribution or deployment.
*   **`config.py`**: Manages configuration loading, validation, and access to settings.
*   **`crash.log`**: Log file recording details of application crashes.
*   **`db.py`**: Database connection management, session handling, and core database utilities.
*   **`deduplication.py`**: Implements logic to identify and remove duplicate entries (e.g., bonuses, casinos).
*   **`diagnose.py`**: Diagnostic script to check system health, dependencies, or configuration.
*   **`dictionary.md`**: Data dictionary or glossary defining terms and data structures used in the project.
*   **`error_definitions.py`**: Defines custom exception classes and error handling logic.
*   **`filter.py`**: Contains logic for filtering data (e.g., search results, database queries).
*   **`help.py`**: Implements the CLI help system or documentation generation.
*   **`io_manager.py`**: Manages input/output operations, possibly file I/O or console interaction.
*   **`LEGEND.md`**: Explains symbols, icons, or codes used in the application (likely the TUI).
*   **`main.py`**: The main entry point for the application.
*   **`models.py`**: Defines data models (likely ORM classes or Pydantic models).
*   **`network.py`**: Core networking logic, handling HTTP requests and connections.
*   **`network_health.py`**: Monitors and reports on the health of the network (proxies, connectivity).
*   **`parser.py`**: Logic for parsing external data (e.g., HTML scraping, log parsing).
*   **`requirements.txt`**: List of Python project dependencies.
*   **`research_threshold.py`**: Logic defining thresholds for research/scraping operations.
*   **`review.md`**: Notes, feedback, or output from a code review session.
*   **`scraper.log`**: Log file dedicated to scraper operations.
*   **`shared_state.py`**: Manages global or shared state across different modules.
*   **`simulate_ui_real.py`**: Script to simulate the UI with realistic data/conditions for testing.
*   **`temp_debug.html`**: Temporary HTML dump for debugging web rendering or scraping.
*   **`test_proxy.py`**: Utility script to verify proxy functionality.
*   **`ui.py`**: User Interface implementation (likely the Terminal User Interface).
*   **`web_server.py`**: Implementation of the embedded web server (likely Flask or FastAPI).
*   **`.gitignore`**: Git configuration to specify ignored files.
*   **`.claude/settings.local.json`**: Local configuration settings for the Claude AI environment.

## Conductor (`conductor/`)
*Project management and documentation engine.*

*   **`product.md`**: High-level product definition and vision.
*   **`product-guidelines.md`**: Guidelines and principles for product development.
*   **`tech-stack.md`**: Documentation of the chosen technology stack.
*   **`tracks.md`**: Registry of development "tracks" (feature branches or modules).
*   **`setup_state.json`**: State file tracking the setup process progress.

### Conductor Archive (`conductor/archive/`)
*Archived documentation for completed or obsolete tracks.*
*   **`bonus_acquisition_audit_20260115/`**: Docs for the bonus acquisition audit track.
*   **`console_ui_v2_20260115/`**: Docs for the Console UI v2 track.
*   **`ip_health_v2_20260115/`**: Docs for the IP Health v2 track.
*   **`priority_engine_20260115/`**: Docs for the Priority Engine track.

### Conductor Styleguides (`conductor/code_styleguides/`)
*   **`general.md`**: General coding standards.
*   **`html-css.md`**: HTML and CSS specific style guide.
*   **`javascript.md`**: JavaScript specific style guide.
*   **`python.md`**: Python specific style guide.

### Conductor Tracks (`conductor/tracks/`)
*Active development tracks containing specifications and plans.*
*   **`discovery_v2_20260115/`**: Docs for Discovery v2.
*   **`file_consolidation_20260122/`**: Docs for File Consolidation track.
*   **`smart_dedup_20260115/`**: Docs for Smart Deduplication track.
*   **`web_dashboard_v2_20260115/`**: Docs for Web Dashboard v2.

## Data (`data/`)
*Runtime data storage.*

*   **`base.db.bak`**: Backup of the main SQLite database.
*   **`staging_urls.txt`**: List of URLs used for staging or testing the scraper.
*   **`audit_reports/report_audit-test.com.html`**: Generated HTML audit report.

## Development (`dev/`)
*Development sandboxes, experiments, and feature-specific workspaces.*

### Misc (`dev/01_etc/`)
*   **`brainstorm_plan.md`**: General brainstorming notes.
*   **`design_system_review.md`**: Review of the design system.
*   **`icon_palette.py`**: Script to test or display UI icons.
*   **`layout_simulator.py`**: Tool to simulate TUI layouts.
*   **`layouts.md`**: Documentation of proposed or existing layouts.
*   **`value_reference.md`**: Reference for values/constants.

### Feature Tracks (`dev/XX_.../`)
*Each numbered directory represents a specific feature or experiment. Most contain:*
*   **`brainstorm_plan.md`**: Initial thoughts and planning.
*   **`review_output.log`**: Output logs from review scripts.
*   **`review_test.py`**: Test scripts specific to the feature.
*   *Note: `dev/09_deduplication/validate_performance.py` is a specific performance test for deduplication.*

*   **`02_expiration_tracker`**
*   **`03_workers`**
*   **`05_ip_health`**
*   **`06_global_search`**
*   **`07_session_persistence`**
*   **`08_priority_engine`**
*   **`09_deduplication`**
*   **`10_web_ui`**
*   **`11_discovery`**
*   **`12_smart_dedup_v2`** through **`31_registration_analysis`**: (Mostly placeholders or early stage plans).

## Documentation (`docs/`)
*   **`CLI.md`**: General CLI usage documentation.
*   **`cliref.md`**: CLI command reference.
*   **`decomposition.md`**: Notes on breaking down the system into components.
*   **`FEATURES.md`**: List of existing and planned features.
*   **`NEXT_PHASE.md`**: Roadmap for the next development phase.
*   **`PRIORITY_RANKING.md`**: Prioritized list of tasks/features.
*   **`source_code.md`**: Overview of the source code structure.
*   **`stats.md`**: Project statistics.

## Meta (`meta/`)
*   **`config.ini.example`**: Template for the application configuration file.

## Templates (`templates/`)
*   **`index.html`**: Main HTML template (likely for the web dashboard).

## Tests (`tests/`)
*   **`performance_db.py`**: Database performance tests.
*   **`test_audit_actions.py`**: Tests for audit-related actions.
*   **`test_auto_healing.py`**: Tests for self-healing mechanisms.
*   **`test_control_api.py`**: Tests for the control API.
*   **`test_db_schema.py`**: Tests verifying database schema integrity.
*   **`test_deduplication.py`**: Unit tests for deduplication logic.
*   **`test_discovery_v2.py`**: Tests for the discovery module.
*   **`test_filter_dedup.py`**: Tests for filtering and deduplication interaction.
*   **`test_main_dedup.py`**: Main integration tests for deduplication.
*   **`test_main_integration.py`**: Broad integration tests for the application.
*   **`test_priority_engine.py`**: Tests for the task priority engine.
*   **`test_proxy_db.py`**: Tests for proxy database storage.
*   **`test_research_db.py`**: Tests for research data storage.
*   **`test_scheduler.py`**: Tests for the task scheduler.
*   **`test_state_transitions.py`**: Tests for state machine transitions.
*   **`test_tui_scaffold.py`**: Tests for TUI scaffolding/rendering.
*   **`verify_healing.py`**: Script to verify healing logic in a live/mock env.
*   **`verify_lifecycle.py`**: Script to verify the application lifecycle.

## Utilities (`util/`)
*   **`analyze_custom_bonuses.py`**: Tool to analyze bonus data structures.
*   **`bundler.py`**: Utility for packaging/bundling.
*   **`discover.py`**: Standalone discovery tool.
*   **`export_history.py`**: Tool to export data history.
*   **`help.py`**: Helper functions or standalone help tool.
*   **`ingest_bonuses.py`**: Script for ingesting bonus data from external sources.
*   **`migrations.py`**: Database migration utilities.
*   **`proxy_tools.py`**: Helper functions for proxy management.
*   **`search.py`**: Search utility implementation.
*   **`seed_db.py`**: Script to populate the database with initial data.
*   **`web_server.py`**: (Possible duplicate or utility version) Web server module.

### GEP (`util/gep/`)
*Gene Expression Programming utilities.*
*   **`achievement_matrix.md`**: Documentation/matrix of GEP achievements.
*   **`combine_final_v2.py`**: Script to combine GEP results.
*   **`config_exponential.json`**: Config for exponential GEP strategy.
*   **`config_sigmoid.json`**: Config for sigmoid GEP strategy.
*   **`evolution_final_comparison_v2.md`**: Comparison of evolution results.
*   **`gep_config.json.example`**: Example GEP configuration.
