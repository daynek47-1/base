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
        self.fp = f.g_fp(self.bonus)
        self.pv = 10.5
        self.ex = datetime.datetime.now()

    @patch('main.d.Q')
    def test_exact_fingerprint_match(self, mock_db_q):
        existing_uid = 'existing_uid_123'
        existing_mirrors = 'https://oldmirror.com'
        mock_db_q.side_effect = [
            [(existing_uid, existing_mirrors)],
            None
        ]

        result_uid = main.p_dd(
            self.bonus, self.merchant_name, self.site_url, self.fp, self.pv, self.ex
        )

        self.assertEqual(result_uid, existing_uid)
        self.assertTrue(mock_db_q.call_count >= 1)
        if mock_db_q.call_count > 1:
            args, _ = mock_db_q.call_args
            self.assertTrue("UPDATE b SET" in args[0])
            self.assertTrue(f"{existing_mirrors},{self.site_url}" in args[1])

    @patch('main.d.Q')
    def test_fuzzy_name_match(self, mock_db_q):
        existing_uid = 'fuzzy_uid_456'
        existing_mirrors = 'https://original.com'
        
        def db_side_effect(query, params=None):
            if "SELECT uid, mirrors FROM b WHERE fp=?" in query:
                return []
            if "SELECT name, uid, mirrors FROM b WHERE mname=?" in query:
                return [("Welcome Bonus!", existing_uid, existing_mirrors)]
            if "UPDATE b SET" in query:
                return []
            return []

        mock_db_q.side_effect = db_side_effect

        with patch('filter.i_fd') as mock_fuzzy:
            mock_fuzzy.return_value = "Welcome Bonus!"
            
            result_uid = main.p_dd(
                self.bonus, self.merchant_name, self.site_url, self.fp, self.pv, self.ex
            )

            self.assertEqual(result_uid, existing_uid)
            update_called = False
            for call in mock_db_q.mock_calls:
                if "UPDATE b SET" in str(call):
                    update_called = True
            self.assertTrue(update_called)

    @patch('main.d.Q')
    def test_no_match_insert_new(self, mock_db_q):
        def db_side_effect(query, params=None):
            if "SELECT uid, mirrors FROM b WHERE fp=?" in query:
                return []
            if "SELECT name, uid, mirrors FROM b WHERE mname=?" in query:
                return [("Different Bonus", "uid_999", "https://other.com")]
            if "REPLACE INTO b" in query:
                return []
            return []

        mock_db_q.side_effect = db_side_effect

        with patch('filter.i_fd') as mock_fuzzy:
            mock_fuzzy.return_value = None
            
            result_uid = main.p_dd(
                self.bonus, self.merchant_name, self.site_url, self.fp, self.pv, self.ex
            )

            self.assertIsNone(result_uid)
            replace_called = False
            for call in mock_db_q.mock_calls:
                if "REPLACE INTO b" in str(call):
                    replace_called = True
            self.assertTrue(replace_called)

if __name__ == '__main__':
    unittest.main()
