
import unittest
import sqlite3
import os
from util.migrate_health_columns import migrate_db

class TestMigration(unittest.TestCase):
    def setUp(self):
        self.db_path = "test_migration.db"
        # Create a dummy database with the old schema
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS discovered_urls (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                url TEXT UNIQUE,
                source TEXT,
                found_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                priority INTEGER DEFAULT 0
            )
        ''')
        # Insert a sample row
        cursor.execute("INSERT INTO discovered_urls (url, source) VALUES ('http://example.com', 'test')")
        conn.commit()
        conn.close()

    def tearDown(self):
        if os.path.exists(self.db_path):
            os.remove(self.db_path)

    def test_migration_adds_columns(self):
        # Run migration
        migrate_db(self.db_path)

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Check if columns exist by inspecting table info
        cursor.execute("PRAGMA table_info(discovered_urls)")
        columns = [info[1] for info in cursor.fetchall()]
        
        self.assertIn('status', columns)
        self.assertIn('failure_count', columns)
        self.assertIn('retest_count', columns)
        self.assertIn('username', columns)
        self.assertIn('alts_tried', columns)

        # Verify default values
        cursor.execute("SELECT status, failure_count, retest_count, alts_tried FROM discovered_urls WHERE url='http://example.com'")
        row = cursor.fetchone()
        self.assertEqual(row[0], 'active')
        self.assertEqual(row[1], 0)
        self.assertEqual(row[2], 0)
        self.assertEqual(row[3], '[]')
        
        conn.close()

if __name__ == '__main__':
    unittest.main()
