# Codebase Statistics & Evolution

## 1. Current File Sizes (Feature-Added Release)
| File | Lines (Normalized) | Responsibility |
|---|---|---|
| `main.py` | 15 | Orchestrator, Tqdm Loop, Multi-User Logic |
| `auth.py` | 9 | Login, Pickle Persistence, Session Mgmt |
| `api.py` | 1 | Endpoint Construction, Data Fetching |
| `config.py` | 1 | INI Parsing, Input Loading |
| `filter.py` | 1 | V14 Perceived Value Math |
| `io_manager.py`| 1 | File I/O (JSON/CSV), State Mgmt |
| `models.py` | 1 | Schema Definition, Normalization |
| `network.py` | 1 | Session Initialization, Headers |
| `parser.py` | 1 | HTML Parsing (Regex/Split) |
| **Total** | **31** | **Full Feature Set** |

*Note: Functional lines count (files without trailing newlines counted as 1).*

## 2. Historical Trajectory (The "Least Code" Curve)

The following graph illustrates the project's code volume over time, highlighting the dramatic reduction achieved through the "Strategist-Zero" protocol while actually **increasing** functionality in the final phase.

```ascii
LINES of CODE
  500 |  [450] Original Legacy
      |    |
  400 |    |
      |    |
  300 |    |
      |    |
  200 |    |      [180] Base (Single)
      |    |        |    [152] Decomposed (Ent.)
  100 |    |        |      |
      |    |        |      |
   50 |    |        |      |                        [31] Feature-Rich
      |    |        |      |                         |
   20 |    |        |      |        [21] Golfed      |
   10 |    |        |      |         |               |
    0 |____|________|______|_________|_______________|_____
       Phase 1  Phase 2  Phase 3  Phase 4         Phase 5
       Legacy   Strip    Decomp.  Golfing         Final
```

## 3. Analysis of Efficiency

*   **Compression Ratio:** 93% reduction from Legacy (450 -> 31 lines).
*   **Feature Density:** The final version includes 3 major features (Multi-User, Persistence, Visual Progress) that were *not* present in the 21-line "Golfed" version, costing only ~10 additional lines.
*   **Cost per Feature:** ~3.3 lines of code per major feature.

**Conclusion:**
The project successfully implemented the "Least Code / Max Impact" principle. We achieved a highly modular, readable (to the trained eye), and feature-rich scraper in roughly 30 lines of Python code.

## 4. File Size Footprint (Bytes)

| File | Size (Bytes) |
|---|---|
| `main.py` | 858 |
| `models.py` | 380 |
| `io_manager.py`| 372 |
| `filter.py` | 350 |
| `auth.py` | 344 |
| `config.py` | 259 |
| `network.py` | 203 |
| `api.py` | 187 |
| `parser.py` | 135 |
| **Total** | **3,088 bytes (~3 KB)** |

*Observation: The entire logic of the scraper fits within 3 KB, which is smaller than a standard website favicon.*

## 5. Update [2026-01-08] - Persistence Layer Expansion

Added `db.py` for robust SQLite handling and refined `main.py` / `io_manager.py`.

| File | Lines | Size (Bytes) |
|---|---|---|
| `main.py` | 15 | 930 |
| `auth.py` | 9 | 344 |
| `db.py` | 3 | 702 |
| `io_manager.py`| 3 | 340 |
| `models.py` | 1 | 380 |
| `filter.py` | 1 | 350 |
| `config.py` | 1 | 259 |
| `network.py` | 1 | 203 |
| `api.py` | 1 | 187 |
| `parser.py` | 1 | 135 |
| **Total** | **36** | **3,830 (~3.7 KB)** |
