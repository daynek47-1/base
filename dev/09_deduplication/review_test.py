import db
import filter
import main
import threading
import time
import json

# Initialize DB
db.I()
db.Q("DELETE FROM b")

print("Testing Deduplication...")

# Mocking data for two sites with the exact same bonus
b1 = {'id': '101', 'name': 'Welcome', 'amount': 100, 'rollover': 30, 'minwithdraw': 50, 'maxwithdraw': 500}
b2 = {'id': '101', 'name': 'Welcome', 'amount': 100, 'rollover': 30, 'minwithdraw': 50, 'maxwithdraw': 500}

# Site 1
print("Processing Site 1...")
k1 = b1; fp1 = filter.gen_fp(k1)
db.Q("REPLACE INTO b(uid,eid,u,v,pv,raw,fp,mirrors) VALUES (?,?,?,?,?,?,?,?)", 
     ("site1|101", "101", "site1.com", 100.0, 45.0, json.dumps(b1), fp1, "site1.com"))

# Site 2 (Same bonus)
print("Processing Site 2...")
k2 = b2; fp2 = filter.gen_fp(k2)
existing = db.Q("SELECT uid, mirrors FROM b WHERE fp=?", (fp2,))
if existing:
    uid, mirrors = existing[0]
    new_mirrors = f"{mirrors},site2.com"
    db.Q("UPDATE b SET mirrors=? WHERE uid=?", (new_mirrors, uid))

# Verify
print("Verifying...")
rows = db.Q("SELECT uid, mirrors FROM b")
print(f"Total Rows: {len(rows)}")
for r in rows: print(f"Row: {r}")

assert len(rows) == 1
assert "site1.com" in rows[0][1]
assert "site2.com" in rows[0][1]

print("All deduplication tests passed!")
