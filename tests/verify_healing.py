
import sqlite3
import os
import db
import network
import network_health as nh
from datetime import datetime, timedelta

def setup_test_db():
    db.I()
    db.Q("DELETE FROM proxy_health")
    db.Q("DELETE FROM ip_cache")

def test_healing_flow():
    setup_test_db()
    
    # 1. Add 2 proxies
    p1 = "1.1.1.1:80"
    p2 = "2.2.2.2:80"
    db.Q("INSERT INTO proxy_health (proxy, status) VALUES (?, 'active')", (p1,))
    db.Q("INSERT INTO proxy_health (proxy, status) VALUES (?, 'active')", (p2,))
    
    print(f"Initial proxies: {p1}, {p2}")
    
    # 2. Get next (should be p1)
    # We mock the AbuseIPDB check by populating the cache
    db.Q("INSERT INTO ip_cache (ip, score) VALUES (?, ?)", ("1.1.1.1", 99)) # Bad
    db.Q("INSERT INTO ip_cache (ip, score) VALUES (?, ?)", ("2.2.2.2", 0))  # Good
    
    print("Requesting healthy proxy (p1 is cached as BAD, p2 as GOOD)...")
    selected = network.g_nhp("dummy_key")
    
    print(f"Selected proxy: {selected}")
    if selected == p2:
        print("✅ Correctly skipped burned p1 and selected p2.")
    else:
        print(f"❌ Failed to skip p1. Selected: {selected}")

    # 3. Check p1 status in DB
    res = db.Q("SELECT status, burn_count FROM proxy_health WHERE proxy=?", (p1,))
    print(f"p1 Status: {res[0][0]}, Burn Count: {res[0][1]}")
    if res[0][0] == 'cooling' and res[0][1] == 1:
        print("✅ p1 correctly moved to cooling with burn_count 1.")
    else:
        print("❌ p1 status incorrect.")

if __name__ == "__main__":
    test_healing_flow()
