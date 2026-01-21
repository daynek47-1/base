import sqlite3
import csv
import json
import sys
import os
from typing import Dict, Any

# --- Configuration ---
INPUT_FILE = 'data/bonuses.csv'
DB_FILE = 'data/bonuses.db'
TABLE_NAME = 'bonus_data'

# Full list of derived keys observed in the claimconfig JSON
DERIVED_KEYS = {
    'startDate', 'max_round', 'claimTime', 'mobileAppOnly', 'registerBeforeDate', 
    'mustJoinTelegramChannel', 'maxCount', 'registerDate', 'withdrawLessThan', 
    'ignoreTrxAmount', 'walletId', 'reset', 'initialFreeTurnover', 'changeGameld', 
    'changeGameId', 'onlyCheckIsDeposited', 'maxWithdrawTimeDeposit', 'minCount', 
    'fixRT', 'showIfAmount', 'maxWithdrawTimeAmount', 'claimGroup', 'rollover', 
    'displayDescriptionOnly', 'customBonus', 'hidewhenNA', 'offUsernames', 
    'initialFreeAmount', 'initial_free_limit', 'lastWeekTotalDepositPercent', 
    'max_withdraw', 'creditLessThan', 'resetHour', 'displayAngpaoText', 
    'deposit_free_limit', 'min_withdraw'
}

def clean_header(header: str) -> str:
    """Sanitizes CSV headers for SQLite."""
    if header == '#VALUE!':
        return 'excel_error_value'
    return header.lower().strip()

def parse_json_safe(json_str: str) -> Dict[str, Any]:
    """Parses JSON column, returning empty dict on failure."""
    if not json_str:
        return {}
    try:
        return json.loads(json_str)
    except (json.JSONDecodeError, TypeError):
        return {}

def main():
    if not os.path.exists(INPUT_FILE):
        print(f"[!] Error: {INPUT_FILE} not found.")
        return

    print(f"[*] Processing {INPUT_FILE}...")
    
    with open(INPUT_FILE, 'r', encoding='utf-8', errors='replace') as f:
        reader = csv.DictReader(f)
        
        # 1. Prepare Headers
        if not reader.fieldnames:
            print("[!] Error: CSV has no headers.")
            return
            
        original_headers = [clean_header(h) for h in reader.fieldnames]
        
        # Create schema: Original headers + Derived headers (prefixed with conf_)
        derived_headers = [f"conf_{k}" for k in DERIVED_KEYS]
        all_columns = original_headers + derived_headers
        
        # 2. Setup Database
        conn = sqlite3.connect(DB_FILE)
        cursor = conn.cursor()
        
        cursor.execute(f"DROP TABLE IF EXISTS {TABLE_NAME}")
        
        # Dynamic table creation
        col_defs = ", ".join([f'"{col}" TEXT' for col in all_columns])
        create_stmt = f"CREATE TABLE {TABLE_NAME} ({col_defs})"
        cursor.execute(create_stmt)
        
        # 3. Process Rows
        rows_to_insert = []
        
        for row in reader:
            # Clean row dictionary keys
            clean_row = {clean_header(k): v for k, v in row.items()}
            
            # Extract and flatten JSON
            # Note: DictReader uses original keys for lookups
            config_data = parse_json_safe(row.get('claimconfig'))
            
            # Merge JSON data into row with prefix
            for key in DERIVED_KEYS:
                val = config_data.get(key)
                
                if isinstance(val, (list, dict)):
                    val = json.dumps(val)
                
                clean_row[f"conf_{key}"] = val
            
            # Prepare tuple for insertion, ensuring order matches columns
            values = [clean_row.get(col) for col in all_columns]
            rows_to_insert.append(values)

        # 4. Bulk Insert
        placeholders = ",".join(["?"] * len(all_columns))
        insert_sql = f'INSERT INTO {TABLE_NAME} VALUES ({placeholders})'
        
        try:
            cursor.executemany(insert_sql, rows_to_insert)
            conn.commit()
            print(f"[*] Success! Inserted {len(rows_to_insert)} rows into '{TABLE_NAME}'.")
            
            # Validation: Check a sample
            cursor.execute(f"SELECT count(*) FROM {TABLE_NAME} WHERE conf_customBonus IS NOT NULL")
            res = cursor.fetchone()
            count = res[0] if res else 0
            print(f"[*] Stats: {count} rows have specific custom bonus configurations.")
            
        except sqlite3.Error as e:
            print(f"[!] Database Error: {e}")
        finally:
            conn.close()
            print(f"[*] Database saved to {DB_FILE}")

if __name__ == "__main__":
    main()
