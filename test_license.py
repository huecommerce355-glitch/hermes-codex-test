import os


class TestLicense:
    def test_license_file_exists(self):
        """LICENSE_INFO.md must exist in repo root."""
        assert os.path.exists("LICENSE_INFO.md"), "LICENSE_INFO.md not found"

    def test_license_contains_mit(self):
        """LICENSE_INFO.md must contain 'Project License: MIT'."""
        with open("LICENSE_INFO.md") as f:
            content = f.read()
        assert "Project License: MIT" in content, "Missing MIT declaration"

    def test_license_contains_permission_text(self):
        """LICENSE_INFO.md must contain standard MIT permission grant."""
        with open("LICENSE_INFO.md") as f:
            content = f.read()
        assert "Permission is hereby granted" in content, "Missing MIT grant text"
