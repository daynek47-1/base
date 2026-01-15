import sqlite3 as s;C=lambda:s.connect('data/base.db')
def I():
 with C()as c:c.executescript("""
  CREATE TABLE IF NOT EXISTS t(u TEXT PRIMARY KEY,m,p,g,a INT DEFAULT 1,ts DATETIME,status TEXT DEFAULT 'active',failure_count INTEGER DEFAULT 0,retest_count INTEGER DEFAULT 0,username TEXT,alts_tried TEXT DEFAULT '[]');
  CREATE TABLE IF NOT EXISTS proxy_health (proxy TEXT PRIMARY KEY, burn_count INTEGER DEFAULT 0, last_burn_ts DATETIME, status TEXT DEFAULT 'active');
  CREATE TABLE IF NOT EXISTS ip_cache (ip TEXT PRIMARY KEY, score INTEGER, ts DATETIME DEFAULT CURRENT_TIMESTAMP);
  CREATE TABLE IF NOT EXISTS b(uid TEXT PRIMARY KEY,eid,u,v REAL,pv REAL,w REAL,c REAL,t,raw,h,exp DATETIME,fp TEXT,mirrors TEXT,s1 DATETIME DEFAULT CURRENT_TIMESTAMP,sl DATETIME,verified BOOLEAN DEFAULT 0,manual_note TEXT);
  CREATE TABLE IF NOT EXISTS s(uid,u,ck BLOB,data BLOB,ua,ip,ok INT DEFAULT 1,ts DATETIME DEFAULT CURRENT_TIMESTAMP,PRIMARY KEY(uid,u));
  CREATE TABLE IF NOT EXISTS m(rid,ts DATETIME DEFAULT CURRENT_TIMESTAMP,dur REAL,cnt INT,new INT,spv REAL,err INT);
  CREATE TABLE IF NOT EXISTS l(id INTEGER PRIMARY KEY,ts DATETIME DEFAULT CURRENT_TIMESTAMP,lvl,src,msg);
  CREATE VIRTUAL TABLE IF NOT EXISTS b_fts USING fts5(uid UNINDEXED, eid, u, raw, content='b', content_rowid='rowid');
  CREATE TRIGGER IF NOT EXISTS b_ai AFTER INSERT ON b BEGIN
   INSERT INTO b_fts(rowid, uid, eid, u, raw) VALUES (new.rowid, new.uid, new.eid, new.u, new.raw);
  END;
  CREATE TRIGGER IF NOT EXISTS b_ad AFTER DELETE ON b BEGIN
   INSERT INTO b_fts(b_fts, rowid, uid, eid, u, raw) VALUES('delete', old.rowid, old.uid, old.eid, old.u, old.raw);
  END;
  CREATE TRIGGER IF NOT EXISTS b_au AFTER UPDATE ON b BEGIN
   INSERT INTO b_fts(b_fts, rowid, uid, eid, u, raw) VALUES('delete', old.rowid, old.uid, old.eid, old.u, old.raw);
   INSERT INTO b_fts(rowid, uid, eid, u, raw) VALUES (new.rowid, new.uid, new.eid, new.u, new.raw);
  END;
 """)
Q=lambda q,a=():(x:=C(),c:=x.cursor(),c.execute(q,a),x.commit(),c.fetchall())[4]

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
        INSERT OR REPLACE INTO b(uid, u, v, pv, name, raw, s1, verification_status)
        VALUES(?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP, 'manual_overwrite')
    """
    Q(query, (uid, url, amount, amount, name, json.dumps({"manual": True, "name": name, "amount": amount})))