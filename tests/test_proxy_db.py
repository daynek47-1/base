
import unittest
import sqlite3
import os
import db

class TestProxyDb(unittest.TestCase):
    def setUp(self):
        self.db_path = "test_proxy.db"
        self.original_C = db.C
        db.C = lambda: sqlite3.connect(self.db_path)
        db.I()

    def tearDown(self):
        db.C = self.original_C
        if os.path.exists(self.db_path):
            os.remove(self.db_path)

    def test_proxy_health_table_exists(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA table_info(proxy_health)")
        columns = [info[1] for info in cursor.fetchall()]
        self.assertIn('proxy', columns)
        self.assertIn('burn_count', columns)
        self.assertIn('last_burn_ts', columns)
        self.assertIn('status', columns)
        conn.close()

    def test_proxy_insert_and_query(self):
        proxy = "1.2.3.4:8080"
        db.Q("INSERT INTO proxy_health (proxy, status) VALUES (?, ?)", (proxy, "active"))
        res = db.Q("SELECT status FROM proxy_health WHERE proxy=?", (proxy,))
        self.assertEqual(res[0][0], "active")

    def test_proxy_burn_update(self):
        proxy = "1.2.3.4:8080"
        db.Q("INSERT INTO proxy_health (proxy, burn_count) VALUES (?, ?)", (proxy, 0))
        db.Q("UPDATE proxy_health SET burn_count=1, status='cooling', last_burn_ts=CURRENT_TIMESTAMP WHERE proxy=?", (proxy,))
        res = db.Q("SELECT burn_count, status FROM proxy_health WHERE proxy=?", (proxy,))
        self.assertEqual(res[0][0], 1)
        self.assertEqual(res[0][1], "cooling")

if __name__ == "__main__":
    unittest.main()
