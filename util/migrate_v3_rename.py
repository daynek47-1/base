import sqlite3
import os

DB_FILE = 'data/base.db'

def run_migration():
    print(f"Migrating {DB_FILE} to verbose column names (V3)...")
    
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    
    # Enable foreign keys just in case, though usually off by default
    c.execute("PRAGMA foreign_keys=OFF")
    
    try:
        conn.execute("BEGIN TRANSACTION")

        # --- Table: b (Bonuses) ---
        print("Renaming columns in 'b'...")
        c.execute("ALTER TABLE b RENAME COLUMN uid TO unique_id")
        c.execute("ALTER TABLE b RENAME COLUMN eid TO external_id")
        c.execute("ALTER TABLE b RENAME COLUMN u TO url")
        c.execute("ALTER TABLE b RENAME COLUMN v TO amount")
        c.execute("ALTER TABLE b RENAME COLUMN pv TO perceived_value")
        c.execute("ALTER TABLE b RENAME COLUMN raw_hash TO raw_json_hash")
        c.execute("ALTER TABLE b RENAME COLUMN exp TO expiration_date")
        c.execute("ALTER TABLE b RENAME COLUMN fp TO fingerprint")
        # c.execute("ALTER TABLE b RENAME COLUMN s1 TO first_seen_at") # Column missing in v2
        c.execute("ALTER TABLE b RENAME COLUMN sl TO last_seen_at")
        c.execute("ALTER TABLE b RENAME COLUMN mname TO merchant_name")
        c.execute("ALTER TABLE b RENAME COLUMN name TO bonus_name")

        # --- Table: t (Targets) ---
        print("Renaming columns in 't'...")
        c.execute("ALTER TABLE t RENAME COLUMN u TO url")
        c.execute("ALTER TABLE t RENAME COLUMN m TO merchant_name")
        c.execute("ALTER TABLE t RENAME COLUMN ts TO last_scraped_at")

        # --- Table: raw_data ---
        print("Renaming columns in 'raw_data'...")
        c.execute("ALTER TABLE raw_data RENAME COLUMN h TO hash")
        c.execute("ALTER TABLE raw_data RENAME COLUMN j TO json_data")

        # --- Table: s (Sessions) ---
        print("Renaming columns in 's'...")
        c.execute("ALTER TABLE s RENAME COLUMN uid TO username")
        c.execute("ALTER TABLE s RENAME COLUMN u TO url")
        c.execute("ALTER TABLE s RENAME COLUMN ck TO cookies")
        c.execute("ALTER TABLE s RENAME COLUMN data TO session_data")
        c.execute("ALTER TABLE s RENAME COLUMN ts TO last_used_at")

        # --- Table: m (Metrics) ---
        print("Renaming columns in 'm'...")
        c.execute("ALTER TABLE m RENAME COLUMN ts TO timestamp")
        c.execute("ALTER TABLE m RENAME COLUMN dur TO duration_seconds")
        c.execute("ALTER TABLE m RENAME COLUMN cnt TO total_scraped")
        c.execute("ALTER TABLE m RENAME COLUMN new TO new_bonuses")
        c.execute("ALTER TABLE m RENAME COLUMN err TO errors")
        
        # --- Table: l (Logs) ---
        # print("Renaming columns in 'l'...")
        # try:
        #     c.execute("ALTER TABLE l RENAME COLUMN ts TO timestamp")
        #     c.execute("ALTER TABLE l RENAME COLUMN lvl TO level")
        #     c.execute("ALTER TABLE l RENAME COLUMN src TO source")
        #     c.execute("ALTER TABLE l RENAME COLUMN msg TO message")
        # except: pass

        conn.commit()
        print("Migration V3 Success!")
        
    except Exception as e:
        print(f"Migration Failed: {e}")
        conn.rollback()
    finally:
        conn.close()

if __name__ == "__main__":
    run_migration()
