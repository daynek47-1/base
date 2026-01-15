import unittest
from unittest.mock import MagicMock, patch
import json
from datetime import datetime

from main import p_dd 

class TestMainIntegration(unittest.TestCase):
    @patch('main.d.Q')
    @patch('main.f.i_fd')
    def test_process_bonus_deduplication_fuzzy_match(self, mock_is_fuzzy, mock_db_q):
        # Setup
        bonus = {"id": "101", "name": "Welcome Bonus!", "amount": 100}
        merchant_name = "TestCasino"
        site_url = "https://test.com"
        fp = "new_fp"
        pv = 10.5
        ex = datetime.now()
        
        mock_db_q.side_effect = [
            [], # 1. No exact match by fingerprint
            [("Welcome Bonus", "uid_123", "https://mirror1.com")], # 2. Existing names for merchant
            [], # 3. Update query
        ]
        
        # Mock fuzzy match success
        mock_is_fuzzy.return_value = "Welcome Bonus"
        
        # Execute
        result = p_dd(bonus, merchant_name, site_url, fp, pv, ex)
        
        # Verify
        mock_is_fuzzy.assert_called_once()
        self.assertTrue("UPDATE b SET" in mock_db_q.call_args_list[2][0][0])
        self.assertEqual(result, "uid_123")

    @patch('main.d.Q')
    @patch('main.f.i_fd')
    def test_process_bonus_deduplication_no_match(self, mock_is_fuzzy, mock_db_q):
        # Setup
        bonus = {"id": "102", "name": "New Bonus", "amount": 50}
        merchant_name = "TestCasino"
        site_url = "https://test.com"
        fp = "unique_fp"
        pv = 5.0
        ex = None
        
        mock_db_q.side_effect = [
            [], # 1. No exact match
            [("Welcome Bonus", "uid_123", "https://mirror1.com")], # 2. Existing names
            [] # 3. Insert
        ]
        
        mock_is_fuzzy.return_value = None
        
        # Execute
        result = p_dd(bonus, merchant_name, site_url, fp, pv, ex)
        
        # Verify
        mock_is_fuzzy.assert_called_once()
        self.assertTrue("REPLACE INTO b" in mock_db_q.call_args_list[2][0][0])
        self.assertIsNone(result)

if __name__ == "__main__":
    unittest.main()