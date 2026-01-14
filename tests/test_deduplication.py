import unittest
import difflib
import re

def clean_name(name):
    # Remove HTML tags
    name = re.sub(r'<[^>]+>', '', name)
    # Normalize whitespace
    name = ' '.join(name.split())
    return name.lower()

def similarity(s1, s2):
    return difflib.SequenceMatcher(None, clean_name(s1), clean_name(s2)).ratio()

class TestDeduplication(unittest.TestCase):
    def test_clean_name(self):
        self.assertEqual(clean_name("<b>Welcome</b>"), "welcome")
        self.assertEqual(clean_name("  Bonus  Name  "), "bonus name")

    def test_similarity(self):
        self.assertGreater(similarity("Welcome Bonus", "Welcome Offer"), 0.5)
        self.assertEqual(similarity("Welcome Bonus", "Welcome Bonus"), 1.0)
        self.assertGreater(similarity("<b>Welcome</b>", "Welcome"), 0.99)

if __name__ == "__main__":
    unittest.main()
