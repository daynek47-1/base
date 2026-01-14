# 💎 Exhaustive Premium Feature Roadmap & Technical Fact Sheets

This document provides the complete, non-truncated technical breakdown for all 26 ranked features. Each entry is presented as a high-fidelity "Fact Sheet Card" with exhaustive metrics, descriptions, and resource requirements.

---

## 🏆 Rank 01 — Database Deduplication (Feature 9)
> **"The Integrity Engine"**
> *Eliminates redundant entries across mirror sites using SHA-256 fingerprinting.*

### 📊 Vital Metrics
| Metric | Score | Percentile | Justification |
| :--- | :---: | :---: | :--- |
| **Ease (E)** | `08` | 80% | Uses standard library hashing; logic is straightforward. |
| **Feasibility (F)** | `10` | 100% | SQLite handles primary key and unique constraints natively. |
| **Utility (U)** | `10` | 100% | Prevents data bloat and skewed session analytics. |
| **Interoperability (I)** | `09` | 84% | Requires modification of core saving logic in `db.py`. |
| **Modularity (M)** | `08` | 65% | Can be tested independently of the scraping loop. |
| **UX Improvement** | `06` | 26% | Backend-heavy; users see "cleaner" data but no new UI. |
| **Reliability (R)** | `09` | 80% | Extremely stable once the hashing key is defined. |

**Weighted Total:** `8.65`

### 📝 Technical Description
In the casino industry, operators frequently launch "mirror" or "sister" sites that share the exact same promotional backend. Without this feature, the database would be flooded with redundant entries, making historical analysis impossible.

This feature implements a "Fingerprinting" algorithm using SHA-256 hashing. By concatenating normalized bonus strings (name, amount, currency, and wagering requirements), the system generates a unique ID for the offer itself. When a match is found, the system updates a many-to-many relationship in the SQL database, linking the new URL to the existing "Master Bonus" record.

### 🛠️ Resource Requirements
*   **Python Libraries:** `hashlib`, `sqlite3`, `pydantic`.
*   **Termux Packages:** `sqlite`.
*   **Target Files:** `db.py`, `models.py`, `io_manager.py`.

---

## 🚀 Rank 02 — Scraping Priority Engine (Feature 8)
> **"The Strategic Navigator"**
> *Reorders the target queue based on historical Perceived Value (PV).*

### 📊 Vital Metrics
| Metric | Score | Percentile | Justification |
| :--- | :---: | :---: | :--- |
| **Ease (E)** | `07` | 61% | Requires complex SQL sorting logic and value weighting. |
| **Feasibility (F)** | `10` | 100% | Data for prioritization is already being collected. |
| **Utility (U)** | `10` | 100% | Ensures high-value data is captured first in every session. |
| **Interoperability (I)** | `09` | 84% | Plugs directly into the `urls.txt` parsing stage. |
| **Modularity (M)** | `08` | 65% | Can be run as a standalone pre-processor script. |
| **UX Improvement** | `05` | 15% | Subtle impact; user only notices reordered output. |
| **Reliability (R)** | `09` | 80% | High impact on session ROI and data survival. |

**Weighted Total:** `8.40`

### 📝 Technical Description
The Scraping Priority Engine shifts the project from a sequential task-runner to an intelligent acquisition system. By analyzing historical yields in the `b` (bonuses) and `t` (merchants) tables, the engine calculates a "Site Value Score."

Before the main loop begins, the URL list is sorted. Sites that are currently "hot" or historically reliable are moved to the top. This ensures that in the event of an IP block or crash, the most valuable data has already been captured. It also includes a "Discovery Mode" to ensure new sites are occasionally prioritized to prevent stale data.

### 🛠️ Resource Requirements
*   **Python Libraries:** `pandas`, `numpy`, `sqlite3`.
*   **Core Files:** `filter.py`, `main.py`, `config.py`.

---

## ⏱️ Rank 03 — Estimated Time to Completion - ETC (Feature 1)
> **"The Session Clock"**
> *A rolling-window predictor for scraper session duration.*

### 📊 Vital Metrics
| Metric | Score | Percentile | Justification |
| :--- | :---: | :---: | :--- |
| **Ease (E)** | `09` | 100% | Simple math; rolling average of timestamps. |
| **Feasibility (F)** | `10` | 100% | No external APIs or heavy dependencies required. |
| **Utility (U)** | `07` | 38% | High operational value for long-running sessions. |
| **Interoperability (I)** | `09` | 84% | Minimal hooks into the main loop required. |
| **Modularity (M)** | `09` | 88% | Isolated logic in a separate helper function. |
| **UX Improvement** | `10` | 100% | Eliminates the 'black box' feel of long sessions. |
| **Reliability (R)** | `06` | 15% | Accuracy is sensitive to sudden network fluctuations. |

**Weighted Total:** `8.35`

### 📝 Technical Description
The ETC module tracks the "Wall Clock Time" of the last 10 successful scrapes and uses a rolling window average to predict the remaining duration of the session. It factors in the `MIN_DELAY` and `MAX_DELAY` from the user configuration.

The output is displayed in the CLI as a dual metric: "Time Remaining" (countdown) and "Estimated Finish" (timestamp in GMT+11). It also logs active URL counts and success rates to metadata for performance benchmarking.

### 🛠️ Resource Requirements
*   **Python Libraries:** `time`, `datetime`, `statistics`.
*   **UI Components:** `rich.console`, `ui.py`.

---

## 🔑 Rank 04 — Auto-Login Session Persistence (Feature 7)
> **"The Stealth Handler"**
> *Caches and reuses session tokens to minimize the bot footprint.*

### 📊 Vital Metrics
| Metric | Score | Percentile | Justification |
| :--- | :---: | :---: | :--- |
| **Ease (E)** | `07` | 61% | Requires robust serialization of session objects. |
| **Feasibility (F)** | `10` | 100% | Requests library natively supports CookieJars. |
| **Utility (U)** | `09` | 80% | Dramatically reduces risk of login-based bans. |
| **Interoperability (I)** | `09` | 84% | Sits between `auth.py` and `network.py`. |
| **Modularity (M)** | `07` | 38% | Deeply tied to the network request cycle. |
| **UX Improvement** | `05` | 15% | Faster sessions but no direct UI change. |
| **Reliability (R)** | `10` | 100% | The most reliable way to maintain session health. |

**Weighted Total:** `8.20`

### 📝 Technical Description
By caching session cookies and tokens in `io_manager.py` with a configurable TTL, the scraper bypasses the login flow for sites on repeated runs. This drastically reduces the number of POST requests sent to sensitive `/login` endpoints, making the activity indistinguishable from a returning human user.

### 🛠️ Resource Requirements
*   **Python Libraries:** `pickle`, `json`.
*   **Packages:** `requests` (CookieJar).
*   **Core Files:** `network.py`, `io_manager.py`.

---

## 🔍 Rank 05 — Global Search in Dashboard (Feature 6)
> **"The Knowledge Base"**
> *High-speed fuzzy searching across thousands of historical records.*

### 📊 Vital Metrics
| Metric | Score | Percentile | Justification |
| :--- | :---: | :---: | :--- |
| **Ease (E)** | `08` | 80% | FTS5 in SQLite makes fuzzy search very easy to code. |
| **Feasibility (F)** | `10` | 100% | Standard SQLite extension; no extra binaries. |
| **Utility (U)** | `08` | 54% | Critical for finding specific offers in large datasets. |
| **Interoperability (I)** | `09` | 84% | Integrates with existing DB schemas easily. |
| **Modularity (M)** | `10` | 100% | Completely standalone data-lookup utility. |
| **UX Improvement** | `07` | 46% | Adds significant interactive power to the dashboard. |
| **Reliability (R)** | `07` | 34% | Speed depends on index size and query complexity. |

**Weighted Total:** `8.15`

### 📝 Technical Description
Implements an FTS5 (Full-Text Search) virtual table in SQLite, indexing all bonus names and raw JSON keys. This allows for lightning-fast querying (e.g., searching for "reload" or "wagering < 35x") directly from the command line, with results displayed in a formatted table.

### 🛠️ Resource Requirements
*   **Database:** `sqlite3` (FTS5 enabled).
*   **Formatters:** `tabulate` or `rich.table`.
*   **Core Files:** `db.py`, `ui.py`.

---

## 🏥 Rank 06 — IP Health Dashboard (Feature 5)
> **"The Shield"**
> *Real-time IP reputation checks to prevent 'dirty' session failures.*

### 📊 Vital Metrics
| Metric | Score | Percentile | Justification |
| :--- | :---: | :---: | :--- |
| **Ease (E)** | `07` | 61% | Requires managing external API keys and JSON parsing. |
| **Feasibility (F)** | `09` | 80% | Depends on external API uptime and free-tier limits. |
| **Utility (U)** | `08` | 54% | Prevents wasted sessions on flagged IPs. |
| **Interoperability (I)** | `08` | 61% | Checks run before the main loop starts. |
| **Modularity (M)** | `09` | 88% | Independent module used at startup. |
| **UX Improvement** | `09` | 84% | Visual health badge adds professional feedback. |
| **Reliability (R)** | `09` | 80% | Highly reliable indicator of session success probability. |

**Weighted Total:** `8.15`

### 📝 Technical Description
Queries public reputation APIs (AbuseIPDB, IPQS) before a session begins. Displays a "Green/Red" health badge in Termux. If the IP is blacklisted, the scraper can auto-abort to prevent account flags and wasted resources.

### 🛠️ Resource Requirements
*   **APIs:** `AbuseIPDB`, `IPQualityScore`.
*   **Libraries:** `requests`.
*   **Core Files:** `ui.py`, `network.py`.

---

## 📦 Rank 07 — Multi-File Chunking (Feature 26)
> **"The Volume Splitter"**
> *Manages massive matrix datasets by splitting them into manageable parts.*

### 📊 Vital Metrics
| Metric | Score | Percentile | Justification |
| :--- | :---: | :---: | :--- |
| **Ease (E)** | `09` | 100% | Straightforward file-handling logic. |
| **Feasibility (F)** | `10` | 100% | Standard file I/O operations. |
| **Utility (U)** | `06` | 11% | Only needed for very large achievement matrices. |
| **Interoperability (I)** | `09` | 84% | Integrates into the final stage of `gep.py`. |
| **Modularity (M)** | `10` | 100% | Standalone file post-processor. |
| **UX Improvement** | `07` | 46% | Prevents app crashes when viewing results. |
| **Reliability (R)** | `09` | 80% | Robustly handles large data without memory errors. |

**Weighted Total:** `8.15`

### 📝 Technical Description
Automatically splits matrix output into 10,000-row chunks saved in a dedicated directory. Generates a `master_index.md` for navigation. Essential for handling matrices that would otherwise crash Markdown editors or web browsers.

### 🛠️ Resource Requirements
*   **Libraries:** `os`, `math`.
*   **Core Files:** `util/gep.py`.

---

## 📉 Rank 08 — Custom Pacing Curves (Feature 23)
> **"The Human Emulator"**
> *Mimics natural browsing patterns to evade behavioral bot detection.*

### 📊 Vital Metrics
| Metric | Score | Percentile | Justification |
| :--- | :---: | :---: | :--- |
| **Ease (E)** | `07` | 61% | Requires implementing non-linear math functions. |
| **Feasibility (F)** | `10` | 100% | Python's `random` and `numpy` handle this natively. |
| **Utility (U)** | `08` | 54% | Significant improvement in long-term stealth. |
| **Interoperability (I)** | `09` | 84% | Modifies the core `sleep` logic in the main loop. |
| **Modularity (M)** | `08` | 65% | Can be swapped as different timing profiles. |
| **UX Improvement** | `06` | 26% | Invisible to the user; impacts timing only. |
| **Reliability (R)** | `09` | 80% | Greatly reduces risk of behavioral flagging. |

**Weighted Total:** `8.05`

### 📝 Technical Description
Replaces static delays with Gaussian (bell-curve) pacing models. Includes "Focused" and "Contemplative" profiles. The system automatically throttles delays upon detecting 403 blocks to cool down the connection.

### 🛠️ Resource Requirements
*   **Libraries:** `random`, `numpy` (for probability curves).
*   **Core Files:** `config.py`, `main.py`.

---

## 🔄 Rank 09 — Matrix Transposition (Feature 24)
> **"The Intersection Map"**
> *Visualizes Set A vs Set B in a horizontal grid layout.*

### 📊 Vital Metrics
| Metric | Score | Percentile | Justification |
| :--- | :---: | :---: | :--- |
| **Ease (E)** | `08` | 80% | Simple 2D array transformation. |
| **Feasibility (F)** | `10` | 100% | Standard list comprehension / matrix logic. |
| **Utility (U)** | `07` | 38% | Great for visualizing tier overlaps. |
| **Interoperability (I)** | `08` | 61% | Alternative output mode for `gep.py`. |
| **Modularity (M)** | `10` | 100% | Purely an output-formatting utility. |
| **UX Improvement** | `08` | 65% | Much easier to read than long vertical lists. |
| **Reliability (R)** | `08` | 54% | No impact on system stability. |

**Weighted Total:** `8.05`

### 📝 Technical Description
Adds a structural transformation to the `gep.py` output. Maps Set A to rows and Set B to columns, creating a "Level Grid." Includes "Intersection Symbols" for cells where high-tier achievements meet.

### 🛠️ Resource Requirements
*   **Libraries:** `itertools`.
*   **Output:** Markdown or HTML.
*   **Core Files:** `util/gep.py`.

---

## 🩹 Rank 10 — Self-Healing Connectivity (Feature 17)
> **"The Auto-Repair"**
> *Autonomous recovery from network drops and IP blocks.*

### 📊 Vital Metrics
| Metric | Score | Percentile | Justification |
| :--- | :---: | :---: | :--- |
| **Ease (E)** | `05` | 30% | Requires handling OS-level commands (Airplane mode/VPN). |
| **Feasibility (F)** | `08` | 54% | Depends on Termux permissions and Android version. |
| **Utility (U)** | `09` | 80% | Essential for truly unattended sessions. |
| **Interoperability (I)** | `07` | 38% | Hooks into Exception handlers across the app. |
| **Modularity (M)** | `08` | 65% | Can be isolated in a dedicated network restarter. |
| **UX Improvement** | `06` | 26% | Not visible unless a reset is happening. |
| **Reliability (R)** | `10` | 100% | Critical for finishing 1000+ site sessions. |

**Weighted Total:** `7.65`

### 📝 Technical Description
Monitors success rates in real-time. If 3 consecutive failures occur, it triggers a recovery sequence: 60s wait -> Proxy rotation -> Termux VPN/Airplane mode toggle. Logs all healing actions for audit.

### 🛠️ Resource Requirements
*   **Libraries:** `subprocess`, `time`.
*   **Core Files:** `network.py`, `main.py`.

---

## ⏳ Rank 11 — Bonus Expiration Tracker (Feature 2)
> **"The Urgency Alert"**
> *Identifies and prioritizes bonuses with upcoming end dates.*

### 📊 Vital Metrics
| Metric | Score | Percentile | Justification |
| :--- | :---: | :---: | :--- |
| **Ease (E)** | `06` | 46% | NLP / Regex parsing of date strings is brittle. |
| **Feasibility (F)** | `08` | 54% | Standard date libraries handle most formats. |
| **Utility (U)** | `08` | 54% | Helps users claim bonuses before they vanish. |
| **Interoperability (I)** | `08` | 61% | Affects the PV calculation engine. |
| **Modularity (M)** | `07` | 38% | Tied into the parser and filter modules. |
| **UX Improvement** | `07` | 46% | Adds 'Urgent' flags to the dashboard. |
| **Reliability (R)** | `08` | 54% | Depends on merchant T&C formatting consistency. |

**Weighted Total:** `7.55`

### 📝 Technical Description
Scans bonus text for keywords like "Valid until". Calculates expiration in GMT+11. Marks bonuses in the DB as "Urgent" if they expire within 48 hours, affecting the Perceived Value calculation.

### 🛠️ Resource Requirements
*   **Libraries:** `re`, `dateutil`.
*   **Core Files:** `parser.py`, `filter.py`.

---

## 🗄️ Rank 12 — CSV to SQL Bridge (Feature 21)
> **"The Relational Link"**
> *Syncs flat-file results into a structured SQL environment.*

### 📊 Vital Metrics
| Metric | Score | Percentile | Justification |
| :--- | :---: | :---: | :--- |
| **Ease (E)** | `06` | 46% | Requires careful schema mapping and sync logic. |
| **Feasibility (F)** | `09` | 80% | SQLite and CSV libraries are native and stable. |
| **Utility (U)** | `08` | 54% | Best of both worlds: portability + query power. |
| **Interoperability (I)** | `07` | 38% | Hooks into the final I/O stage of the scraper. |
| **Modularity (M)** | `09` | 88% | Can be used as an post-session export tool. |
| **UX Improvement** | `06` | 26% | Backend benefit; allows for better dashboarding. |
| **Reliability (R)** | `08` | 54% | Risk of sync conflicts if the CSV is edited manually. |

**Weighted Total:** `7.45`

### 📝 Technical Description
Implements a two-way sync between `results.csv` and the SQLite database. Stores raw data in `JSONB` format for future analysis. Handles automatic schema updates when new scraper fields are added.

### 🛠️ Resource Requirements
*   **Libraries:** `csv`, `sqlite3`.
*   **Core Files:** `io_manager.py`, `db.py`.

---

## 📈 Rank 13 — Z-Pattern Logic (Feature 25)
> **"The Achievement Weaver"**
> *Non-linear matrix generation for natural distribution.*

### 📊 Vital Metrics
| Metric | Score | Percentile | Justification |
| :--- | :---: | :---: | :--- |
| **Ease (E)** | `07` | 61% | Requires re-working the nested loop logic. |
| **Feasibility (F)** | `10` | 100% | No external requirements; pure logic change. |
| **Utility (U)** | `06` | 11% | Specific to achievement matrix aesthetics. |
| **Interoperability (I)** | `07` | 38% | Modifies the core generation engine in `gep.py`. |
| **Modularity (M)** | `10` | 100% | Completely contained within the matrix utility. |
| **UX Improvement** | `08` | 65% | Makes results feel less 'mechanical' and more diverse. |
| **Reliability (R)** | `07` | 34% | High; logic is predictable and stable. |

**Weighted Total:** `7.35`

### 📝 Technical Description
Alternates the generation direction for different emoji sets (Set A forward, Set B backward). Prevents "clumping" of high-tier items and provides a more diverse spread of results in the early rows of the file.

### 🛠️ Resource Requirements
*   **Libraries:** `itertools`.
*   **Core Files:** `util/gep.py`.

---

## 📡 Rank 14 — Real-time Log Streaming (Feature 14)
> **"The Remote Eye"**
> *Streams CLI events to external mobile-friendly monitors.*

### 📊 Vital Metrics
| Metric | Score | Percentile | Justification |
| :--- | :---: | :---: | :--- |
| **Ease (E)** | `06` | 46% | Requires handling webhooks and async network calls. |
| **Feasibility (F)** | `09` | 80% | Depends on third-party service stability. |
| **Utility (U)** | `07` | 38% | Great for monitoring Termux from a phone. |
| **Interoperability (I)** | `08` | 61% | Hooks into the existing logging/UI update cycle. |
| **Modularity (M)** | `09` | 88% | Can be toggled on/off as an optional plugin. |
| **UX Improvement** | `08` | 65% | Remote notifications are a major UX win. |
| **Reliability (R)** | `06` | 15% | Fails if the external service or internet drops. |

**Weighted Total:** `7.30`

### 📝 Technical Description
Pushes every event (success, fail, high-PV found) to a service like Logsnag or Better Stack. Enables full data payload monitoring and status notifications on mobile devices without SSH access.

### 🛠️ Resource Requirements
*   **Services:** `Logsnag` or `Better Stack`.
*   **Libraries:** `requests`.

---

## 🕰️ Rank 15 — Historical Trend Analysis (Feature 16)
> **"The Generosity Tracker"**
> *Monitors merchant reward inflation or depreciation over time.*

### 📊 Vital Metrics
| Metric | Score | Percentile | Justification |
| :--- | :---: | :---: | :--- |
| **Ease (E)** | `05` | 30% | Requires heavy SQL time-series queries. |
| **Feasibility (F)** | `08` | 54% | Depends on having months of historical data. |
| **Utility (U)** | `09` | 80% | Invaluable for identifying market shifts. |
| **Interoperability (I)** | `08` | 61% | Reads from existing DB tables. |
| **Modularity (M)** | `06` | 15% | Deeply tied to the DB and filter logic. |
| **UX Improvement** | `07` | 46% | Trend icons add depth to the dashboard. |
| **Reliability (R)** | `07` | 34% | Stable, but requires data volume to be accurate. |

**Weighted Total:** `7.25`

### 📝 Technical Description
Calculates a 6-month moving average of Perceived Value for each merchant. Alerts the user if a site drops significantly below its average, indicating a tightening of T&Cs or a decrease in bonus value.

### 🛠️ Resource Requirements
*   **Libraries:** `sqlite3`, `pandas`.
*   **Core Files:** `db.py`, `filter.py`.

---

## 📊 Rank 16 — Terminal Live View (Feature 22)
> **"The Scraper Dashboard"**
> *An interactive htop-style view of all active scraping vitals.*

### 📊 Vital Metrics
| Metric | Score | Percentile | Justification |
| :--- | :---: | :---: | :--- |
| **Ease (E)** | `05` | 30% | Complex terminal layout management required. |
| **Feasibility (F)** | `08` | 54% | Rich library makes this much easier. |
| **Utility (U)** | `06` | 11% | Purely a monitoring/UX improvement. |
| **Interoperability (I)** | `07` | 38% | Replaces the current `ui.py` logic. |
| **Modularity (M)** | `07` | 38% | Tied to the main loop's update cycle. |
| **UX Improvement** | `10` | 100% | Stunning professional CLI look. |
| **Reliability (R)** | `07` | 34% | Can be slow on low-end Termux environments. |

**Weighted Total:** `7.05`

### 📝 Technical Description
Transforms the CLI into a dynamic interactive dashboard. Reserves screen space for worker stats, IP Health, and a live-updating PV graph. Replaces scrolling logs with a structured "Vitals" panel.

### 🛠️ Resource Requirements
*   **Libraries:** `rich.live`, `rich.layout`.
*   **Core Files:** `ui.py`, `main.py`.

---

## 🧵 Rank 17 — Multi-Threaded Workers (Feature 3)
> **"The Swarm"**
> *Parallel processing of merchants to maximize session speed.*

### 📊 Vital Metrics
| Metric | Score | Percentile | Justification |
| :--- | :---: | :---: | :--- |
| **Ease (E)** | `04` | 15% | Multi-threading in Python is prone to race conditions. |
| **Feasibility (F)** | `07` | 38% | GIL and I/O bottlenecks limit real speedup. |
| **Utility (U)** | `09` | 80% | 5x-10x speedup for large URL lists. |
| **Interoperability (I)** | `06` | 15% | Significant rewrite of the main loop. |
| **Modularity (M)** | `06` | 15% | Hard to isolate from core network/IO. |
| **UX Improvement** | `05` | 15% | Faster sessions but more chaotic logging. |
| **Reliability (R)** | `08` | 54% | Reliable if thread-safety (Locks) is handled well. |

**Weighted Total:** `6.90`

### 📝 Technical Description
Implements `ThreadPoolExecutor` to handle 10 concurrent sites. Uses a "Temp-Concatenate" logic where workers write to isolated files before a master utility script merges them into the final CSV.

### 🛠️ Resource Requirements
*   **Libraries:** `concurrent.futures`, `threading`.
*   **Core Files:** `main.py`, `io_manager.py`.

---

## 🎲 Rank 18 — Weighted Probability (Feature 18)
> **"The Rarity Logic"**
> *Percentage-based emoji distribution for matrix generation.*

### 📊 Vital Metrics
| Metric | Score | Percentile | Justification |
| :--- | :---: | :---: | :--- |
| **Ease (E)** | `06` | 46% | Requires statistical sampling logic. |
| **Feasibility (F)** | `09` | 80% | Easy to implement with `random.choices`. |
| **Utility (U)** | `06` | 11% | Niche feature for specialized matrices. |
| **Interoperability (I)** | `06` | 15% | Modifies the permutation engine. |
| **Modularity (M)** | `09` | 88% | Contained within the matrix utility. |
| **UX Improvement** | `07` | 46% | Adds 'collectible' feel to generated data. |
| **Reliability (R)** | `07` | 34% | Very stable logic. |

**Weighted Total:** `6.90`

### 📝 Technical Description
Allows the user to define a "Legendary" or "Rare" status for emojis. The `gep.py` script ensures that specific items (like Crown) only appear in a predefined percentage of the total permutations.

### 🛠️ Resource Requirements
*   **Libraries:** `random`, `math`.
*   **Core Files:** `util/gep.py`.

---

## 🔥 Rank 19 — Bonus Value Heatmap (Feature 15)
> **"The Golden Hour Map"**
> *Visualizes lucrative periods and merchant clusters.*

### 📊 Vital Metrics
| Metric | Score | Percentile | Justification |
| :--- | :---: | :---: | :--- |
| **Ease (E)** | `05` | 30% | Requires data aggregation and heatmap rendering. |
| **Feasibility (F)** | `08` | 54% | Matplotlib/Seaborn provide great plotting tools. |
| **Utility (U)** | `08` | 54% | Helps users time their sessions for max value. |
| **Interoperability (I)** | `07` | 38% | Uses existing DB data; no main loop impact. |
| **Modularity (M)** | `07` | 38% | Sits between the UI and DB layers. |
| **UX Improvement** | `09` | 84% | Beautiful visual feedback. |
| **Reliability (R)** | `05` | 7% | Charts can be resource-intensive on mobile. |

**Weighted Total:** `6.85`

### 📝 Technical Description
Generates a color-coded heatmap (dual CLI/Web UI) based on the "Average Total PV" of bonuses. Helps identify if specific days or times correlate with higher reward offerings.

### 🛠️ Resource Requirements
*   **Libraries:** `matplotlib`, `seaborn` (for Web UI).
*   **Core Files:** `ui.py`, `db.py`.

---

## 🕵️ Rank 20 — Automated URL Discovery (Feature 11)
> **"The Mirror Crawler"**
> *Scans affiliate networks to find new casino domains.*

### 📊 Vital Metrics
| Metric | Score | Percentile | Justification |
| :--- | :---: | :---: | :--- |
| **Ease (E)** | `04` | 15% | Web crawling/parsing is inherently fragile. |
| **Feasibility (F)** | `08` | 54% | BeautifulSoup is powerful and available. |
| **Utility (U)** | `09` | 80% | Keeps the scraper fueled with fresh targets. |
| **Interoperability (I)** | `06` | 15% | Standalone tool; updates `urls.txt`. |
| **Modularity (M)** | `07` | 38% | Independent crawler script. |
| **UX Improvement** | `05` | 15% | No direct UI; impact is in the target list. |
| **Reliability (R)** | `06` | 15% | Low; affiliate sites change layouts frequently. |

**Weighted Total:** `6.70`

### 📝 Technical Description
Crawls "Top 10" affiliate lists to discover mirror sites or new launches. Discovered URLs are added to a "Staging" list for manual approval before being merged into the primary `urls.txt`.

### 🛠️ Resource Requirements
*   **Libraries:** `beautifulsoup4`, `requests`.
*   **Core Files:** New `discover.py`.

---

## 🌐 Rank 21 — Web UI Overlay (Feature 10)
> **"The Command Center"**
> *Full React/Tailwind dashboard for remote scraper control.*

### 📊 Vital Metrics
| Metric | Score | Percentile | Justification |
| :--- | :---: | :---: | :--- |
| **Ease (E)** | `03` | 10% | Full-stack development is a major effort. |
| **Feasibility (F)** | `07` | 38% | Fast/stable on Termux via Node.js or Python. |
| **Utility (U)** | `08` | 54% | Powerful for multi-device monitoring. |
| **Interoperability (I)** | `06` | 15% | Requires a server layer running alongside. |
| **Modularity (M)** | `08` | 65% | Decoupled from core scraping via API/Socket. |
| **UX Improvement** | `10` | 100% | The ultimate visual/interactive upgrade. |
| **Reliability (R)** | `05` | 7% | Increases system overhead significantly. |

**Weighted Total:** `6.40`

### 📝 Technical Description
A high-performance web dashboard served via FastAPI. Provides real-time WebSocket updates, remote "Pause/Stop" capabilities, and a full visual browser for current session data.

### 🛠️ Resource Requirements
*   **Framework:** `FastAPI`, `React`, `Tailwind CSS`.
*   **Packages:** `uvicorn`, `websockets`.

---

## 🧪 Rank 22 — Emoji Mixology (Feature 20)
> **"The Alchemy Table"**
> *Transformative emoji combination logic for matrices.*

### 📊 Vital Metrics
| Metric | Score | Percentile | Justification |
| :--- | :---: | :---: | :--- |
| **Ease (E)** | `05` | 30% | Complex nested lookup logic required. |
| **Feasibility (F)** | `08` | 54% | Logic-only; no external dependencies. |
| **Utility (U)** | `06` | 11% | Niche feature for specialized matrices. |
| **Interoperability (I)** | `06` | 15% | Modifies the permutation engine. |
| **Modularity (M)** | `08` | 65% | Contained within the matrix utility. |
| **UX Improvement** | `08` | 65% | Visually unique and interesting results. |
| **Reliability (R)** | `06` | 15% | High stability once rules are defined. |

**Weighted Total:** `6.40`

### 📝 Technical Description
Adds a rule-based combination system. If specific emojis overlap in a permutation, they "mix" to form a new symbol (e.g., Red + Blue = Purple). Defined via a separate `mix_rules.json` config.

### 🛠️ Resource Requirements
*   **Libraries:** `json`.
*   **Core Files:** `util/gep.py`.

---

## 🎨 Rank 23 — Auto-Image Generation (Feature 19)
> **"The Sprite Sheet"**
> *Renders matrix permutations into shareable image assets.*

### 📊 Vital Metrics
| Metric | Score | Percentile | Justification |
| :--- | :---: | :---: | :--- |
| **Ease (E)** | `04` | 15% | Font/pixel manipulation is tricky on Android. |
| **Feasibility (F)** | `07` | 38% | Pillow is available; font support is limited. |
| **Utility (U)** | `06` | 11% | Great for asset creation and sharing. |
| **Interoperability (I)** | `05` | 15% | Modifies the final output stage. |
| **Modularity (M)** | `09` | 88% | Isolated image generation module. |
| **UX Improvement** | `09` | 84% | Professional visual output. |
| **Reliability (R)** | `06` | 15% | Reliable but RAM-intensive for huge grids. |

**Weighted Total:** `6.20`

### 📝 Technical Description
Uses the Pillow library to render the emoji matrix as a high-res `.png` grid (64x64px per cell). Includes text labels for percentages and IDs. Perfect for visual documentation and asset creation.

### 🛠️ Resource Requirements
*   **Libraries:** `Pillow`.
*   **Fonts:** `NotoEmoji-Regular.ttf`.

---

## 👥 Rank 24 — Multi-Account Rotation (Feature 13)
> **"The User Swarm"**
> *Cycles through credentials to bypass per-account view caps.*

### 📊 Vital Metrics
| Metric | Score | Percentile | Justification |
| :--- | :---: | :---: | :--- |
| **Ease (E)** | `03` | 10% | Complex state management for account pools. |
| **Feasibility (F)** | `07` | 38% | Standard DB logic for account status. |
| **Utility (U)** | `08` | 54% | Bypasses individual user restrictions. |
| **Interoperability (I)** | `05` | 15% | Deep changes to auth and loop logic. |
| **Modularity (M)** | `06` | 15% | Hard to isolate from core scraper flow. |
| **UX Improvement** | `04` | 7% | Invisible; backend maintenance required. |
| **Reliability (R)** | `07` | 34% | High risk of mass account flags if leaked. |

**Weighted Total:** `5.90`

### 📝 Technical Description
Manages a pool of credentials for restricted sites. Automatically logs out and switches accounts if a "daily limit" or "banned" status is detected. Always triggers a proxy rotation on account switch.

### 🛠️ Resource Requirements
*   **Libraries:** `sqlite3`.
*   **Core Files:** `auth.py`, `network.py`.

---

## 🧩 Rank 25 — CAPTCHA Auto-Solver (Feature 4)
> **"The Gate Breaker"**
> *Seamlessly resolves bot-checks via API integration.*

### 📊 Vital Metrics
| Metric | Score | Percentile | Justification |
| :--- | :---: | :---: | :--- |
| **Ease (E)** | `03` | 10% | Challenging integration with solving APIs. |
| **Feasibility (F)** | `06` | 38% | Paid APIs; CAPTCHAs are increasingly hard. |
| **Utility (U)** | `08` | 54% | Saves many sites that are otherwise un-scrapable. |
| **Interoperability (I)** | `05` | 15% | Hooks into early request-blocking stage. |
| **Modularity (M)** | `07` | 38% | Independent API bridge module. |
| **UX Improvement** | `04` | 7% | Mostly automated; user interaction rare. |
| **Reliability (R)** | `07` | 34% | High within service limits. |

**Weighted Total:** `5.75`

### 📝 Technical Description
Integrates 2Captcha/Anti-Captcha bridges. Triggered only when a site returns a CAPTCHA-specific element. Attempts a 10-retry cycle before flagging the site as blocked.

### 🛠️ Resource Requirements
*   **APIs:** `2Captcha`.
*   **Libraries:** `requests`.

---

## 📸 Rank 26 — Headless Screenshotting (Feature 12)
> **"The Visual Truth"**
> *High-tier audit logs using full-page Playwright captures.*

### 📊 Vital Metrics
| Metric | Score | Percentile | Justification |
| :--- | :---: | :---: | :--- |
| **Ease (E)** | `02` | 0% | Extremely difficult on Android / Termux. |
| **Feasibility (F)** | `05` | 0% | Requires custom Chromium binaries and X11. |
| **Utility (U)** | `07` | 38% | High verification value but high cost. |
| **Interoperability (I)** | `04` | 0% | Major impact on system memory and speed. |
| **Modularity (M)** | `06` | 15% | Decoupled as a separate process. |
| **UX Improvement** | `08` | 65% | Visual logs are impressive but heavy. |
| **Reliability (R)** | `05` | 7% | Prone to crashes in memory-limited envs. |

**Weighted Total:** `5.15`

### 📝 Technical Description
Captures full-page screenshots for every bonus where PV > 50. Uses Playwright on a patched Termux Chromium. Performs OCR to extract searchable text from the visual capture. Ranked last due to the extreme performance overhead and implementation complexity on Android/Termux.

### 🛠️ Resource Requirements
*   **Framework:** `Playwright`.
*   **Libraries:** `pytesseract`, `Pillow`.
*   **Environment:** Patched `chromium`.