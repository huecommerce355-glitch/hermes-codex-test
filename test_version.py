import unittest

from version import get_version


class TestVersion(unittest.TestCase):
    def test_get_version(self):
        self.assertEqual(get_version(), "1.0.0")


if __name__ == "__main__":
    unittest.main()
