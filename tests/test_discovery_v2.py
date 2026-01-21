import unittest
import sys
import os
from util.discover import e_ou

class TestDiscoveryV2(unittest.TestCase):
    def test_extract_standard_urls(self):
        text = "Check out https://casino1.com and http://mirror2.net"
        found = e_ou(text)
        self.assertIn("https://casino1.com", found)
        self.assertIn("http://mirror2.net", found)

    def test_extract_bracket_obfuscation(self):
        text = "New links: mirror3[.]com and site-a[.]co[.]uk"
        found = e_ou(text)
        self.assertIn("mirror3.com", found)
        self.assertIn("site-a.co.uk", found)

    def test_extract_space_obfuscation(self):
        text = "Try mirror4 . com or site-b . net / bonus"
        found = e_ou(text)
        # We expect normalized URLs
        self.assertIn("mirror4.com", found)
        self.assertIn("site-b.net/bonus", found)

    def test_extract_mixed_content(self):
        text = """
        Here is the updated list:
        1. https://real-site.com
        2. obfuscated[.]net
        3. spacey . org
        """
        found = e_ou(text)
        self.assertEqual(len(found), 3)
        self.assertIn("https://real-site.com", found)
        self.assertIn("obfuscated.net", found)
        self.assertIn("spacey.org", found)

if __name__ == "__main__":
    unittest.main()