import sqlite3
import threading
import aiosqlite
from datetime import datetime

# Thread-local storage for connections
local_storage = threading.local()

def get_conn():
    if not hasattr(local_storage, "connection"):
        local_storage.connection = sqlite3.connect('data/base.db')
        local_storage.connection.execute("PRAGMA journal_mode=WAL;")
    return local_storage.connection

async def Q_async(query, args=()):
    """Async wrapper for read-only queries."""
    async with aiosqlite.connect('data/base.db') as db:
        async with db.execute(query, args) as cursor:
            return await cursor.fetchall()

def I():
    conn = get_conn()
    conn.execute("PRAGMA journal_mode=WAL;")
    
    # 1. Target Sites Table
    conn.execute("""
        CREATE TABLE IF NOT EXISTS t (
            url TEXT PRIMARY KEY,
            merchant_name TEXT,
            p TEXT,
            g TEXT,
            a INT DEFAULT 1,
            last_scraped_at DATETIME,
            status TEXT DEFAULT 'active',
            failure_count INTEGER DEFAULT 0,
            retest_count INTEGER DEFAULT 0,
            username TEXT,
            alts_tried TEXT DEFAULT '[]',
            manual_verified_at DATETIME,
            verification_status TEXT DEFAULT 'pending'
        )
    """)
    conn.execute("CREATE INDEX IF NOT EXISTS idx_t_status ON t(status)")

    # 2. Proxy Health Table
    conn.execute("""
        CREATE TABLE IF NOT EXISTS proxy_health (
            proxy TEXT PRIMARY KEY,
            burn_count INTEGER DEFAULT 0,
            last_burn_ts DATETIME,
            status TEXT DEFAULT 'active'
        )
    """)

    # 3. IP Reputation Cache
    conn.execute("""
        CREATE TABLE IF NOT EXISTS ip_cache (
            ip TEXT PRIMARY KEY,
            score INTEGER,
            ts DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # 4. Raw Data Store (Deduplication)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS raw_data (
            hash TEXT PRIMARY KEY,
            json_data TEXT
        )
    """)

    # 5. Bonuses Table (Core Data)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS b (
            unique_id TEXT PRIMARY KEY,
            external_id TEXT,
            url TEXT,
            amount REAL,
            perceived_value REAL,
            raw_json_hash TEXT,
            expiration_date DATETIME,
            fingerprint TEXT,
            mirrors TEXT,
            first_seen_at DATETIME DEFAULT CURRENT_TIMESTAMP,
            last_seen_at DATETIME,
            verified BOOLEAN DEFAULT 0,
            manual_note TEXT,
            merchant_name TEXT,
            bonus_name TEXT,
            conf_startDate TEXT, conf_max_round TEXT, conf_claimTime TEXT,
            conf_mobileAppOnly TEXT, conf_registerBeforeDate TEXT, conf_mustJoinTelegramChannel TEXT,
            conf_maxCount TEXT, conf_registerDate TEXT, conf_withdrawLessThan TEXT,
            conf_ignoreTrxAmount TEXT, conf_walletId TEXT, conf_reset TEXT,
            conf_initialFreeTurnover TEXT, conf_changeGameld TEXT, conf_changeGameId TEXT,
            conf_onlyCheckIsDeposited TEXT, conf_maxWithdrawTimeDeposit TEXT, conf_minCount TEXT,
            conf_fixRT TEXT, conf_showIfAmount TEXT, conf_maxWithdrawTimeAmount TEXT,
            conf_claimGroup TEXT, conf_rollover TEXT, conf_displayDescriptionOnly TEXT,
            conf_customBonus TEXT, conf_hidewhenNA TEXT, conf_offUsernames TEXT,
            conf_initialFreeAmount TEXT, conf_initial_free_limit TEXT, conf_lastWeekTotalDepositPercent TEXT,
            conf_max_withdraw TEXT, conf_creditLessThan TEXT, conf_resetHour TEXT,
            conf_displayAngpaoText TEXT, conf_deposit_free_limit TEXT, conf_min_withdraw TEXT
        )
    """)
    conn.execute("CREATE INDEX IF NOT EXISTS idx_b_fingerprint ON b(fingerprint)")
    conn.execute("CREATE INDEX IF NOT EXISTS idx_b_merchant ON b(merchant_name)")

    # 6. Session Persistence
    conn.execute("""
        CREATE TABLE IF NOT EXISTS s (
            username TEXT,
            url TEXT,
            cookies BLOB,
            session_data BLOB,
            ua TEXT,
            ip TEXT,
            ok INT DEFAULT 1,
            last_used_at DATETIME DEFAULT CURRENT_TIMESTAMP,
            PRIMARY KEY(username,url)
        )
    """)

    # 7. Metrics & Logs
    conn.execute("""
        CREATE TABLE IF NOT EXISTS m (
            rid INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            duration_seconds REAL,
            total_scraped INT,
            new_bonuses INT,
            spv REAL,
            errors INT
        )
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS l (
            id INTEGER PRIMARY KEY,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            level TEXT,
            source TEXT,
            message TEXT
        )
    """)
    
    conn.commit()

def Q(q, a=()):
    conn = get_conn()
    try:
        cursor = conn.cursor()
        cursor.execute(q, a)
        conn.commit()
        return cursor.fetchall()
    except Exception as e:
        # Re-raise to let caller handle, but cleaner than before
        raise e

def get_research_backlog(limit=50):
    """
    Fetches sites for manual audit.
    Prioritizes:
    1. Sites never scraped (ts is NULL).
    2. Sites with highest failure_count.
    3. Sites with oldest ts (Cold).
    Excludes verified sites.
    """
    query = """
        SELECT u, ts, status, failure_count, verification_status
        FROM t
        WHERE verification_status IS NULL OR verification_status = 'pending'
        ORDER BY 
            (ts IS NULL) DESC,
            failure_count DESC,
            ts ASC
        LIMIT ?
    """
    return Q(query, (limit,))

def update_verification_status(url, status):
    """
    Updates the manual verification status and timestamp for a site.
    """
    query = "UPDATE t SET verification_status=?, manual_verified_at=CURRENT_TIMESTAMP WHERE u=?"
    Q(query, (status, url))

def export_diagnostic_report(url):
    """
    Finds the latest debug HTML for a site and copies it to data/audit_reports.
    Returns the path to the report file.
    """
    import os
    import shutil
    import glob
    
    clean_url = url.replace('https://', '').replace('http://', '').replace('/', '_').replace(':', '_')
    debug_files = glob.glob(f"data/debug/*{clean_url}*.html")
    
    if not debug_files:
        return None
        
    # Get the latest one
    latest_debug = max(debug_files, key=os.path.getmtime)
    
    report_dir = "data/audit_reports"
    os.makedirs(report_dir, exist_ok=True)
    
    report_name = f"report_{clean_url}.html"
    report_path = os.path.join(report_dir, report_name)
    
    shutil.copy(latest_debug, report_path)
    return report_path

def overwrite_bonus_data(url, name, amount):
    """
    Manually inserts/updates a bonus record for a site.
    Marks it as 'manual' to distinguish from scraper data.
    """
    import json
    uid = f"{url}|manual_{datetime.now().strftime('%Y%m%d')}"
    # Minimal record for 'b' table
    # Schema: (uid, eid, u, v, pv, raw, exp, fp, mirrors, sl, mname, name)
    # Note: we use current schema from db.py:I()
    query = """
        INSERT OR REPLACE INTO b(uid, u, v, pv, name, raw, last_seen_at, verification_status)
        VALUES(?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP, 'manual_overwrite')
    """
    Q(query, (uid, url, amount, amount, name, json.dumps({"manual": True, "name": name, "amount": amount})))