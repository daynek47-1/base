import sqlite3
import logging

logging.basicConfig(level=logging.INFO)

def migrate_audit_cols(db_path="data/base.db"):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    try:
        cursor.execute("PRAGMA table_info(b)")
        cols = [info[1] for info in cursor.fetchall()]
        
        if 'verified' not in cols:
            logging.info("Adding 'verified' column to table b...")
            cursor.execute("ALTER TABLE b ADD COLUMN verified BOOLEAN DEFAULT 0")
            
        if 'manual_note' not in cols:
            logging.info("Adding 'manual_note' column to table b...")
            cursor.execute("ALTER TABLE b ADD COLUMN manual_note TEXT")

        # Also ensure table 't' has verification columns if missing
        cursor.execute("PRAGMA table_info(t)")
        cols_t = [info[1] for info in cursor.fetchall()]
        if 'verification_status' not in cols_t:
            logging.info("Adding 'verification_status' to table t...")
            cursor.execute("ALTER TABLE t ADD COLUMN verification_status TEXT")
        if 'manual_verified_at' not in cols_t:
            logging.info("Adding 'manual_verified_at' to table t...")
            cursor.execute("ALTER TABLE t ADD COLUMN manual_verified_at DATETIME")

        conn.commit()
        logging.info("Audit migration complete.")
    except Exception as e:
        logging.error(f"Migration failed: {e}")
        conn.rollback()
    finally:
        conn.close()

if __name__ == "__main__":
    migrate_audit_cols()