import io
import unittest
from contextlib import redirect_stdout

from hello import main


class TestHello(unittest.TestCase):
    def test_main_outputs_hello_hermes(self):
        output = io.StringIO()
        with redirect_stdout(output):
            main()

        self.assertEqual(output.getvalue(), "Hello Hermes\n")


if __name__ == "__main__":
    unittest.main()
