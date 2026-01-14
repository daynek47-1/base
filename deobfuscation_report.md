# Code Deobfuscation Report

This document provides a human-readable explanation of the obfuscated code in each Python file.

---

## Directory Tree

```
base/
├── api.py                      # API endpoint construction & data fetching
├── auth.py                     # User authentication
├── config.py                   # Configuration loading & URL parsing
├── db.py                       # SQLite database layer
├── deduplication.py            # Fuzzy string matching for bonus deduplication
├── discover.py                 # URL discovery crawler
├── error_definitions.py        # Error code definitions (E101-E405)
├── filter.py                   # Perceived value calculation & fingerprinting
├── io_manager.py               # Session caching & CSV I/O
├── main.py                     # Main entry point & worker threads
├── models.py                   # Data models & CSV row creation
├── network.py                  # HTTP client with Cloudflare bypass
├── network_health.py           # IP reputation checking via AbuseIPDB
├── parser.py                   # HTML parsing for merchant details
├── research_threshold.py       # Similarity threshold research tool
├── search.py                   # Full-text search CLI
├── ui.py                       # Rich terminal UI
├── web_server.py               # FastAPI WebSocket dashboard server
├── requirements.txt            # Python dependencies
│
├── in/                         # Input files
│   ├── config.ini              # Credentials & settings
│   ├── urls.txt                # Target URLs list
│   └── proxies.txt             # (optional) Proxy list
│
├── data/                       # Output/runtime data
│   ├── base.db                 # SQLite database
│   ├── bonuses.csv             # Exported bonus data
│   ├── debug/                  # Error snapshots (HTML dumps)
│   ├── raw_responses/          # Raw API responses (with -r flag)
│   └── staging_urls.txt        # Discovered URLs pending review
│
├── templates/
│   └── index.html              # React web dashboard
│
├── util/                       # Utility scripts
│   ├── bare_minimum_api.py     # Standalone API test script
│   ├── bundler.py              # Source code bundler
│   ├── export_bonuses.py       # Export bonuses from DB to CSV
│   ├── export_full_db.py       # Export all DB tables to CSV
│   ├── fetch_debug.py          # Debug cloudscraper fetching
│   ├── test_parser.py          # Test HTML parser
│   └── gep/
│       └── gep.py              # Emoji achievement matrix generator
│
├── tests/                      # Unit tests
│   ├── test_deduplication.py
│   ├── test_filter_dedup.py
│   ├── test_main_dedup.py
│   └── test_main_integration.py
│
├── dev/                        # Development feature branches
│   ├── 01_etc/
│   ├── 02_expiration_tracker/
│   ├── 03_workers/
│   ├── ...
│   └── 31_registration_analysis/
│
├── conductor/                  # Task orchestration
│   └── tracks/                 # Feature implementation plans
│
├── docs/                       # Documentation
│   ├── FAILURE_ANALYSIS.md     # Site health report
│   ├── decomposition.md
│   ├── source_code.md
│   └── stats.md
│
└── meta/                       # Metadata files
```

---

## 1. `network.py` - HTTP Client

### Original (Obfuscated)
```python
import requests as r,config as c,cloudscraper,re,base64,json
S=lambda:(s:=cloudscraper.create_scraper(),s.headers.update({'User-Agent':c.UA}),s)[2]
```

### Deobfuscated Explanation
```python
import requests
import config
import cloudscraper
import re
import base64
import json

def create_session():
    """
    Creates a new cloudscraper session with a custom User-Agent.
    Returns the configured session object.
    """
    session = cloudscraper.create_scraper()
    session.headers.update({'User-Agent': config.USER_AGENT})
    return session
```

### Functions

| Obfuscated | Purpose |
|------------|---------|
| `S()` | Creates and returns a new HTTP session with Cloudflare bypass |
| `G(s, u)` | GET request - fetches URL `u` using session `s`, handles parklogic redirects |
| `P(s, u, d)` | POST request - posts data `d` to URL `u`, returns JSON response |
| `_resolve_parklogic(s, html)` | Resolves JavaScript-based parklogic.com redirect pages |

---

## 2. `auth.py` - Authentication

### Original (Obfuscated)
```python
import network as n
def login(s,u,l,p,m):
 r=n.P(s,u,{"module":"/users/login","mobile":l,"password":p,"merchantId":m,"domainId":"0","accessId":"","accessToken":"","walletIsAdmin":""})
 return r.get('data',{})
```

### Deobfuscated Explanation
```python
import network

def login(session, api_url, phone_number, password, merchant_id):
    """
    Authenticates a user with the site's API.

    Args:
        session: HTTP session object
        api_url: The API endpoint URL
        phone_number: User's mobile/phone number
        password: User's password
        merchant_id: The site's merchant identifier

    Returns:
        dict: User data containing 'token' and 'id' for subsequent requests
    """
    response = network.post(session, api_url, {
        "module": "/users/login",
        "mobile": phone_number,
        "password": password,
        "merchantId": merchant_id,
        "domainId": "0",
        "accessId": "",
        "accessToken": "",
        "walletIsAdmin": ""
    })
    return response.get('data', {})
```

---

## 3. `api.py` - API Endpoints

### Original (Obfuscated)
```python
import network as n
get_api_url=lambda u:f"{u.rstrip('/')}/api/v1/index.php"
fetch_data=lambda s,u,m,t,a:n.P(s,u,{"module":"/users/syncData","merchantId":m,"accessToken":t,"accessId":a,"domainId":"0","walletIsAdmin":""})
```

### Deobfuscated Explanation
```python
import network

def get_api_url(site_url):
    """
    Constructs the API endpoint URL from a site's base URL.

    Example: "https://example.com" -> "https://example.com/api/v1/index.php"
    """
    return f"{site_url.rstrip('/')}/api/v1/index.php"

def fetch_data(session, api_url, merchant_id, access_token, access_id):
    """
    Fetches user data including bonuses/promotions from the API.

    Args:
        session: HTTP session
        api_url: API endpoint
        merchant_id: Site's merchant ID
        access_token: Auth token from login
        access_id: User ID from login

    Returns:
        dict: Contains 'data' with 'bonus' and 'promotions' arrays
    """
    return network.post(session, api_url, {
        "module": "/users/syncData",
        "merchantId": merchant_id,
        "accessToken": access_token,
        "accessId": access_id,
        "domainId": "0",
        "walletIsAdmin": ""
    })
```

---

## 4. `parser.py` - HTML Parser

### Original (Obfuscated)
```python
def e(t,v):
 try:return t.split(f'var {v} = ')[1].split(';')[0].strip('" ')
 except IndexError:raise ValueError(f"Missing {v}")
get_merchant_details=lambda t:(e(t,'MERCHANTID'),e(t,'MERCHANTNAME'))
```

### Deobfuscated Explanation
```python
def extract_js_variable(html_text, variable_name):
    """
    Extracts a JavaScript variable value from HTML source.

    Looks for pattern: var VARNAME = "value";

    Args:
        html_text: Raw HTML containing JS
        variable_name: Name of the JS variable to extract

    Returns:
        str: The variable's value

    Raises:
        ValueError: If variable not found in HTML
    """
    try:
        # Split on 'var VARNAME = ' and take the part after
        after_var = html_text.split(f'var {variable_name} = ')[1]
        # Take everything before the semicolon
        value = after_var.split(';')[0]
        # Remove quotes and whitespace
        return value.strip('" ')
    except IndexError:
        raise ValueError(f"Missing {variable_name}")

def get_merchant_details(html_text):
    """
    Extracts MERCHANTID and MERCHANTNAME from the site's HTML.

    Returns:
        tuple: (merchant_id, merchant_name)
    """
    merchant_id = extract_js_variable(html_text, 'MERCHANTID')
    merchant_name = extract_js_variable(html_text, 'MERCHANTNAME')
    return (merchant_id, merchant_name)
```

---

## 5. `models.py` - Data Models

### Original (Obfuscated)
```python
H="url,mname,id,name,transactiontype,bonusfixed,amount,minwithdraw,maxwithdraw,rollover,balance,claimconfig,claimcondition,bonus,bonusrandom,reset,mintopup,maxtopup,referlink,perceived_value,is_new".split(',')
norm=lambda b:{k.lower():v for k,v in b.items()}
row=lambda b,u,m,p,n:{**{k:b.get(k,b.get(k.upper(),''))for k in H[:-2]},'url':u,'mname':m,'perceived_value':p,'is_new':n}
```

### Deobfuscated Explanation
```python
# CSV column headers for bonus data export
CSV_HEADERS = [
    "url",              # Site URL
    "mname",            # Merchant name
    "id",               # Bonus ID
    "name",             # Bonus name/title
    "transactiontype",  # Type of transaction
    "bonusfixed",       # Fixed bonus amount
    "amount",           # Main bonus amount
    "minwithdraw",      # Minimum withdrawal
    "maxwithdraw",      # Maximum withdrawal
    "rollover",         # Wagering requirement multiplier
    "balance",          # Current balance
    "claimconfig",      # Claim configuration
    "claimcondition",   # Conditions to claim
    "bonus",            # Bonus details
    "bonusrandom",      # Random bonus flag
    "reset",            # Reset conditions
    "mintopup",         # Minimum top-up
    "maxtopup",         # Maximum top-up
    "referlink",        # Referral link
    "perceived_value",  # Calculated value score
    "is_new"            # Whether this is a new bonus
]

def normalize_bonus(bonus_dict):
    """
    Normalizes bonus data by converting all keys to lowercase.
    """
    return {key.lower(): value for key, value in bonus_dict.items()}

def create_row(bonus, site_url, merchant_name, perceived_value, is_new):
    """
    Creates a CSV row dict from bonus data.

    Handles both lowercase and UPPERCASE field names from API.
    """
    row = {}
    for key in CSV_HEADERS[:-2]:  # Exclude perceived_value and is_new
        row[key] = bonus.get(key, bonus.get(key.upper(), ''))
    row['url'] = site_url
    row['mname'] = merchant_name
    row['perceived_value'] = perceived_value
    row['is_new'] = is_new
    return row
```

---

## 6. `config.py` - Configuration

### Original (Obfuscated)
```python
from urllib3 import disable_warnings as d;import configparser as p,random;d()
C=p.ConfigParser();C.read('in/config.ini')
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
TO=15;V=0
MIN_DELAY=C.getint('SETTINGS','min_delay',fallback=1)
MAX_DELAY=C.getint('SETTINGS','max_delay',fallback=3)
IP_KEY=C.get('SETTINGS','abuseipdb_key',fallback=None)
```

### Deobfuscated Explanation
```python
from urllib3 import disable_warnings
import configparser
import random
import os
import filter

# Disable SSL warnings
disable_warnings()

# Load configuration file
config = configparser.ConfigParser()
config.read('in/config.ini')

# Constants
USER_AGENT = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
TIMEOUT = 15  # HTTP request timeout in seconds
VERBOSITY = 0

# Settings from config file
MIN_DELAY = config.getint('SETTINGS', 'min_delay', fallback=1)  # Min seconds between requests
MAX_DELAY = config.getint('SETTINGS', 'max_delay', fallback=3)  # Max seconds between requests
ABUSEIPDB_KEY = config.get('SETTINGS', 'abuseipdb_key', fallback=None)

def get_proxies():
    """Load proxy list from file if exists."""
    proxy_path = 'in/proxies.txt'
    if os.path.exists(proxy_path):
        return [line.strip() for line in open(proxy_path) if line.strip()]
    return []

def parse(force_shuffle=False):
    """
    Parse URLs and credentials from config files.

    Args:
        force_shuffle: If True, randomize URL order. Otherwise, sort by priority.

    Returns:
        tuple: (list of URLs, list of (username, password) tuples)
    """
    # Load URLs
    urls = [line.strip() for line in open('in/urls.txt') if line.strip()]

    # 10% chance to shuffle for exploration, or if forced
    if force_shuffle or random.random() < 0.1:
        random.shuffle(urls)
    else:
        # Sort by historical perceived value (high value sites first)
        priority = filter.get_url_priority()
        urls.sort(key=lambda x: priority.get(x, 0), reverse=True)

    # Load credentials from config sections starting with 'U'
    # e.g., [U1], [U2] with 'u' (username) and 'p' (password) keys
    credentials = [
        (config[section]['u'], config[section]['p'])
        for section in config.sections()
        if section.startswith('U')
    ]

    return urls, credentials
```

---

## 7. `io_manager.py` - I/O Operations

### Original (Obfuscated)
```python
import db,csv,pickle as p,datetime as dt
L=lambda u,l:(r:=db.Q("SELECT ck,data,ts FROM s WHERE uid=? AND u=?",(u,l)))and{'ck':p.loads(r[0][0]),'data':p.loads(r[0][1]),'ts':r[0][2]}
S=lambda u,l,c,d:db.Q("REPLACE INTO s(uid,u,ck,data,ts)VALUES(?,?,?,?,CURRENT_TIMESTAMP)",(u,l,p.dumps(c),p.dumps(d)))
CSV_INIT=lambda h,p='data/bonuses.csv':csv.DictWriter(open(p,'w',newline=''),h).writeheader()
CSV_APPEND=lambda h,r,p='data/bonuses.csv':csv.DictWriter(open(p,'a',newline=''),h).writerow(r)
def ERR(lvl,src,msg):
 db.Q("INSERT INTO l(lvl,src,msg)VALUES(?,?,?)",(lvl,src,msg))
```

### Deobfuscated Explanation
```python
import db
import csv
import pickle
import datetime

def load_session(phone_number, site_url):
    """
    Load cached session data (cookies + user data) from database.

    Args:
        phone_number: User identifier
        site_url: Site URL

    Returns:
        dict with 'ck' (cookies), 'data' (user data), 'ts' (timestamp)
        or None if not found
    """
    result = db.query(
        "SELECT ck, data, ts FROM s WHERE uid=? AND u=?",
        (phone_number, site_url)
    )
    if result:
        return {
            'ck': pickle.loads(result[0][0]),    # Deserialize cookies
            'data': pickle.loads(result[0][1]),  # Deserialize user data
            'ts': result[0][2]                   # Timestamp
        }
    return None

def save_session(phone_number, site_url, cookies, user_data):
    """
    Cache session data to database for reuse.
    """
    db.query(
        "REPLACE INTO s(uid, u, ck, data, ts) VALUES(?, ?, ?, ?, CURRENT_TIMESTAMP)",
        (phone_number, site_url, pickle.dumps(cookies), pickle.dumps(user_data))
    )

def csv_init(headers, path='data/bonuses.csv'):
    """Initialize CSV file with headers."""
    writer = csv.DictWriter(open(path, 'w', newline=''), headers)
    writer.writeheader()

def csv_append(headers, row, path='data/bonuses.csv'):
    """Append a row to CSV file."""
    writer = csv.DictWriter(open(path, 'a', newline=''), headers)
    writer.writerow(row)

def log_error(level, source, message):
    """Log an error to the database."""
    db.query(
        "INSERT INTO l(lvl, src, msg) VALUES(?, ?, ?)",
        (level, source, message)
    )
```

---

## 8. `db.py` - Database Layer

### Original (Obfuscated)
```python
import sqlite3 as s
C=lambda:s.connect('data/base.db')
def I():
 with C()as c:c.executescript("""...""")
Q=lambda q,a=():(x:=C(),c:=x.cursor(),c.execute(q,a),x.commit(),c.fetchall())[4]
```

### Deobfuscated Explanation
```python
import sqlite3

def connect():
    """Create a connection to the SQLite database."""
    return sqlite3.connect('data/base.db')

def init():
    """
    Initialize database schema. Creates tables if they don't exist.

    Tables:
        t - Sites/targets (url, merchant_name, etc.)
        b - Bonuses (uid, amount, perceived_value, raw JSON, expiry, fingerprint, mirrors)
        s - Sessions (cached login sessions with cookies)
        m - Metrics (run statistics)
        l - Logs (error logs)
        b_fts - Full-text search index on bonuses
    """
    with connect() as conn:
        conn.executescript("""
            CREATE TABLE IF NOT EXISTS t(
                u TEXT PRIMARY KEY,  -- URL
                m,                   -- Merchant name
                p,                   -- ?
                g,                   -- ?
                a INT DEFAULT 1,     -- Active flag
                ts DATETIME          -- Timestamp
            );

            CREATE TABLE IF NOT EXISTS b(
                uid TEXT PRIMARY KEY,  -- Unique ID (url|bonus_id)
                eid,                   -- External/API bonus ID
                u,                     -- Site URL
                v REAL,                -- Value/amount
                pv REAL,               -- Perceived value score
                w REAL,                -- ?
                c REAL,                -- ?
                t,                     -- ?
                raw,                   -- Raw JSON data
                h,                     -- ?
                exp DATETIME,          -- Expiry date
                fp TEXT,               -- Fingerprint hash
                mirrors TEXT,          -- Comma-separated mirror URLs
                s1 DATETIME DEFAULT CURRENT_TIMESTAMP,  -- First seen
                sl DATETIME,           -- Last seen
                mname,                 -- Merchant name
                name                   -- Bonus name
            );

            CREATE TABLE IF NOT EXISTS s(
                uid,                   -- Phone number
                u,                     -- Site URL
                ck BLOB,               -- Pickled cookies
                data BLOB,             -- Pickled user data
                ua,                    -- User agent
                ip,                    -- IP address
                ok INT DEFAULT 1,      -- Valid flag
                ts DATETIME DEFAULT CURRENT_TIMESTAMP,
                PRIMARY KEY(uid, u)
            );

            CREATE TABLE IF NOT EXISTS m(
                rid,                   -- Run ID
                ts DATETIME DEFAULT CURRENT_TIMESTAMP,
                dur REAL,              -- Duration
                cnt INT,               -- Count
                new INT,               -- New items
                spv REAL,              -- Sum perceived value
                err INT                -- Error count
            );

            CREATE TABLE IF NOT EXISTS l(
                id INTEGER PRIMARY KEY,
                ts DATETIME DEFAULT CURRENT_TIMESTAMP,
                lvl,                   -- Level (E301, E201, etc.)
                src,                   -- Source URL
                msg                    -- Error message
            );

            -- Full-text search index
            CREATE VIRTUAL TABLE IF NOT EXISTS b_fts USING fts5(...);
            -- Triggers to keep FTS in sync...
        """)

def query(sql, args=()):
    """
    Execute a SQL query and return results.

    Args:
        sql: SQL query string
        args: Query parameters

    Returns:
        list: Query results (fetchall)
    """
    conn = connect()
    cursor = conn.cursor()
    cursor.execute(sql, args)
    conn.commit()
    return cursor.fetchall()
```

---

## 9. `filter.py` - Filtering & Calculations

### Original (Obfuscated)
```python
calc=lambda b:((v:=float(b.get('amount',0))),max(0,(10*log2((float(b.get('maxwithdraw',0))if float(b.get('maxwithdraw',0))>0 else 3776)+1)*(1+.2*log10(v+1)))/(pow(max(1,max(float(b.get('minwithdraw',0)),v*float(b.get('rollover',0)))/v),1.25)*(1+float(b.get('rollover',0))/20))))[1]if float(b.get('amount',0))>0 else 0
```

### Deobfuscated Explanation
```python
from math import pow, log2, log10

def calculate_perceived_value(bonus):
    """
    Calculates a "perceived value" score for a bonus.

    Higher scores indicate better value bonuses based on:
    - Bonus amount (higher = better)
    - Max withdrawal limit (higher = better)
    - Min withdrawal requirement (lower = better)
    - Rollover/wagering requirement (lower = better)

    Formula breakdown:
    - Numerator: Rewards high max_withdraw and bonus amount
    - Denominator: Penalizes high min_withdraw and rollover requirements

    Returns:
        float: Perceived value score (0 if amount is 0)
    """
    amount = float(bonus.get('amount', 0))

    if amount <= 0:
        return 0

    max_withdraw = float(bonus.get('maxwithdraw', 0))
    min_withdraw = float(bonus.get('minwithdraw', 0))
    rollover = float(bonus.get('rollover', 0))

    # Use default max_withdraw if not specified
    if max_withdraw <= 0:
        max_withdraw = 3776  # Default value

    # Numerator: benefit from high withdrawal limits and bonus amount
    # log2(max_withdraw + 1) scales the max withdrawal benefit
    # (1 + 0.2 * log10(amount + 1)) gives bonus for larger amounts
    numerator = 10 * log2(max_withdraw + 1) * (1 + 0.2 * log10(amount + 1))

    # Calculate wagering requirement (amount * rollover)
    wagering_requirement = amount * rollover

    # The "hurdle" is the harder of: min_withdraw or wagering_requirement
    hurdle = max(min_withdraw, wagering_requirement)

    # Ratio of hurdle to amount (minimum 1 to avoid division issues)
    hurdle_ratio = max(1, hurdle / amount)

    # Denominator: penalty for high hurdles and rollover
    # pow(hurdle_ratio, 1.25) - exponential penalty for high wagering
    # (1 + rollover/20) - additional linear penalty for rollover
    denominator = pow(hurdle_ratio, 1.25) * (1 + rollover / 20)

    return max(0, numerator / denominator)
```

### Other Functions in filter.py

| Function | Purpose |
|----------|---------|
| `gen_fp(b)` | Generates SHA256 fingerprint from bonus name, amount, rollover, min/max withdraw |
| `get_url_priority()` | Returns dict of URL -> total perceived value for prioritization |
| `extract_expiry(text)` | Extracts expiry dates from text (YYYY-MM-DD, DD/MM/YYYY formats) |
| `is_fuzzy_duplicate(name, existing)` | Checks if bonus name fuzzy-matches any existing name |

---

## 10. `main.py` - Main Entry Point

### Key Variables
| Var | Meaning |
|-----|---------|
| `s` | HTTP session |
| `u` | URL |
| `l` | Login (phone number) |
| `pw` | Password |
| `t` | HTML text response |
| `mid` | Merchant ID |
| `mn` | Merchant name |
| `ep` | API endpoint |
| `ud` | User data (from login) |
| `r` | API response |
| `B` | List of bonuses |
| `b` | Single bonus |
| `k` | Normalized bonus (lowercase keys) |
| `pv` | Perceived value |
| `ex` | Expiry date |
| `fp` | Fingerprint hash |

### Worker Flow (Simplified)
```python
def worker(tasks, worker_id, stats, locks, N, ip_score, save_raw):
    session = network.create_session()

    for url, phone, password in tasks:
        # 1. Fetch site HTML
        html = network.get(session, url)
        merchant_id, merchant_name = parser.get_merchant_details(html)
        api_url = api.get_api_url(url)

        # 2. Login (or use cached session)
        cached = io_manager.load_session(phone, url)
        if cached and not expired:
            user_data = cached['data']
        else:
            user_data = auth.login(session, api_url, phone, password, merchant_id)
            io_manager.save_session(phone, url, session.cookies, user_data)

        # 3. Fetch bonus data
        response = api.fetch_data(session, api_url, merchant_id,
                                  user_data['token'], user_data['id'])

        # 4. Process each bonus
        bonuses = response['data']['bonus'] + response['data']['promotions']
        for bonus in bonuses:
            normalized = models.normalize(bonus)
            perceived_value = filter.calculate_perceived_value(normalized)
            expiry = filter.extract_expiry(bonus['name'])
            fingerprint = filter.generate_fingerprint(normalized)

            # Deduplicate and save to database
            process_bonus_deduplication(normalized, merchant_name, url,
                                        fingerprint, perceived_value, expiry)
```

---

## 11. `ui.py` - Terminal UI

### Key Components

| Obfuscated | Purpose |
|------------|---------|
| `DURS` | Deque of recent request durations for ETA calculation |
| `SYMBOL_MAP` | Maps success rate % to emoji symbols |
| `get_rate_symbol(rate)` | Returns emoji for success rate (🟥 to 👑) |
| `get_color(p)` | Returns hex color from red→yellow→green based on % |
| `update(d)` | Prints formatted status line to console |

### Status Line Format
```
[health] IDX EMOJI SITE_BONUSES/TOTAL RATE% EMOJI STATUS ICON ETA URL
```

Example:
```
🟢 042 💚 015/203 087% 💚 DONE ✅ 14:30/45m 🌐 example.com
```

---

## 12. Error Code Reference

| Code | Brief | Description |
|------|-------|-------------|
| 101 | Server Offline | Host unreachable |
| 102 | DNS Error | Domain doesn't resolve |
| 103 | Connection Error | Generic network issue |
| 104 | Timeout | Request timed out |
| 201 | ID/Name Not Found | Can't parse MERCHANTID from HTML |
| 202 | Captcha Detected | Bot protection triggered |
| 301 | Unexpected Error | Unhandled exception (catch-all) |
| 302 | No Response | Empty/None response |
| 304 | Login Failed | Authentication failed |
| 403 | Forbidden | Cloudflare/access blocked |
| 405 | Method Not Allowed | Wrong HTTP method |

---

---

## 13. `deduplication.py` - Fuzzy String Matching

Clean, readable code for fuzzy matching bonus names.

```python
def clean_name(name):
    """Normalize: remove HTML tags, collapse whitespace, lowercase."""

def extract_numbers(s):
    """Extract all numbers from string (e.g., "Bonus 123" -> ["123"])."""

def extract_roman_numerals(s):
    """Extract roman numerals I-X as separate words."""

def calculate_similarity(s1, s2):
    """Returns 0.0-1.0 similarity ratio using difflib.SequenceMatcher."""

def is_fuzzy_match(s1, s2, threshold=0.85):
    """
    Returns True if:
    - Similarity >= threshold (default 85%)
    - AND numbers don't conflict (e.g., "Bonus 1" vs "Bonus 2" = False)
    - AND roman numerals don't conflict (e.g., "Level I" vs "Level II" = False)
    """
```

---

## 14. `discover.py` - URL Discovery Crawler

Readable code - crawls seed URLs to find new sites.

```python
def fetch_new_urls(seed_url):
    """
    Crawls a seed URL, extracts all <a href> links.
    Filters out social media, common tech sites, and relative links.
    Returns set of discovered URLs.
    """

def run_discovery(seed_urls):
    """
    1. Load existing URLs from in/urls.txt
    2. Crawl seed URLs for new links
    3. Save new (unseen) URLs to data/staging_urls.txt
    """
```

---

## 15. `error_definitions.py` - Error Codes

Clean code defining error categories:

| Range | Category | Examples |
|-------|----------|----------|
| 1xx | Network Errors | 101=Offline, 102=DNS, 104=Timeout |
| 2xx | Parsing Errors | 201=ID Not Found, 202=Captcha |
| 3xx | Logic Errors | 301=Unexpected, 302=No Response, 304=Login Failed |
| 4xx+ | HTTP Errors | Auto-generated from `http.client.responses` |

---

## 16. `network_health.py` - IP Reputation

Clean code for checking IP health via AbuseIPDB:

```python
HEALTH_CACHE = 'data/ip_health.json'  # 1-hour TTL

def check_ip_health(api_key):
    """
    Checks your IP's abuse confidence score (0-100).
    0 = Clean, 100 = Known malicious.
    Caches result for 1 hour.
    """

def get_health_status(score):
    """Returns (emoji, color) based on score."""
    # 0: 🟢 bright_green
    # <25: 🟡 yellow
    # <75: 🟠 orange
    # 75+: 🔴 red
```

---

## 17. `web_server.py` - Dashboard Server

Clean FastAPI code:

```python
app = FastAPI()
manager = ConnectionManager()  # WebSocket connection pool

@app.websocket("/ws")
async def websocket_endpoint(websocket):
    """Real-time updates via WebSocket."""

@app.post("/update")
async def update_data(data: dict):
    """Broadcast update to all connected clients."""

@app.get("/")
async def get():
    """Serve the React dashboard from templates/index.html."""

def start_server():
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="error")
```

---

## 18. `search.py` - Full-Text Search CLI

Clean code for searching bonuses:

```python
def search(query, min_pv=0):
    """
    Full-text search on bonus data using SQLite FTS5.

    Usage: python search.py "free spin" --pv 10

    Returns bonuses matching query with perceived_value >= min_pv,
    sorted by perceived_value descending.
    """
```

---

## 19. `research_threshold.py` - Similarity Analysis

Research tool to find optimal fuzzy matching threshold:

```python
def main():
    """
    Groups bonuses by (merchant, amount, rollover, min/max withdraw).
    Within each group, calculates pairwise similarity.
    Prints pairs with similarity > 0.85 to help tune threshold.
    """
```

---

## 20. `templates/index.html` - Web Dashboard

React single-page app with:
- **Progress**: Current index / total
- **Success Rate**: Percentage with color coding
- **Total Bonuses**: Running count
- **Failures**: Error count
- **Live Activity Table**: Last 10 site results with status

Uses WebSocket at `ws://localhost:8000/ws` for real-time updates.

---

## 21. `in/config.ini` - Configuration File

```ini
[SETTINGS]
min_delay=1          # Minimum seconds between requests
max_delay=3          # Maximum seconds between requests
abuseipdb_key=XXX    # (optional) API key for IP health check

[U1]                 # First credential set
u=61423349819        # Phone number (username)
p=Password123        # Password

[U2]                 # Additional credentials...
u=...
p=...
```

---

## 22. Utility Scripts (`util/`)

### `bare_minimum_api.py`
Standalone test script demonstrating the full API flow:
1. Fetch site → extract MERCHANTID
2. Login → get token
3. Fetch syncData → get bonuses

### `bundler.py` (Obfuscated)
```python
# Original
files=sorted([f for f in glob.glob("*.py")if f!="bundler.py"])
with open("source_code.md","w")as o:...

# Purpose: Bundles all .py files into a single markdown file
```

### `export_bonuses.py`
Exports all bonuses from SQLite `b` table to CSV format.

### `export_full_db.py`
Exports ALL tables from base.db to individual CSV files.

### `fetch_debug.py`
Debug script to test cloudscraper against a specific URL.

### `test_parser.py`
Tests the HTML parser against a debug.html file.

### `gep/gep.py`
Emoji achievement matrix generator - generates permutation tables with emoji gradients. Unrelated to scraper core functionality.

---

## Summary

This codebase is a multi-threaded web scraper that:

1. **Authenticates** with target sites using phone/password credentials
2. **Fetches** bonus/promotion data via REST API
3. **Calculates** a "perceived value" score for each bonus
4. **Deduplicates** bonuses using fingerprinting and fuzzy matching
5. **Stores** results in SQLite with full-text search
6. **Exports** to CSV for analysis
7. **Provides** real-time terminal UI and web dashboard

### Architecture Overview

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│  config.py  │────▶│   main.py   │────▶│   ui.py     │
│  (settings) │     │  (workers)  │     │ (terminal)  │
└─────────────┘     └──────┬──────┘     └─────────────┘
                          │
         ┌────────────────┼────────────────┐
         ▼                ▼                ▼
┌─────────────┐   ┌─────────────┐   ┌─────────────┐
│ network.py  │   │   auth.py   │   │   api.py    │
│ (HTTP/CF)   │   │  (login)    │   │ (syncData)  │
└─────────────┘   └─────────────┘   └─────────────┘
         │                │                │
         └────────────────┼────────────────┘
                          ▼
                   ┌─────────────┐
                   │  parser.py  │
                   │ (MERCHANTID)│
                   └──────┬──────┘
                          ▼
┌─────────────┐   ┌─────────────┐   ┌─────────────┐
│  filter.py  │   │  models.py  │   │   db.py     │
│ (PV calc)   │   │  (CSV row)  │   │  (SQLite)   │
└─────────────┘   └─────────────┘   └─────────────┘
```

### Data Flow

1. `config.parse()` loads URLs and credentials
2. `main.worker()` spawns threads
3. `network.G()` fetches site HTML (handles Cloudflare + parklogic redirects)
4. `parser.get_merchant_details()` extracts MERCHANTID/NAME
5. `auth.login()` authenticates via API
6. `api.fetch_data()` retrieves bonus data
7. `filter.calc()` computes perceived value
8. `filter.gen_fp()` creates fingerprint
9. `deduplication.is_fuzzy_match()` checks for duplicates
10. `db.Q()` stores/updates in SQLite
11. `io_manager.CSV_APPEND()` writes to CSV
12. `ui.update()` displays progress
