# CLI Documentation

This document describes the command-line interface (CLI) for the application.

## Usage

```bash
python main.py [OPTIONS]
```

## Options

| Option | Short | Description |
| :--- | :--- | :--- |
| `--help` | `-h` | Display the help message and exit. |
| `--verbose [LEVEL]` | `-v [LEVEL]` | Set the output verbosity level. |
| `--raw` | `-r` | Save full raw API JSON responses. |
| `--shuffle` | `-s` | Force random task execution order. |

## Global Search (`search.py`)

Search through the database for bonuses using Full-Text Search (FTS5).

```bash
python search.py "query" [--pv MIN_PV]
```

- **query**: Search string (e.g., "welcome", "free spins").
- `--pv`: (Optional) Minimum Perceived Value threshold.

## URL Discovery (`discover.py`)

Crawl seed websites to find new casino URLs.

```bash
python discover.py
```

- **Output**: Saves new URLs to `data/staging_urls.txt`.

## Internal Modes (main.py)

- **Shuffle Mode**: Triggered by `-s`/`--shuffle` or randomly (10% chance). It randomizes the execution order instead of prioritizing high-value targets. This helps avoid "hotspots" and ensures broader coverage over time.


The `--verbose` (or `-v`) option controls the amount of detail printed to the console during execution.

- **min** (Default): Minimal output. Shows compact error codes (e.g., `E101`) and basic progress.
- **med**: Medium output. Shows error codes with brief descriptions (e.g., `E101: Server Offline`). This is the default if `-v` is used without a value.
- **max**: Maximum output. Shows detailed error messages and raw exception traces for debugging.

**Examples:**
```bash
python main.py -v min   # Explicitly set to minimum (same as default)
python main.py -v med   # Set to medium
python main.py -v       # Set to medium (implicit)
python main.py -v max   # Set to maximum
```

### Raw Response Saving

The `--raw` (or `-r`) option enables the saving of the full raw JSON response received from the API for each task.

- **Output Directory**: `data/raw_responses/`
- **Filename Format**: `YYYYMMDD_HHMMSS_{domain}.json`

**Example:**
```bash
python main.py --raw
```

## Combined Usage

You can combine options:

```bash
# Run with maximum verbosity and save raw responses
python main.py -v max -r
```
