import db
import search
import os

# Initialize DB and FTS
db.I()

# Insert mock data
print("Inserting mock data...")
db.Q("REPLACE INTO b(uid, eid, u, v, pv, raw) VALUES (?,?,?,?,?,?)", 
     ("site1|1", "1", "https://site1.com", 100.0, 45.5, '{"name": "Welcome Bonus", "desc": "100% up to $100"}'))
db.Q("REPLACE INTO b(uid, eid, u, v, pv, raw) VALUES (?,?,?,?,?,?)", 
     ("site2|2", "2", "https://site2.com", 50.0, 80.0, '{"name": "Reload Super", "desc": "50% reload for VIP"}'))

print("Testing search...")

# Test 1: Simple keyword
print("\nTest 1: Search for 'Welcome'")
res1 = search.search("Welcome")
for r in res1: print(f"Found: {r[4]}")
assert len(res1) > 0

# Test 2: Min PV
print("\nTest 2: Search for 'Reload' with PV >= 60")
res2 = search.search("Reload", min_pv=60)
for r in res2: print(f"Found: {r[4]} (PV: {r[3]})")
assert len(res2) == 1

print("\nAll search tests passed!")
