
import sqlite3
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def migrate_db(db_path="urls.db"):
    """
    Migrates the discovered_urls table to include health and lifecycle columns.
    """
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    try:
        # Check existing columns
        cursor.execute("PRAGMA table_info(discovered_urls)")
        existing_columns = [info[1] for info in cursor.fetchall()]
        
        # Define new columns and their definitions
        new_columns = {
            "status": "TEXT DEFAULT 'active'",
            "failure_count": "INTEGER DEFAULT 0",
            "retest_count": "INTEGER DEFAULT 0",
            "username": "TEXT",
            "alts_tried": "TEXT DEFAULT '[]'"
        }
        
        for col, definition in new_columns.items():
            if col not in existing_columns:
                logging.info(f"Adding column '{col}' to discovered_urls...")
                cursor.execute(f"ALTER TABLE discovered_urls ADD COLUMN {col} {definition}")
            else:
                logging.info(f"Column '{col}' already exists. Skipping.")
        
        # Backfill default values for existing rows if needed (SQLite ALTER TABLE ADD COLUMN handles defaults, 
        # but for 'active' status on existing rows, we rely on the DEFAULT clause)
        
        conn.commit()
        logging.info("Migration completed successfully.")
        
    except sqlite3.Error as e:
        logging.error(f"Migration failed: {e}")
        conn.rollback()
    finally:
        conn.close()

if __name__ == "__main__":
    migrate_db()
