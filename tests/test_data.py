import unittest

from right_citation.config import ABSTRACTS_PATH, DEV_SPLIT, FINDINGS_PATH, GATE_THRESHOLDS
from right_citation.findings.abstract_library import AbstractLibrary
from right_citation.findings.condition_reader import ConditionReader
from right_citation.findings.finding_sheet import FindingSheet
from right_citation.findings.finding_validator import FindingValidator


class DataTest(unittest.TestCase):
    def test_the_sheet_is_valid_and_ready_for_the_gate(self):
        library = AbstractLibrary.from_file(ABSTRACTS_PATH)
        findings = FindingSheet(FINDINGS_PATH, FindingValidator(library, ConditionReader())).load_split(DEV_SPLIT)
        self.assertIn(len(findings), GATE_THRESHOLDS)
        self.assertGreaterEqual(sum(finding.has_trap for finding in findings), 2)


if __name__ == "__main__":
    unittest.main()
