
import unittest
import os
import sqlite3
import db as d
from datetime import datetime, timedelta

class TestResearchDB(unittest.TestCase):
    def setUp(self):
        # Use a temporary test database
        self.db_path = "data/test_research.db"
        if os.path.exists(self.db_path):
            os.remove(self.db_path)
        
        # Monkey patch C to use test DB
        self.original_C = d.C
        d.C = lambda: sqlite3.connect(self.db_path)
        
        # Initialize schema
        d.I()
        
        # Add manual verification columns (since we just added them via migration)
        with d.C() as conn:
            conn.execute("ALTER TABLE t ADD COLUMN manual_verified_at DATETIME")
            conn.execute("ALTER TABLE t ADD COLUMN verification_status TEXT DEFAULT 'pending'")

    def tearDown(self):
        d.C = self.original_C
        if os.path.exists(self.db_path):
            os.remove(self.db_path)

    def test_get_research_backlog_priority(self):
        # 1. Add some sites
        # Site A: Cold (last scraped long ago)
        # Site B: High Error
        # Site C: Recently scraped, low error
        
        old_ts = (datetime.utcnow() - timedelta(days=10)).isoformat()
        new_ts = datetime.utcnow().isoformat()
        
        d.Q("INSERT INTO t(u, ts, failure_count, status) VALUES (?, ?, ?, ?)", 
            ("site-cold.com", old_ts, 0, 'active'))
        d.Q("INSERT INTO t(u, ts, failure_count, status) VALUES (?, ?, ?, ?)", 
            ("site-error.com", new_ts, 10, 'purgatory'))
        d.Q("INSERT INTO t(u, ts, failure_count, status) VALUES (?, ?, ?, ?)", 
            ("site-fresh.com", new_ts, 0, 'active'))
            
        # We expect get_research_backlog to return cold and error sites first
        backlog = d.get_research_backlog(limit=10)
        
        urls = [row[0] for row in backlog]
        self.assertIn("site-cold.com", urls)
        self.assertIn("site-error.com", urls)
        # site-fresh.com might be there too but lower priority (we'll check order if we implement sorting)
        
    def test_get_research_backlog_excludes_verified(self):
        d.Q("INSERT INTO t(u, verification_status) VALUES (?, ?)", 
            ("site-verified.com", 'verified'))
        d.Q("INSERT INTO t(u, verification_status) VALUES (?, ?)", 
            ("site-pending.com", 'pending'))
            
        backlog = d.get_research_backlog()
        urls = [row[0] for row in backlog]
        
        self.assertIn("site-pending.com", urls)
        self.assertNotIn("site-verified.com", urls)

    def test_update_verification_status(self):
        d.Q("INSERT INTO t(u) VALUES (?)", ("site-to-verify.com",))
        
        d.update_verification_status("site-to-verify.com", "verified")
        
        res = d.Q("SELECT verification_status, manual_verified_at FROM t WHERE u=?", ("site-to-verify.com",))
        status, verified_at = res[0]
        
        self.assertEqual(status, "verified")
        self.assertIsNotNone(verified_at)

if __name__ == "__main__":
    unittest.main()
