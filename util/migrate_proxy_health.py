
import sqlite3
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def migrate_proxy_health(db_path="data/base.db"):
    """
    Creates the proxy_health table to track proxy burns and cooling periods.
    """
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    try:
        logging.info("Creating proxy_health table...")
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS proxy_health (
                proxy TEXT PRIMARY KEY,
                burn_count INTEGER DEFAULT 0,
                last_burn_ts DATETIME,
                status TEXT DEFAULT 'active'
            )
        ''')
        
        # Populate with existing proxies if in/proxies.txt exists
        import os
        if os.path.exists('in/proxies.txt'):
            with open('in/proxies.txt', 'r') as f:
                proxies = [l.strip() for l in f if l.strip()]
                if proxies:
                    logging.info(f"Populating proxy_health with {len(proxies)} proxies from in/proxies.txt...")
                    cursor.executemany("INSERT OR IGNORE INTO proxy_health (proxy) VALUES (?)", [(p,) for p in proxies])
        
        conn.commit()
        logging.info("Migration for proxy_health completed successfully.")
        
    except sqlite3.Error as e:
        logging.error(f"Migration failed: {e}")
        conn.rollback()
    finally:
        conn.close()

if __name__ == "__main__":
    migrate_proxy_health()
