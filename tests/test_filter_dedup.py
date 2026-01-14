import unittest
from unittest.mock import patch
import filter

class TestFilterDeduplication(unittest.TestCase):
    def test_is_fuzzy_duplicate_match(self):
        # Should match based on our deduplication logic
        existing_names = ["Welcome Bonus", "First Deposit"]
        new_name = "Welcome Bonus!"
        # We expect this to return the matching name from existing_names
        match = filter.is_fuzzy_duplicate(new_name, existing_names)
        self.assertEqual(match, "Welcome Bonus")

    def test_is_fuzzy_duplicate_no_match(self):
        existing_names = ["Welcome Bonus", "First Deposit"]
        new_name = "Weekly Reload"
        match = filter.is_fuzzy_duplicate(new_name, existing_names)
        self.assertIsNone(match)

    def test_is_fuzzy_duplicate_conflict(self):
        # Should NOT match due to conflicting numbers (handled by deduplication.py)
        existing_names = ["Deposit 10 Free"]
        new_name = "Deposit 20 Free"
        match = filter.is_fuzzy_duplicate(new_name, existing_names)
        self.assertIsNone(match)

if __name__ == "__main__":
    unittest.main()
