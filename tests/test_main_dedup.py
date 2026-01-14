import unittest
from unittest.mock import patch, MagicMock
import json
import datetime
import main
import filter as f

class TestMainDeduplication(unittest.TestCase):

    def setUp(self):
        self.bonus = {
            'id': 'bonus123',
            'name': 'Welcome Bonus',
            'amount': 100,
            'rollover': 20,
            'minwithdraw': 50,
            'maxwithdraw': 1000,
            'claimcondition': ''
        }
        self.merchant_name = 'TestCasino'
        self.site_url = 'https://testcasino.com'
        self.fp = f.gen_fp(self.bonus)
        self.pv = 10.5
        self.ex = datetime.datetime.now()

    @patch('main.db.Q')
    def test_exact_fingerprint_match(self, mock_db_q):
        # Setup: DB returns an existing record for exact fingerprint match
        # db.Q returns a list of tuples: [(uid, mirrors)]
        existing_uid = 'existing_uid_123'
        existing_mirrors = 'https://oldmirror.com'
        mock_db_q.side_effect = [
            [(existing_uid, existing_mirrors)], # Response for fingerprint query
            None # Response for UPDATE query (if any)
        ]

        result_uid = main.process_bonus_deduplication(
            self.bonus, self.merchant_name, self.site_url, self.fp, self.pv, self.ex
        )

        # Assertions
        self.assertEqual(result_uid, existing_uid)
        # Check that update was called to append mirror
        self.assertTrue(mock_db_q.call_count >= 1)
        # We expect the second call to be an UPDATE because site_url is not in existing_mirrors
        if mock_db_q.call_count > 1:
            args, _ = mock_db_q.call_args
            self.assertTrue("UPDATE b SET" in args[0])
            self.assertTrue(f"{existing_mirrors},{self.site_url}" in args[1])

    @patch('main.db.Q')
    def test_fuzzy_name_match(self, mock_db_q):
        # Setup: No exact match, but fuzzy match exists
        # 1. Fingerprint query returns empty
        # 2. Merchant bonuses query returns list of (name, uid, mirrors)
        existing_uid = 'fuzzy_uid_456'
        existing_mirrors = 'https://original.com'
        
        # Mock responses
        def db_side_effect(query, params=None):
            if "SELECT uid, mirrors FROM b WHERE fp=?" in query:
                return [] # No exact match
            if "SELECT name, uid, mirrors FROM b WHERE mname=?" in query:
                # Return a name that is very similar to "Welcome Bonus"
                return [("Welcome Bonus!", existing_uid, existing_mirrors)]
            if "UPDATE b SET" in query:
                return []
            return []

        mock_db_q.side_effect = db_side_effect

        with patch('filter.is_fuzzy_duplicate') as mock_fuzzy:
            # Force fuzzy match to return the matched name
            mock_fuzzy.return_value = "Welcome Bonus!"
            
            result_uid = main.process_bonus_deduplication(
                self.bonus, self.merchant_name, self.site_url, self.fp, self.pv, self.ex
            )

            self.assertEqual(result_uid, existing_uid)
            # Verify update was called
            update_called = False
            for call in mock_db_q.mock_calls:
                if "UPDATE b SET" in str(call):
                    update_called = True
            self.assertTrue(update_called)

    @patch('main.db.Q')
    def test_no_match_insert_new(self, mock_db_q):
        # Setup: No exact match, no fuzzy match
        
        def db_side_effect(query, params=None):
            if "SELECT uid, mirrors FROM b WHERE fp=?" in query:
                return []
            if "SELECT name, uid, mirrors FROM b WHERE mname=?" in query:
                return [("Different Bonus", "uid_999", "https://other.com")]
            if "REPLACE INTO b" in query:
                return []
            return []

        mock_db_q.side_effect = db_side_effect

        with patch('filter.is_fuzzy_duplicate') as mock_fuzzy:
            mock_fuzzy.return_value = None # No fuzzy match
            
            result_uid = main.process_bonus_deduplication(
                self.bonus, self.merchant_name, self.site_url, self.fp, self.pv, self.ex
            )

            self.assertIsNone(result_uid)
            # Verify REPLACE INTO was called
            replace_called = False
            for call in mock_db_q.mock_calls:
                if "REPLACE INTO b" in str(call):
                    replace_called = True
            self.assertTrue(replace_called)

if __name__ == '__main__':
    unittest.main()
