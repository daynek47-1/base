import unittest
from deduplication import c_nm, c_sm, i_fm

class TestDeduplication(unittest.TestCase):
    def test_clean_name(self):
        self.assertEqual(c_nm("<b>Welcome</b>"), "welcome")
        self.assertEqual(c_nm("  Bonus  Name  "), "bonus name")
        self.assertEqual(c_nm(None), "")
        self.assertEqual(c_nm("<h1>PROMO</h1>"), "promo")
        self.assertEqual(c_nm("First Deposit Bonus!"), "first deposit bonus!")

    def test_calculate_similarity(self):
        # High similarity
        self.assertGreater(c_sm("Welcome Bonus", "Welcome Offer"), 0.5)
        self.assertEqual(c_sm("Welcome Bonus", "Welcome Bonus"), 1.0)
        self.assertGreater(c_sm("<b>Welcome</b>", "Welcome"), 0.99)
        
        # Real-world examples found during research
        self.assertGreater(c_sm("First Deposit Bonus", "1st Deposit Bonus"), 0.8)
        self.assertGreater(c_sm("Special Whatsapp $77", "Special Whatsapp $57"), 0.9)

    def test_is_fuzzy_match(self):
        # Default threshold 0.80
        self.assertTrue(i_fm("First Deposit Bonus", "1st Deposit Bonus"))
        self.assertTrue(i_fm("Welcome Bonus", "Welcome Bonus!"))
        
        # Should not match significantly different strings even if some parts match
        self.assertFalse(i_fm("First Deposit Bonus", "Second Deposit Bonus", th=0.9))
        self.assertFalse(i_fm("Level I", "Level II", th=0.9))
        
        # Case insensitive check (already handled by clean_name)
        self.assertTrue(i_fm("WELCOME", "welcome"))

    def test_edge_cases(self):
        self.assertTrue(i_fm("", ""))
        self.assertFalse(i_fm("Something", ""))
        self.assertFalse(i_fm(None, "Something"))

if __name__ == "__main__":
    unittest.main()