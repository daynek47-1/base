import unittest
import sys
import os
from unittest.mock import patch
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

class TestRecursion(unittest.TestCase):
    @patch('util.discover.f_nu')
    @patch('os.path.exists')
    def test_recursion_limit(self, mock_exists, mock_f_nu):
        mock_exists.return_value = False
        # Seed -> [Candidate1, Candidate2]
        # Candidate1 -> [Mirror1]
        # Candidate2 -> []
        # Mirror1 -> [DeepLink] (Should NOT be visited)
        
        from util.discover import r_d
        
        # Mock f_nu to return list of dicts as per new implementation
        def side_effect(url):
            if url == "http://seed.com":
                return [
                    {"url": "http://candidate1.com", "type": "candidate"},
                    {"url": "http://candidate2.com", "type": "candidate"}
                ]
            elif url == "http://candidate1.com":
                return [{"url": "http://mirror1.com", "type": "mirror"}]
            elif url == "http://candidate2.com":
                return []
            elif url == "http://mirror1.com":
                return [{"url": "http://deeplink.com", "type": "mirror"}]
            return []

        mock_f_nu.side_effect = side_effect
        
        seeds = ["http://seed.com"]
        r_d(seeds)
        
        # Check calls
        called_urls = [call.args[0] for call in mock_f_nu.call_args_list]
        self.assertIn("http://seed.com", called_urls)
        self.assertIn("http://candidate1.com", called_urls)
        self.assertIn("http://candidate2.com", called_urls)
        self.assertNotIn("http://mirror1.com", called_urls)
        self.assertEqual(len(called_urls), 3)

if __name__ == "__main__":
    unittest.main()