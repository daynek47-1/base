import unittest
from unittest.mock import MagicMock, patch
import json
from datetime import datetime

# We will implement this function in main.py
from main import process_bonus_deduplication 

class TestMainIntegration(unittest.TestCase):
    @patch('main.db.Q')
    @patch('main.f.is_fuzzy_duplicate')
    def test_process_bonus_deduplication_fuzzy_match(self, mock_is_fuzzy, mock_db_q):
        # Setup
        bonus = {"id": "101", "name": "Welcome Bonus!", "amount": 100}
        merchant_name = "TestCasino"
        site_url = "https://test.com"
        fp = "new_fp"
        pv = 10.5
        ex = datetime.now()
        
        # 1. Exact match check (fp) -> Returns None (no exact match)
        # 2. Fetch existing names for merchant -> Returns list of (name, uid, mirrors)
        # 3. Fetch specific record by name -> Returns (uid, mirrors)
        # 4. Update query
        mock_db_q.side_effect = [
            [], # 1. No exact match by fingerprint
            [("Welcome Bonus", "uid_123", "https://mirror1.com")], # 2. Existing names for merchant
            [], # 3. Update query (call count 3, index 2) - Wait, logic logic:
                # Logic:
                # 1. Select by fp -> empty
                # 2. Select by mname -> returns list
                # 3. is_fuzzy_duplicate -> returns "Welcome Bonus"
                # 4. Logic iterates list to find "Welcome Bonus" (no DB call)
                # 5. DB Update
        ]
        
        # Mock fuzzy match success
        mock_is_fuzzy.return_value = "Welcome Bonus"
        
        # Execute
        result = process_bonus_deduplication(bonus, merchant_name, site_url, fp, pv, ex)
        
        # Verify
        mock_is_fuzzy.assert_called_once()
        # Should have updated the existing record
        # Call 0: Select by fp
        # Call 1: Select by mname
        # Call 2: Update
        self.assertTrue("UPDATE b SET" in mock_db_q.call_args_list[2][0][0])
        self.assertEqual(result, "uid_123")

    @patch('main.db.Q')
    @patch('main.f.is_fuzzy_duplicate')
    def test_process_bonus_deduplication_no_match(self, mock_is_fuzzy, mock_db_q):
        # Setup
        bonus = {"id": "102", "name": "New Bonus", "amount": 50}
        merchant_name = "TestCasino"
        site_url = "https://test.com"
        fp = "unique_fp"
        pv = 5.0
        ex = None
        
        # 1. Exact match check -> None
        # 2. Fetch existing names -> List
        # 3. Insert query
        mock_db_q.side_effect = [
            [], # 1. No exact match
            [("Welcome Bonus", "uid_123", "https://mirror1.com")], # 2. Existing names
            [] # 3. Insert
        ]
        
        mock_is_fuzzy.return_value = None
        
        # Execute
        result = process_bonus_deduplication(bonus, merchant_name, site_url, fp, pv, ex)
        
        # Verify
        mock_is_fuzzy.assert_called_once()
        # Should have inserted new record
        self.assertTrue("REPLACE INTO b" in mock_db_q.call_args_list[2][0][0])
        self.assertIsNone(result)

if __name__ == "__main__":
    unittest.main()
