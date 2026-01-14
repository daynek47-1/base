import unittest
from deduplication import clean_name, calculate_similarity, is_fuzzy_match

class TestDeduplication(unittest.TestCase):
    def test_clean_name(self):
        self.assertEqual(clean_name("<b>Welcome</b>"), "welcome")
        self.assertEqual(clean_name("  Bonus  Name  "), "bonus name")
        self.assertEqual(clean_name(None), "")
        self.assertEqual(clean_name("<h1>PROMO</h1>"), "promo")
        self.assertEqual(clean_name("First Deposit Bonus!"), "first deposit bonus!")

    def test_calculate_similarity(self):
        # High similarity
        self.assertGreater(calculate_similarity("Welcome Bonus", "Welcome Offer"), 0.5)
        self.assertEqual(calculate_similarity("Welcome Bonus", "Welcome Bonus"), 1.0)
        self.assertGreater(calculate_similarity("<b>Welcome</b>", "Welcome"), 0.99)
        
        # Real-world examples found during research
        self.assertGreater(calculate_similarity("First Deposit Bonus", "1st Deposit Bonus"), 0.8)
        self.assertGreater(calculate_similarity("Special Whatsapp $77", "Special Whatsapp $57"), 0.9)

    def test_is_fuzzy_match(self):
        # Default threshold 0.85
        self.assertTrue(is_fuzzy_match("First Deposit Bonus", "1st Deposit Bonus"))
        self.assertTrue(is_fuzzy_match("Welcome Bonus", "Welcome Bonus!"))
        
        # Should not match significantly different strings even if some parts match
        self.assertFalse(is_fuzzy_match("First Deposit Bonus", "Second Deposit Bonus", threshold=0.9))
        self.assertFalse(is_fuzzy_match("Level I", "Level II", threshold=0.9))
        
        # Case insensitive check (already handled by clean_name)
        self.assertTrue(is_fuzzy_match("WELCOME", "welcome"))

    def test_edge_cases(self):
        self.assertTrue(is_fuzzy_match("", ""))
        self.assertFalse(is_fuzzy_match("Something", ""))
        self.assertFalse(is_fuzzy_match(None, "Something"))

if __name__ == "__main__":
    unittest.main()
