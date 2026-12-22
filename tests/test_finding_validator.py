import unittest

from right_citation.findings.condition_reader import ConditionReader
from right_citation.findings.finding_validator import FindingValidator
from tests.samples import DOI, SENTENCE, make_finding, make_library


class FindingValidatorTest(unittest.TestCase):
    def find_problems(self, *findings, library=None):
        return FindingValidator(library or make_library(), ConditionReader()).find_problems(list(findings))

    def assert_rejected(self, expected_message, **changes):
        problems = self.find_problems(make_finding(**changes))
        self.assertTrue(any(DOI in problem and expected_message in problem for problem in problems), problems)

    def test_good_row_is_accepted(self):
        self.assertEqual(self.find_problems(make_finding()), [])

    def test_one_changed_word_in_the_source_is_rejected(self):
        self.assert_rejected("exact copy", source_sentence=SENTENCE.replace("reaches", "reached"))

    def test_same_doi_in_both_splits_is_rejected(self):
        problems = self.find_problems(make_finding(), make_finding(split="test"))
        self.assertIn(f"{DOI}: appears 2 times", problems[0])

    def test_number_missing_from_the_source_is_rejected(self):
        self.assert_rejected("not in source_sentence", expected="about 13%")

    def test_conditions_that_would_break_the_answer_key_are_rejected(self):
        self.assert_rejected("tested must", tested="30 °C", inside="30 °C")
        self.assert_rejected("inside must", inside="60 °C")
        self.assert_rejected("outside must", outside="50 °C")  # between tested values
        self.assert_rejected("outside must", outside="60 °C")  # reported in the abstract
        self.assert_rejected("outside must", outside="3 C")  # no such kind of condition in the abstract
        self.assert_rejected("trap must", trap="80 °C")

    def test_abstract_without_a_licence_is_rejected(self):
        problems = self.find_problems(make_finding(), library=make_library(license_name=None))
        self.assertIn("licence", problems[0])

    def test_empty_column_is_rejected(self):
        self.assert_rejected("empty column: outside", outside="")


if __name__ == "__main__":
    unittest.main()
