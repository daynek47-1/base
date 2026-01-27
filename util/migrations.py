import sqlite3
import logging
import os

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def get_connection(db_path="data/base.db"):
    if not os.path.exists(os.path.dirname(db_path)):
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
    return sqlite3.connect(db_path)

def migrate_audit_cols(conn):
    """Adds audit-related columns to tables 'b' and 't'."""
    cursor = conn.cursor()
    try:
        # Table 'b' (Bonuses)
        cursor.execute("PRAGMA table_info(b)")
        cols_b = [info[1] for info in cursor.fetchall()]
        
        if 'verified' not in cols_b:
            logging.info("Adding 'verified' column to table b...")
            cursor.execute("ALTER TABLE b ADD COLUMN verified BOOLEAN DEFAULT 0")
        if 'manual_note' not in cols_b:
            logging.info("Adding 'manual_note' column to table b...")
            cursor.execute("ALTER TABLE b ADD COLUMN manual_note TEXT")

        # Table 't' (Targets)
        cursor.execute("PRAGMA table_info(t)")
        cols_t = [info[1] for info in cursor.fetchall()]
        
        if 'verification_status' not in cols_t:
            logging.info("Adding 'verification_status' to table t...")
            cursor.execute("ALTER TABLE t ADD COLUMN verification_status TEXT")
        if 'manual_verified_at' not in cols_t:
            logging.info("Adding 'manual_verified_at' to table t...")
            cursor.execute("ALTER TABLE t ADD COLUMN manual_verified_at DATETIME")
            
    except Exception as e:
        logging.error(f"Audit migration failed: {e}")
        raise e

def migrate_lifecycle_cols(conn):
    """Adds lifecycle status columns to table 't'."""
    cursor = conn.cursor()
    try:
        cursor.execute("PRAGMA table_info(t)")
        existing_columns = [info[1] for info in cursor.fetchall()]
        
        new_columns = {
            "status": "TEXT DEFAULT 'active'",
            "failure_count": "INTEGER DEFAULT 0",
            "retest_count": "INTEGER DEFAULT 0",
            "username": "TEXT",
            "alts_tried": "TEXT DEFAULT '[]'"
        }
        
        for col, definition in new_columns.items():
            if col not in existing_columns:
                logging.info(f"Adding column '{col}' to table 't'...")
                cursor.execute(f"ALTER TABLE t ADD COLUMN {col} {definition}")
                
    except Exception as e:
        logging.error(f"Lifecycle migration failed: {e}")
        raise e

def migrate_proxy_health(conn):
    """Creates the proxy_health table."""
    cursor = conn.cursor()
    try:
        logging.info("Ensuring proxy_health table exists...")
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS proxy_health (
                proxy TEXT PRIMARY KEY,
                burn_count INTEGER DEFAULT 0,
                last_burn_ts DATETIME,
                status TEXT DEFAULT 'active'
            )
        ''')
        
        # Populate from file if table is empty
        cursor.execute("SELECT count(*) FROM proxy_health")
        if cursor.fetchone()[0] == 0:
            if os.path.exists('in/proxies.txt'):
                with open('in/proxies.txt', 'r') as f:
                    proxies = [l.strip() for l in f if l.strip()]
                    if proxies:
                        logging.info(f"Populating proxy_health with {len(proxies)} proxies...")
                        cursor.executemany("INSERT OR IGNORE INTO proxy_health (proxy) VALUES (?)", [(p,) for p in proxies])
    except Exception as e:
        logging.error(f"Proxy health migration failed: {e}")
        raise e

def run_all_migrations(db_path="data/base.db"):
    logging.info(f"Starting migrations for {db_path}...")
    conn = get_connection(db_path)
    
    try:
        migrate_lifecycle_cols(conn)
        migrate_audit_cols(conn)
        migrate_proxy_health(conn)
        conn.commit()
        logging.info("All migrations completed successfully.")
    except Exception as e:
        logging.error("Migration sequence interrupted. Rolling back changes from last transaction.")
        conn.rollback()
    finally:
        conn.close()

if __name__ == "__main__":
    run_all_migrations()
