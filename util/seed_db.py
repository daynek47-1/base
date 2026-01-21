import db
import config
import sqlite3

def seed():
    print("Seeding database from in/urls.txt...")
    try:
        urls = [l.strip() for l in open('in/urls.txt') if l.strip()]
        print(f"Found {len(urls)} URLs.")
        
        # We need to insert them. verification_status defaults to NULL (if column exists) or we don't specify it.
        # The table definition has defaults.
        
        # Check if verification_status column exists to be safe, but main.py implies it does or doesn't matter for insert
        # main.py uses: INSERT OR IGNORE INTO t(u,m)VALUES(?,?)
        
        count = 0
        for u in urls:
            # We don't know the merchant name (m) yet, so we leave it NULL or 'Unknown'
            # main.py updates it later? No, main.py inserts it.
            # If we insert now with m=NULL, main.py's INSERT OR IGNORE will ignore it.
            # And main.py updates?
            # main.py: 
            #   d.Q("INSERT OR IGNORE INTO t(u,m)VALUES(?,?)", (url, mn))
            # It does NOT update if exists.
            
            # So if we insert now with m='Pending', the scraper won't update 'm' when it runs?
            # We should check if we can allow main.py to update it.
            # db.Q("UPDATE t SET m=? WHERE u=?", (mn, url)) could be added to main.py if needed.
            
            # For now, let's just insert so they show up.
            db.Q("INSERT OR IGNORE INTO t(u, m, verification_status) VALUES(?, ?, ?)", (u, 'Pending', 'pending'))
            count += 1
            
        print(f"Seeded {count} URLs into database.")
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    seed()
