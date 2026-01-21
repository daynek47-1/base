import sqlite3
import csv
import json
import os

# --- Config ---
DB_FILE = 'data/base.db'
OUTPUT_FILE = 'data/all_time_bonuses.csv'

# Standard Headers (from models.py H)
HEADERS = "url,mname,id,name,transactiontype,bonusfixed,amount,minwithdraw,maxwithdraw,rollover,balance,claimconfig,claimcondition,bonus,bonusrandom,reset,mintopup,maxtopup,referlink,perceived_value,is_new".split(',')

def export_all():
    print(f"Connecting to {DB_FILE}...")
    try:
        conn = sqlite3.connect(DB_FILE)
        # Using a row factory to access columns by name easier if needed
        conn.row_factory = sqlite3.Row
        c = conn.cursor()
    except Exception as e:
        print(f"Error: {e}")
        return

    print("Querying master database (filtering amount > 0)...")
    
    # We select 'raw' which contains the full JSON, plus metadata fields
    # We filter by checking if 'v' (value/amount) > 0 in the DB schema
    try:
        # Schema of table b: unique_id, external_id, url, amount, perceived_value...
        # v is the amount column
        rows = c.execute("SELECT b.url, b.merchant_name as mname, b.perceived_value, r.json_data as raw FROM b JOIN raw_data r ON b.raw_json_hash = r.hash WHERE b.amount > 0").fetchall()
    except sqlite3.OperationalError:
        # Fallback if schema is different, try to parse from raw in python
        rows = c.execute("SELECT b.url, b.merchant_name as mname, b.perceived_value, r.json_data as raw FROM b JOIN raw_data r ON b.raw_json_hash = r.hash").fetchall()

    print(f"Found {len(rows)} potential candidates. Parsing and filtering...")

    count = 0
    with open(OUTPUT_FILE, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=HEADERS)
        writer.writeheader()

        for r in rows:
            try:
                # Parse the raw JSON
                raw_data = json.loads(r['raw'])
                
                # Standardize keys to lowercase for mapping
                b = {k.lower(): v for k, v in raw_data.items()}
                
                # Double check amount > 0
                amount = b.get('amount', 0)
                try:
                    amt_float = float(str(amount).replace(',', ''))
                except:
                    amt_float = 0
                
                if amt_float <= 0:
                    continue

                # Prepare row based on Headers
                # 1. Start with data from JSON
                row_out = {k: b.get(k, b.get(k.upper(), '')) for k in HEADERS}
                
                # 2. Overlay metadata from DB columns
                row_out['url'] = r['url']
                row_out['mname'] = r['mname']
                row_out['perceived_value'] = r['perceived_value']
                row_out['is_new'] = '0' # Historical export
                
                # Ensure fields match CSV header list exactly
                final_row = {k: row_out.get(k, '') for k in HEADERS}
                
                writer.writerow(final_row)
                count += 1
                
            except Exception as e:
                # Skip corrupted rows
                continue

    print(f"Success! Exported {count} non-zero bonuses to {OUTPUT_FILE}")
    conn.close()

if __name__ == "__main__":
    export_all()
