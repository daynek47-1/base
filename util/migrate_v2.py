import sqlite3
import json
import hashlib
import os
import shutil
import datetime

# --- Config ---
OLD_DB = 'data/base.db'
NEW_DB = 'data/base_v2.db'
BACKUP_DB = 'data/base.db.bak'

# Derived Keys for Extraction
DERIVED_KEYS = {
    'startDate', 'max_round', 'claimTime', 'mobileAppOnly', 'registerBeforeDate', 
    'mustJoinTelegramChannel', 'maxCount', 'registerDate', 'withdrawLessThan', 
    'ignoreTrxAmount', 'walletId', 'reset', 'initialFreeTurnover', 'changeGameld', 
    'changeGameId', 'onlyCheckIsDeposited', 'maxWithdrawTimeDeposit', 'minCount', 
    'fixRT', 'showIfAmount', 'maxWithdrawTimeAmount', 'claimGroup', 'rollover', 
    'displayDescriptionOnly', 'customBonus', 'hidewhenNA', 'offUsernames', 
    'initialFreeAmount', 'initial_free_limit', 'lastWeekTotalDepositPercent', 
    'max_withdraw', 'creditLessThan', 'resetHour', 'displayAngpaoText', 
    'deposit_free_limit', 'min_withdraw'
}

def get_hash(data_str):
    return hashlib.md5(data_str.encode('utf-8')).hexdigest()

def migrate():
    print("Starting Migration & Normalization...")
    
    # 1. Backup
    if os.path.exists(OLD_DB):
        shutil.copy(OLD_DB, BACKUP_DB)
        print(f"Backed up {OLD_DB} to {BACKUP_DB}")
    else:
        print("No existing database found.")
        return

    # 2. Connect to DBs
    old_conn = sqlite3.connect(OLD_DB)
    old_conn.row_factory = sqlite3.Row
    new_conn = sqlite3.connect(NEW_DB)
    nc = new_conn.cursor()

    # 3. Create New Schema
    # Raw Data Table (Deduplicated)
    nc.execute("CREATE TABLE IF NOT EXISTS raw_data (h TEXT PRIMARY KEY, j TEXT)")
    
    # Bonus Table (Normalized)
    # Start with core columns
    b_cols = [
        "uid TEXT PRIMARY KEY", "eid TEXT", "u TEXT", "v REAL", "pv REAL", 
        "raw_hash TEXT", "exp DATETIME", "fp TEXT", "mirrors TEXT", 
        "sl DATETIME", "mname TEXT", "name TEXT", "verified BOOLEAN", "manual_note TEXT"
    ]
    # Add extracted columns
    for k in DERIVED_KEYS:
        b_cols.append(f"conf_{k} TEXT")
        
    nc.execute(f"CREATE TABLE IF NOT EXISTS b ({', '.join(b_cols)})")
    
    # Preserve other tables
    nc.execute("CREATE TABLE IF NOT EXISTS t(u TEXT PRIMARY KEY,m,p,g,a INT DEFAULT 1,ts DATETIME,status TEXT DEFAULT 'active',failure_count INTEGER DEFAULT 0,retest_count INTEGER DEFAULT 0,username TEXT,alts_tried TEXT DEFAULT '[]')")
    nc.execute("CREATE TABLE IF NOT EXISTS proxy_health (proxy TEXT PRIMARY KEY, burn_count INTEGER DEFAULT 0, last_burn_ts DATETIME, status TEXT DEFAULT 'active')")
    nc.execute("CREATE TABLE IF NOT EXISTS ip_cache (ip TEXT PRIMARY KEY, score INTEGER, ts DATETIME DEFAULT CURRENT_TIMESTAMP)")
    nc.execute("CREATE TABLE IF NOT EXISTS m(rid INTEGER PRIMARY KEY AUTOINCREMENT,ts DATETIME DEFAULT CURRENT_TIMESTAMP,dur REAL,cnt INT,new INT,spv REAL,err INT)")
    nc.execute("CREATE TABLE IF NOT EXISTS s(uid,u,ck BLOB,data BLOB,ua,ip,ok INT DEFAULT 1,ts DATETIME DEFAULT CURRENT_TIMESTAMP,PRIMARY KEY(uid,u))")
    
    # 4. Copy Non-Bonus Data
    print("Copying aux tables (t, proxy_health, ip_cache)...")
    tables_to_copy = ['t', 'proxy_health', 'ip_cache', 'm', 's']
    for tbl in tables_to_copy:
        try:
            rows = old_conn.execute(f"SELECT * FROM {tbl}").fetchall()
            if not rows: continue
            
            # Get headers
            headers = rows[0].keys()
            q = f"INSERT OR IGNORE INTO {tbl} ({','.join(headers)}) VALUES ({','.join(['?']*len(headers))})"
            nc.executemany(q, [tuple(r) for r in rows])
            print(f"  - Copied {len(rows)} rows for {tbl}")
        except Exception as e:
            print(f"  - Skipped {tbl}: {e}")

    # 5. Migrate Bonuses (Filter > 0, Deduplicate Raw)
    print("Migrating Bonuses...")
    
    # Fetch old rows. We need to handle potential missing columns if schema changed, 
    # but based on `db.py` we know the core structure.
    try:
        rows = old_conn.execute("SELECT * FROM b").fetchall()
    except Exception as e:
        print(f"Error reading old 'b' table: {e}")
        return

    count_in = 0
    count_out = 0
    raw_dedup_count = 0
    existing_hashes = set()

    for r in rows:
        count_in += 1
        
        # 5a. Filter Zero Amount
        try:
            val = float(str(r['v']).replace(',', ''))
        except:
            val = 0
        
        if val <= 0:
            continue

        # 5b. Handle Raw JSON & Hash
        raw_json_str = r['raw']
        if not raw_json_str:
            raw_hash = None
        else:
            raw_hash = get_hash(raw_json_str)
            if raw_hash not in existing_hashes:
                # Insert into raw_data
                nc.execute("INSERT OR IGNORE INTO raw_data (h, j) VALUES (?, ?)", (raw_hash, raw_json_str))
                existing_hashes.add(raw_hash)
            else:
                raw_dedup_count += 1

        # 5c. Extract Config
        try:
            raw_obj = json.loads(raw_json_str) if raw_json_str else {}
            # claimconfig might be a string inside the json or a nested object
            # In CSV it was a column, here it's likely inside 'raw'
            # Check structure based on CSV export logic
            # Usually raw is the full API response object for the bonus
            
            # Locate claimconfig
            # Based on previous analysis, 'claimconfig' is a key in the bonus object
            claim_config = raw_obj.get('claimconfig')
            
            # If it's a string, parse it again
            if isinstance(claim_config, str):
                try:
                    config_data = json.loads(claim_config)
                except:
                    config_data = {}
            elif isinstance(claim_config, dict):
                config_data = claim_config
            else:
                config_data = {}
                
        except:
            config_data = {}

        # 5d. Prepare New Row
        # Core fields map
        # Old Schema: uid, eid, u, v, pv, w, c, t, raw, h, exp, fp, mirrors, s1, sl, verified, manual_note, mname, name
        # New Schema: uid, eid, u, v, pv, raw_hash, exp, fp, mirrors, sl, mname, name, verified, manual_note, [conf_...]
        
        # We drop 'w', 'c', 't', 'h', 's1' if they aren't critical or map them if needed.
        # Based on new schema definition, we are keeping criticals.
        
        new_row = [
            r['uid'], r['eid'], r['u'], r['v'], r['pv'],
            raw_hash, r['exp'], r['fp'], r['mirrors'],
            r['sl'], r['mname'], r['name'], r['verified'], r['manual_note']
        ]
        
        # Add config fields
        for k in DERIVED_KEYS:
            val = config_data.get(k)
            if isinstance(val, (list, dict)):
                val = json.dumps(val)
            new_row.append(str(val) if val is not None else None)

        # Insert
        placeholders = ",".join(["?"] * len(new_row))
        # Determine column names dynamically to match list order
        cols_ordered = b_cols # defined above
        # Strip types for INSERT statement
        col_names = [c.split()[0] for c in cols_ordered]
        
        insert_sql = f"INSERT INTO b ({','.join(col_names)}) VALUES ({placeholders})"
        nc.execute(insert_sql, new_row)
        count_out += 1

    # 6. Commit & Swap
    new_conn.commit()
    new_conn.close()
    old_conn.close()
    
    print(f"Migration Complete.")
    print(f"  - Input Rows: {count_in}")
    print(f"  - Zero-Value Dropped: {count_in - count_out}")
    print(f"  - Output Rows: {count_out}")
    print(f"  - Unique JSONs Stored: {len(existing_hashes)}")
    print(f"  - Raw Duplicates Saved: {raw_dedup_count}")
    
    # Swap
    os.remove(OLD_DB)
    shutil.move(NEW_DB, OLD_DB)
    print(f"Replaced {OLD_DB} with normalized version.")

if __name__ == "__main__":
    migrate()
