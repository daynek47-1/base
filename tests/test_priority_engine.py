
import unittest
import sqlite3
import os
import db
from filter import g_up

class TestPriorityEngine(unittest.TestCase):
    def setUp(self):
        self.db_path = "test_priority.db"
        self.original_C = db.C
        db.C = lambda: sqlite3.connect(self.db_path)
        db.I()

    def tearDown(self):
        db.C = self.original_C
        if os.path.exists(self.db_path):
            os.remove(self.db_path)

    def test_g_up_ranks_by_pv_and_filters_status(self):
        # Insert test URLs into 't'
        # u, m, status
        db.Q("INSERT INTO t (u, status) VALUES (?, ?)", ("http://high-pv.com", "active"))
        db.Q("INSERT INTO t (u, status) VALUES (?, ?)", ("http://low-pv.com", "active"))
        db.Q("INSERT INTO t (u, status) VALUES (?, ?)", ("http://purgatory.com", "purgatory"))
        db.Q("INSERT INTO t (u, status) VALUES (?, ?)", ("http://pruned.com", "pruned"))

        # Insert bonuses for these URLs into 'b'
        # uid, u, pv
        db.Q("INSERT INTO b (uid, u, pv) VALUES (?, ?, ?)", ("b1", "http://high-pv.com", 100))
        db.Q("INSERT INTO b (uid, u, pv) VALUES (?, ?, ?)", ("b2", "http://low-pv.com", 10))

        # Get priorities
        priorities = g_up()

        # Should only contain active sites
        self.assertIn("http://high-pv.com", priorities)
        self.assertIn("http://low-pv.com", priorities)
        self.assertNotIn("http://purgatory.com", priorities)
        self.assertNotIn("http://pruned.com", priorities)

        # Higher PV should have higher priority
        self.assertTrue(priorities["http://high-pv.com"] > priorities["http://low-pv.com"])

    def test_g_up_ranks_new_sites_below_successful_ones(self):
        # Successful site
        db.Q("INSERT INTO t (u, status) VALUES (?, ?)", ("http://success.com", "active"))
        db.Q("INSERT INTO b (uid, u, pv) VALUES (?, ?, ?)", ("b1", "http://success.com", 50))

        # New site (no bonuses in 'b' yet)
        db.Q("INSERT INTO t (u, status) VALUES (?, ?)", ("http://new.com", "active"))

        priorities = g_up()

        # Both should be present
        self.assertIn("http://success.com", priorities)
        self.assertIn("http://new.com", priorities)

        # Success should be ranked higher than new (0)
        self.assertEqual(priorities["http://new.com"], 0)
        # 50 individual + 50 domain = 100
        self.assertEqual(priorities["http://success.com"], 100)

    def test_g_up_ranks_by_domain_success(self):
        # Site A has bonuses
        db.Q("INSERT INTO t (u, status) VALUES (?, ?)", ("http://site-a.com/page1", "active"))
        db.Q("INSERT INTO b (uid, u, pv) VALUES (?, ?, ?)", ("b1", "http://site-a.com/page1", 100))

        # Site A has another page (new)
        db.Q("INSERT INTO t (u, status) VALUES (?, ?)", ("http://site-a.com/page2", "active"))

        # Site B is entirely new
        db.Q("INSERT INTO t (u, status) VALUES (?, ?)", ("http://site-b.com", "active"))

        priorities = g_up()

        # Site A page 2 should be prioritized over Site B because its domain is successful
        self.assertTrue(priorities["http://site-a.com/page2"] > priorities["http://site-b.com"])
        # Individual score + domain score would make page 1 highest
        self.assertTrue(priorities["http://site-a.com/page1"] > priorities["http://site-a.com/page2"])

if __name__ == '__main__':
    unittest.main()
