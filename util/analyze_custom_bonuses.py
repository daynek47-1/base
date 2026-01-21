import sqlite3
import collections
import statistics

DB_PATH = 'data/bonuses.db'

def analyze():
    print(f"Connecting to {DB_PATH}...")
    try:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        c = conn.cursor()
    except Exception as e:
        print(f"Error connecting to DB: {e}")
        return

    # Filter for the 152 rows with customBonus
    query = """
    SELECT 
        url, mname, name, amount, rollover, perceived_value,
        conf_customBonus, conf_claimGroup, conf_mobileAppOnly, 
        conf_startDate, conf_registerDate
    FROM bonus_data 
    WHERE conf_customBonus IS NOT NULL
    """
    
    rows = c.execute(query).fetchall()
    
    total = len(rows)
    print(f"\n--- Analysis of {total} Custom Bonus Records ---")
    
    # 1. Distribution of Custom Bonus Types
    custom_types = collections.Counter([r['conf_customBonus'] for r in rows])
    print(f"\n[Custom Bonus Types]")
    for k, v in custom_types.most_common():
        print(f"  - {k}: {v}")

    # 2. Site Distribution (Where do these appear?)
    sites = collections.Counter([r['mname'] for r in rows])
    print(f"\n[Top 5 Sites with Custom Configs]")
    for k, v in sites.most_common(5):
        print(f"  - {k}: {v}")

    # 3. Aggregations on Amount & Rollover
    amounts = []
    rollovers = []
    pvs = []
    
    for r in rows:
        try:
            val = float(str(r['amount']).replace(',', ''))
            if val > 0: amounts.append(val)
        except: pass
        
        try:
            val = float(str(r['rollover']).replace(',', ''))
            if val > 0: rollovers.append(val)
        except: pass

        try:
            val = float(str(r['perceived_value']).replace(',', ''))
            pvs.append(val)
        except: pass

    if amounts:
        print(f"\n[Financials]")
        print(f"  - Avg Amount: {statistics.mean(amounts):.2f}")
        print(f"  - Max Amount: {max(amounts):.2f}")
    
    if rollovers:
        print(f"  - Avg Rollover: {statistics.mean(rollovers):.2f}")
        print(f"  - Max Rollover: {max(rollovers):.2f}")

    if pvs:
        print(f"  - Avg PV: {statistics.mean(pvs):.2f}")

    # 4. Special Constraints
    mobile_only = sum(1 for r in rows if r['conf_mobileAppOnly'] == 'true' or r['conf_mobileAppOnly'] == '1')
    print(f"\n[Constraints]")
    print(f"  - Mobile App Only: {mobile_only}")
    
    # 5. Claim Groups
    groups = collections.Counter([r['conf_claimGroup'] for r in rows if r['conf_claimGroup']])
    if groups:
        print(f"\n[Claim Groups]")
        for k, v in groups.most_common(5):
            print(f"  - {k}: {v}")

    conn.close()

if __name__ == "__main__":
    analyze()
