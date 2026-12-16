import unittest
from omega.navigation import address_target, navigation_allowed

class NavigationTests(unittest.TestCase):
    def test_domain(self):
        self.assertEqual(address_target("example.org"), "https://example.org")
    def test_https(self):
        self.assertTrue(navigation_allowed("https://example.org/a?q=b"))
    def test_port(self):
        self.assertTrue(navigation_allowed("https://example.org:443"))
    def test_reject_schemes(self):
        for url in ("http://example.org", "file:///tmp/x", "javascript:alert(1)", "data:text/html,x", "intent://x", "about:blank"):
            with self.subTest(url=url):
                self.assertFalse(navigation_allowed(url))
    def test_reject_credentials(self):
        self.assertFalse(navigation_allowed("https://user:pass@example.org"))
    def test_reject_invalid(self):
        for url in ("https://", "https://x:99999", "https://x:0", "https://[bad", "https://x\\y", "https://x y", "https://%65xample.org"):
            with self.subTest(url=url):
                self.assertFalse(navigation_allowed(url))
    def test_reject_input(self):
        with self.assertRaises(ValueError):
            address_target("javascript:alert(1)")
    def test_reject_empty(self):
        with self.assertRaises(ValueError):
            address_target(" ")
