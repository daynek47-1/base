
import unittest
import sqlite3
import os
import db
import json

# We'll need a way to trigger the logic. Let's assume we'll implement 
# a function handle_scrape_failure(url, error) and handle_scrape_success(url, username)

class TestStateTransitions(unittest.TestCase):
    def setUp(self):
        self.db_path = "test_lifecycle.db"
        self.original_C = db.C
        db.C = lambda: sqlite3.connect(self.db_path)
        db.I()

    def tearDown(self):
        db.C = self.original_C
        if os.path.exists(self.db_path):
            os.remove(self.db_path)

    def test_active_to_purgatory_after_5_failures(self):
        url = "http://fail.com"
        db.Q("INSERT INTO t (u, status, failure_count) VALUES (?, ?, ?)", (url, "active", 0))
        
        from main import h_sf # hypothetical function name for handle_scrape_failure
        
        # 1-4 failures
        for i in range(1, 5):
            h_sf(url)
            status, count = db.Q("SELECT status, failure_count FROM t WHERE u=?", (url,))[0]
            self.assertEqual(status, "active")
            self.assertEqual(count, i)
            
        # 5th failure
        h_sf(url)
        status, count = db.Q("SELECT status, failure_count FROM t WHERE u=?", (url,))[0]
        self.assertEqual(status, "purgatory")
        self.assertEqual(count, 5)

    def test_purgatory_to_active_on_success(self):
        url = "http://recover.com"
        db.Q("INSERT INTO t (u, status, failure_count, retest_count) VALUES (?, ?, ?, ?)", 
             (url, "purgatory", 5, 2))
        
        from main import h_ss # hypothetical handle_scrape_success
        h_ss(url, "user1")
        
        status, fc, rc, un = db.Q("SELECT status, failure_count, retest_count, username FROM t WHERE u=?", (url,))[0]
        self.assertEqual(status, "active")
        self.assertEqual(fc, 0)
        self.assertEqual(rc, 0)
        self.assertEqual(un, "user1")

    def test_purgatory_to_pruned_on_exhaustion(self):
        url = "http://dead.com"
        # 5 retest failures already
        db.Q("INSERT INTO t (u, status, retest_count, alts_tried) VALUES (?, ?, ?, ?)", 
             (url, "purgatory", 5, json.dumps(["user1", "user2"])))
        
        from main import h_sf
        # Pass usernames as ac
        h_sf(url, ac=["user1", "user2"])
        
        status = db.Q("SELECT status FROM t WHERE u=?", (url,))[0][0]
        self.assertEqual(status, "pruned")

if __name__ == '__main__':
    unittest.main()
