
import sqlite3
import os
import db
import config
import main
import json

def setup_test_db():
    db_path = "data/base.db"
    # Ensure tables exist
    db.I()
    # Clear table t and m for clean test
    db.Q("DELETE FROM t")
    db.Q("DELETE FROM m")
    db.Q("DELETE FROM b")

def test_lifecycle_flow():
    setup_test_db()
    
    # 1. Add an active URL
    url = "http://test-site.com"
    with open('in/urls.txt', 'w') as f:
        f.write(url + "\n")
        
    print("Initial Run (Active -> failure count 1)")
    db.Q("INSERT INTO t (u, status, failure_count) VALUES (?, 'active', 0)", (url,))
    # We'll mock the scrape to fail by not providing a valid network response
    # Actually, we can just call h_sf directly or run a small wrk loop
    main.h_sf(url)
    
    status, fc = db.Q("SELECT status, failure_count FROM t WHERE u=?", (url,))[0]
    print(f"Status: {status}, Failures: {fc}")
    
    print("Running 4 more times...")
    for _ in range(4):
        main.h_sf(url)
        
    status, fc = db.Q("SELECT status, failure_count FROM t WHERE u=?", (url,))[0]
    print(f"Status: {status}, Failures: {fc}")
    
    if status == 'purgatory':
        print("✅ Correctly moved to Purgatory after 5 failures.")
    else:
        print("❌ Failed to move to Purgatory.")

    print("\nVerifying Priority Filtering...")
    us, _ = config.p()
    if url not in us:
        print("✅ Purgatory site correctly excluded from main run.")
    else:
        print("❌ Purgatory site still in main run list.")

    print("\nSimulating Purgatory Retest Success...")
    main.h_ss(url, "testuser")
    status, fc, rc = db.Q("SELECT status, failure_count, retest_count FROM t WHERE u=?", (url,))[0]
    print(f"Status: {status}, FC: {fc}, RC: {rc}")
    if status == 'active':
        print("✅ Correctly returned to Active after success.")
    else:
        print("❌ Failed to return to Active.")

if __name__ == "__main__":
    test_lifecycle_flow()
