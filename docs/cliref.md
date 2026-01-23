# Command Line Interface Reference

This document provides a comprehensive reference for all command-line arguments and flags available in the application's scripts.

## Main Scraper (`main.py`)

The primary entry point for the bonus scraping engine.

### Usage
```bash
python main.py [OPTIONS]
```

### Options

| Flag | Long Flag | Value | Description |
| :--- | :--- | :--- | :--- |
| `-h` | `--help` | N/A | Displays the help message. Combine with `--manual` for a verbose manual page. |
|      | `--manual`| N/A | Displays the verbose "man page" style help documentation. |
| `-v` | `--verbose`| `min`, `med`, `max` | **Verbosity Level**. Controls console output detail.<br>• `min`: (Default) Compact status codes.<br>• `med`: Error codes with descriptions.<br>• `max`: Full stack traces and debugging info. |
| `-r` | `--raw` | N/A | **Raw Mode**. Saves the full JSON response from the API to `data/raw_responses/`. Useful for debugging parsing logic. |
| `-s` | `--shuffle`| N/A | **Shuffle Mode**. Randomizes the order of tasks instead of using the priority engine. |

### Examples
```bash
# Standard run
python main.py

# Debug run with maximum verbosity and raw saving
python main.py -v max --raw

# Random exploration
python main.py --shuffle
```

---

## Global Search (`util/search.py`)

A utility to search the local database for specific bonuses or merchants.

### Usage
```bash
python util/search.py "QUERY" [--pv MIN_VALUE]
```

### Arguments

| Argument | Type | Description |
| :--- | :--- | :--- |
| `QUERY` | String | **Required**. The search term. Matches against Merchant Name or Bonus Name. |
| `--pv` | Float | **Optional**. Minimum Perceived Value threshold. Filters out low-value results. Default: `0`. |

### Examples
```bash
# Find all bonuses related to "welcome"
python util/search.py "welcome"

# Find high-value "spins" bonuses
python util/search.py "spins" --pv 10.0
```

---

## URL Discovery (`util/discover.py`)

A crawler that visits seed sites to find new casino URLs to add to the staging list.

### Usage
```bash
python util/discover.py
```

### Options
| Flag | Description |
| :--- | :--- |
| `-h`, `--help` | Display usage information. |

### Output
New URLs are appended to `data/staging_urls.txt` for review.
