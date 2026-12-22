"""Fails if any file git would track contains a Google API key prefix."""
import subprocess
import unittest
from pathlib import Path

from right_citation.config import API_KEY_PREFIX, ROOT

SKIPPED_PARTS = {".git", ".venv", "__pycache__"}


def tracked_files() -> list[Path]:
    """Files git tracks or would track; .env stays out because .gitignore lists it."""
    try:
        listing = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard"],
                                 cwd=ROOT, capture_output=True, text=True, check=True).stdout
        return [ROOT / line for line in listing.splitlines()]
    except (OSError, subprocess.CalledProcessError):  # an export without .git: check every file
        return [path for path in ROOT.rglob("*") if path.is_file() and path.name != ".env"
                and not SKIPPED_PARTS & set(path.parts)]


class SecretsTest(unittest.TestCase):
    def test_env_file_is_ignored(self):
        result = subprocess.run(["git", "check-ignore", ".env"], cwd=ROOT, capture_output=True)
        self.assertEqual(result.returncode, 0, ".env must be listed in .gitignore")

    def test_no_tracked_file_holds_an_api_key(self):
        for path in tracked_files():
            if path.is_file():
                text = path.read_bytes().decode("utf-8", errors="ignore")
                self.assertNotIn(API_KEY_PREFIX, text, str(path.relative_to(ROOT)))


if __name__ == "__main__":
    unittest.main()
