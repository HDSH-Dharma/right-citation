import csv
import io
import tempfile
import unittest
from pathlib import Path

from right_citation.findings.condition_reader import ConditionReader
from right_citation.findings.finding_sheet import FindingSheet
from right_citation.findings.finding_validator import FindingValidator
from tests.samples import make_finding, make_library


class FindingSheetTest(unittest.TestCase):
    """The sheet is edited by hand, so it comes back the way a spreadsheet program saves it."""

    def load(self, delimiter=",", encoding="utf-8", header=None):
        row = vars(make_finding())
        text = io.StringIO()
        csv.writer(text, delimiter=delimiter).writerows([header or list(row), list(row.values())])
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "findings.csv"
            path.write_bytes(text.getvalue().encode(encoding))
            return FindingSheet(path, FindingValidator(make_library(), ConditionReader())).load_split("dev")

    def test_excel_files_load_with_commas_or_semicolons(self):
        for delimiter in ",;":
            self.assertEqual(self.load(delimiter, "utf-8-sig"), [make_finding()], delimiter)

    def test_other_encodings_and_changed_headers_say_how_to_save(self):
        for changes in ({"encoding": "mac_roman"}, {"header": ["Column 1"]}):
            with self.assertRaisesRegex(ValueError, "Save data/findings.csv as CSV UTF-8"):
                self.load(**changes)


if __name__ == "__main__":
    unittest.main()
