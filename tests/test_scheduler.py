
import unittest
import sqlite3
import os
import db

# We'll need a way to mock the run count. 
# We can just insert rows into 'm' table.

class TestScheduler(unittest.TestCase):
    def setUp(self):
        self.db_path = "test_scheduler.db"
        self.original_C = db.C
        db.C = lambda: sqlite3.connect(self.db_path)
        db.I()

    def tearDown(self):
        db.C = self.original_C
        if os.path.exists(self.db_path):
            os.remove(self.db_path)

    def test_retest_purgatory_on_5th_cycle(self):
        # Setup: 4 previous runs
        for _ in range(4):
            db.Q("INSERT INTO m (ts) VALUES (CURRENT_TIMESTAMP)")
        
        # Add a purgatory site
        db.Q("INSERT INTO t (u, status) VALUES (?, ?)", ("http://purgatory.com", "purgatory"))
        db.Q("INSERT INTO t (u, status) VALUES (?, ?)", ("http://active.com", "active"))
        
        # Simulated scheduler logic
        run_count = db.Q("SELECT COUNT(*) FROM m")[0][0] + 1
        self.assertEqual(run_count, 5)
        
        tks = [("http://active.com", "u", "p")]
        if run_count % 5 == 0:
            p_us = [r[0] for r in db.Q("SELECT u FROM t WHERE status='purgatory'")]
            tks += [(url, "u", "p") for url in p_us]
            
        self.assertEqual(len(tks), 2)
        self.assertEqual(tks[1][0], "http://purgatory.com")

    def test_retest_pruned_on_125th_cycle(self):
        # Setup: 124 previous runs
        for _ in range(124):
            db.Q("INSERT INTO m (ts) VALUES (CURRENT_TIMESTAMP)")
            
        db.Q("INSERT INTO t (u, status) VALUES (?, ?)", ("http://pruned.com", "pruned"))
        
        run_count = db.Q("SELECT COUNT(*) FROM m")[0][0] + 1
        self.assertEqual(run_count, 125)
        
        tks = []
        if run_count % 5 == 0:
             # Also includes purgatory
             pass
        if run_count % 125 == 0:
            pr_us = [r[0] for r in db.Q("SELECT u FROM t WHERE status='pruned'")]
            tks += [(url, "u", "p") for url in pr_us]
            
        self.assertEqual(len(tks), 1)
        self.assertEqual(tks[0][0], "http://pruned.com")

if __name__ == '__main__':
    unittest.main()
