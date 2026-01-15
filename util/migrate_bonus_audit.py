
import sqlite3
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def migrate_bonus_audit(db_path="data/base.db"):
    """
    Adds manual verification columns to the bonuses table (b).
    """
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    try:
        logging.info("Checking if columns exist in table 'b'...")
        cursor.execute("PRAGMA table_info(b)")
        columns = [row[1] for row in cursor.fetchall()]
        
        if 'manual_verified_at' not in columns:
            logging.info("Adding 'manual_verified_at' column to table 'b'...")
            cursor.execute("ALTER TABLE b ADD COLUMN manual_verified_at DATETIME")
        
        if 'verification_status' not in columns:
            logging.info("Adding 'verification_status' column to table 'b'...")
            cursor.execute("ALTER TABLE b ADD COLUMN verification_status TEXT DEFAULT 'pending'")
            
        # Also add to table 't' (sites) if we want to audit URLs themselves
        cursor.execute("PRAGMA table_info(t)")
        columns_t = [row[1] for row in cursor.fetchall()]
        
        if 'manual_verified_at' not in columns_t:
            logging.info("Adding 'manual_verified_at' column to table 't'...")
            cursor.execute("ALTER TABLE t ADD COLUMN manual_verified_at DATETIME")
            
        if 'verification_status' not in columns_t:
            logging.info("Adding 'verification_status' column to table 't'...")
            cursor.execute("ALTER TABLE t ADD COLUMN verification_status TEXT DEFAULT 'pending'")

        conn.commit()
        logging.info("Migration for bonus audit completed successfully.")
        
    except sqlite3.Error as e:
        logging.error(f"Migration failed: {e}")
        conn.rollback()
    finally:
        conn.close()

if __name__ == "__main__":
    migrate_bonus_audit()
