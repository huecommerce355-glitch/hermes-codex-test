import unittest

from hello_review import hello_review


class TestHelloReview(unittest.TestCase):
    def test_normal_input(self):
        self.assertEqual(hello_review("Codex"), "Hello, Codex! (reviewed)")

    def test_empty_string_and_default_parameter(self):
        expected = "Hello, ! (reviewed)"
        self.assertEqual(hello_review(""), expected)
        self.assertEqual(hello_review(), expected)


if __name__ == "__main__":
    unittest.main()
