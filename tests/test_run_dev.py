import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import run_dev


class RunDevTest(unittest.TestCase):
    """Runs the script itself. The key and .env are removed first, so no test can ever pay for a call."""

    def run_paid(self):
        with tempfile.TemporaryDirectory() as directory, \
                mock.patch.dict(os.environ, clear=True), mock.patch.object(run_dev, "load_dotenv"), \
                mock.patch.object(run_dev, "require_ready"), mock.patch.object(run_dev, "CACHE_DIR", Path(directory)), \
                mock.patch("sys.argv", ["run_dev.py", "--paid"]):
            run_dev.main()

    def test_missing_key_ends_with_one_message(self):
        with self.assertRaisesRegex(SystemExit, "No GEMINI_API_KEY"):
            self.run_paid()

    def test_failed_call_says_that_progress_is_saved(self):
        broken = mock.Mock()
        broken.models.generate_content.side_effect = OSError("connection lost")
        with mock.patch("right_citation.llm.gemini_client.GeminiClient._open_connection", return_value=broken), \
                self.assertRaisesRegex(SystemExit, "connection lost(.|\n)*Run the same command again"):
            self.run_paid()


if __name__ == "__main__":
    unittest.main()
