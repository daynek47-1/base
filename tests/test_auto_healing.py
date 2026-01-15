
import unittest
import sqlite3
import os
import db
import network
from datetime import datetime, timedelta

class TestAutoHealing(unittest.TestCase):
    def setUp(self):
        self.db_path = "test_healing.db"
        self.original_C = db.C
        db.C = lambda: sqlite3.connect(self.db_path)
        db.I()

    def tearDown(self):
        db.C = self.original_C
        if os.path.exists(self.db_path):
            os.remove(self.db_path)

    def test_mark_proxy_burned(self):
        proxy = "1.1.1.1:80"
        network.m_pb(proxy)
        res = db.Q("SELECT burn_count, status FROM proxy_health WHERE proxy=?", (proxy,))
        self.assertEqual(res[0][0], 1)
        self.assertEqual(res[0][1], "cooling")

    def test_get_next_healthy_proxy_basic(self):
        db.Q("INSERT INTO proxy_health (proxy, status) VALUES (?, ?)", ("1.1.1.1:80", "active"))
        p = network.g_nhp()
        self.assertEqual(p, "1.1.1.1:80")

    def test_get_next_healthy_proxy_cooling(self):
        # 1. Add a proxy that burned 1 time (12h cooling) 13 hours ago
        ts_expired = (datetime.utcnow() - timedelta(hours=13)).strftime("%Y-%m-%d %H:%M:%S")
        db.Q("INSERT INTO proxy_health (proxy, burn_count, last_burn_ts, status) VALUES (?, ?, ?, ?)", 
             ("expired.ip:80", 1, ts_expired, "cooling"))
        
        # 2. Add a proxy that burned 1 time 5 hours ago (still cooling)
        ts_active = (datetime.utcnow() - timedelta(hours=5)).strftime("%Y-%m-%d %H:%M:%S")
        db.Q("INSERT INTO proxy_health (proxy, burn_count, last_burn_ts, status) VALUES (?, ?, ?, ?)", 
             ("cooling.ip:80", 1, ts_active, "cooling"))

        p = network.g_nhp()
        self.assertEqual(p, "expired.ip:80")
        
        # Verify it was reset to active
        res = db.Q("SELECT status FROM proxy_health WHERE proxy=?", ("expired.ip:80",))
        self.assertEqual(res[0][0], "active")

    def test_blacklist_after_10_burns(self):
        proxy = "bad.ip:80"
        db.Q("INSERT INTO proxy_health (proxy, burn_count) VALUES (?, ?)", (proxy, 9))
        network.m_pb(proxy)
        res = db.Q("SELECT status FROM proxy_health WHERE proxy=?", (proxy,))
        self.assertEqual(res[0][0], "blacklisted")

if __name__ == "__main__":
    unittest.main()
