import sqlite3
import json
import difflib
import re
from itertools import combinations

def clean_name(name):
    if not name: return ""
    name = re.sub(r'<[^>]+>', '', name)
    name = ' '.join(name.split())
    return name.lower()

def similarity(s1, s2):
    return difflib.SequenceMatcher(None, clean_name(s1), clean_name(s2)).ratio()

def main():
    conn = sqlite3.connect('data/base.db')
    cursor = conn.cursor()
    
    query = """
    SELECT t.m, b.raw
    FROM b
    JOIN t ON b.u = t.u
    """
    cursor.execute(query)
    rows = cursor.fetchall()
    
    # key: (merchant, amount, rollover, minw, maxw)
    groups = {}
    for m, raw_json in rows:
        if not raw_json: continue
        data = json.loads(raw_json)
        name = data.get('name') or data.get('NAME') or ""
        amt = data.get('amount') or data.get('AMOUNT') or 0
        ro = data.get('rollover') or data.get('ROLLOVER') or 0
        minw = data.get('minwithdraw') or data.get('MINWITHDRAW') or 0
        maxw = data.get('maxwithdraw') or data.get('MAXWITHDRAW') or 0
        
        key = (m, amt, ro, minw, maxw)
        if key not in groups:
            groups[key] = set()
        groups[key].add(name)
    
    conn.close()
    
    print(f"{'Sim':<5} | {'Merchant':<15} | {'Name 1':<30} | {'Name 2':<30}")
    print("-" * 85)
    
    for key, names in groups.items():
        if len(names) < 2: continue
        name_list = list(names)
        for n1, n2 in combinations(name_list, 2):
            sim = similarity(n1, n2)
            if sim > 0.85:
                print(f"{sim:.3f} | {str(key[0])[:15]:<15} | {str(n1)[:30]:<30} | {str(n2)[:30]:<30}")

if __name__ == "__main__":
    main()
