
import unittest
import sqlite3
import os
import db
from util.migrate_health_columns import migrate_db

class TestDbSchema(unittest.TestCase):
    def setUp(self):
        self.db_path = "test_migration.db"
        # Monkeypatch db.C to use test db
        self.original_C = db.C
        db.C = lambda: sqlite3.connect(self.db_path)

    def tearDown(self):
        db.C = self.original_C
        if os.path.exists(self.db_path):
            os.remove(self.db_path)

    def test_init_creates_correct_schema(self):
        # Run db initialization
        db.I()

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA table_info(t)")
        columns = [info[1] for info in cursor.fetchall()]
        
        expected = ['status', 'failure_count', 'retest_count', 'username', 'alts_tried']
        for col in expected:
            self.assertIn(col, columns)
        conn.close()

    def test_migration_adds_columns_to_old_schema(self):
        # Create a dummy database with the old schema
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS t (
                u TEXT PRIMARY KEY,
                m TEXT,
                p TEXT,
                g TEXT,
                a INTEGER DEFAULT 1,
                ts TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        cursor.execute("INSERT INTO t (u, m) VALUES ('http://example.com', 'test')")
        conn.commit()
        conn.close()

        # Run migration
        migrate_db(self.db_path)

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA table_info(t)")
        columns = [info[1] for info in cursor.fetchall()]
        
        self.assertIn('status', columns)
        self.assertIn('failure_count', columns)
        self.assertIn('retest_count', columns)
        self.assertIn('username', columns)
        self.assertIn('alts_tried', columns)

        # Verify default values
        cursor.execute("SELECT status, failure_count, retest_count, alts_tried FROM t WHERE u='http://example.com'")
        row = cursor.fetchone()
        self.assertEqual(row[0], 'active')
        self.assertEqual(row[1], 0)
        self.assertEqual(row[2], 0)
        self.assertEqual(row[3], '[]')
        
        conn.close()

if __name__ == '__main__':
    unittest.main()

if __name__ == '__main__':
    unittest.main()
