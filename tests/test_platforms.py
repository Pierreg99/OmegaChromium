import unittest
from importlib.metadata import PackageNotFoundError
from omega.platforms import inventory, TARGETS

class PlatformTests(unittest.TestCase):
    def test_desktop(self):
        for name in ('Windows', 'Linux', 'Darwin'):
            with self.subTest(name=name):
                self.assertIn('Chromium', TARGETS[name].engine)
    def test_android(self):
        self.assertIn('WebView', TARGETS['Android'].engine)
    def test_apple_mobile(self):
        for name in ('iOS', 'iPadOS'):
            self.assertEqual(TARGETS[name].state, 'planned')
    def test_unknown(self):
        self.assertEqual(inventory('Other', 'x')['source_state'], 'unsupported')
    def test_missing_packages(self):
        def missing(name):
            raise PackageNotFoundError(name)
        result = inventory('Linux', 'aarch64', missing)
        self.assertTrue(all(v is None for v in result['packages'].values()))
    def test_installed_is_not_accepted(self):
        result = inventory('Windows', 'AMD64', lambda _: 'test-version')
        self.assertEqual(result['native_acceptance'], 'NOT_RUN')
        self.assertEqual(result['packages']['PySide6'], 'test-version')
    def test_architecture(self):
        self.assertEqual(inventory('Darwin', 'arm64')['machine'], 'arm64')
