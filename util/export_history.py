import sqlite3
import csv
import json
import os
import sys

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import models as models_module
import filter as filter_module

# --- Config ---
DB_FILE = 'data/base.db'
OUTPUT_FILE = 'data/all_time_bonuses.csv'
HEADERS = models_module.BONUS_HEADERS

def export_all():
    print(f"Connecting to {DB_FILE}...")
    try:
        conn = sqlite3.connect(DB_FILE)
        conn.row_factory = sqlite3.Row
        c = conn.cursor()
    except Exception as e:
        print(f"Error: {e}")
        return

    print("Querying master database...")
    
    try:
        rows = c.execute("SELECT b.url, b.merchant_name, b.perceived_value, r.json_data as raw FROM b JOIN raw_data r ON b.raw_json_hash = r.hash").fetchall()
    except Exception as e:
        print(f"Query Error: {e}")
        return

    print(f"Found {len(rows)} potential candidates. Parsing and filtering...")

    count = 0
    hv_count = 0
    with open(OUTPUT_FILE, 'w', newline='', encoding='utf-8') as f, \
         open('data/highvalue.csv', 'w', newline='', encoding='utf-8') as f_hv:
        writer = csv.DictWriter(f, fieldnames=HEADERS)
        writer.writeheader()
        
        writer_hv = csv.DictWriter(f_hv, fieldnames=HEADERS)
        writer_hv.writeheader()

        for r in rows:
            try:
                raw_data = json.loads(r['raw'])
                b = models_module.normalize_keys(raw_data)
                
                # Apply business filtering rules
                if filter_module.should_filter_bonus(b):
                    continue

                # Prepare row using standardized mapper
                row_out = models_module.map_bonus_to_row(b, r['url'], r['merchant_name'], r['perceived_value'], '0')
                
                # Ensure fields match CSV header list exactly
                final_row = {k: row_out.get(k, '') for k in HEADERS}
                
                writer.writerow(final_row)
                count += 1
                
                # High Value check
                if filter_module.is_high_value(b):
                    writer_hv.writerow(final_row)
                    hv_count += 1
                
            except Exception:
                continue

    print(f"Success! Exported {count} filtered bonuses to {OUTPUT_FILE}")
    print(f"Success! Exported {hv_count} high value bonuses to data/highvalue.csv")
    conn.close()

if __name__ == "__main__":
    export_all()
