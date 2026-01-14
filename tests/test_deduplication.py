import unittest
from deduplication import clean_name, calculate_similarity, is_fuzzy_match

class TestDeduplication(unittest.TestCase):
    def test_clean_name(self):
        self.assertEqual(clean_name("<b>Welcome</b>"), "welcome")
        self.assertEqual(clean_name("  Bonus  Name  "), "bonus name")
        self.assertEqual(clean_name(None), "")

    def test_calculate_similarity(self):
        self.assertGreater(calculate_similarity("Welcome Bonus", "Welcome Offer"), 0.5)
        self.assertEqual(calculate_similarity("Welcome Bonus", "Welcome Bonus"), 1.0)
        self.assertGreater(calculate_similarity("<b>Welcome</b>", "Welcome"), 0.99)

    def test_is_fuzzy_match(self):
        self.assertTrue(is_fuzzy_match("First Deposit Bonus", "1st Deposit Bonus", threshold=0.85))
        self.assertFalse(is_fuzzy_match("Bonus I", "Bonus II", threshold=0.95))

if __name__ == "__main__":
    unittest.main()