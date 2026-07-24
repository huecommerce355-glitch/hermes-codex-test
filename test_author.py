import pytest
from author import get_author, AUTHOR


class TestAuthor:
    def test_get_author_returns_constant(self):
        """get_author() must return the AUTHOR constant."""
        assert get_author() == AUTHOR

    def test_get_author_returns_correct_value(self):
        """get_author() must return 'huecommerce355-glitch'."""
        assert get_author() == "huecommerce355-glitch"

    def test_author_constant_is_string(self):
        """AUTHOR must be a string type."""
        assert isinstance(AUTHOR, str)

    def test_author_constant_not_empty(self):
        """AUTHOR must not be empty."""
        assert len(AUTHOR) > 0

    def test_author_main_runs(self):
        """__main__ block must execute without error."""
        import subprocess
        result = subprocess.run(
            ["python3", "author.py"],
            capture_output=True, text=True
        )
        assert result.returncode == 0
        assert "huecommerce355-glitch" in result.stdout
