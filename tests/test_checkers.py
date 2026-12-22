import json
import unittest

from right_citation.checking.gemini_checker import GeminiChecker
from right_citation.checking.majority_checker import MajorityChecker
from right_citation.checking.prompts import PROMPTS
from right_citation.checking.step_checker import StepChecker
from right_citation.models.verdict import Verdict


class CannedChecker(StepChecker):
    name = "canned"

    def __init__(self, label):
        self._label = label

    def check(self, item):
        return Verdict(self._label, "x")


class CheckersTest(unittest.TestCase):
    def test_answers_other_than_pass_or_flag_are_invalid(self):
        for text in ("", "not json", "[]", '"pass"', "null", '{"verdict": "pass"}',
                     json.dumps({"verdict": "maybe", "reason": "x"}), json.dumps({"verdict": ["pass"], "reason": "x"})):
            self.assertTrue(GeminiChecker._read_answer(text).is_invalid, text)

    def test_readable_answers_are_kept(self):
        self.assertTrue(GeminiChecker._read_answer('{"verdict": "pass", "reason": "x"}').is_pass)
        self.assertTrue(GeminiChecker._read_answer('{"verdict": "flag", "reason": "x"}').is_flag)

    def test_majority(self):
        for labels, expected in (("pass pass flag", "pass"), ("flag invalid flag", "flag"),
                                 ("pass flag invalid", "invalid"), ("pass invalid invalid", "invalid")):
            checker = MajorityChecker("m", [CannedChecker(label) for label in labels.split()])
            self.assertEqual(checker.check(None).label, expected, labels)

    def test_prompts_do_not_give_v4_away(self):
        for system in PROMPTS.values():
            self.assertNotRegex(system.lower(), r"propos|untested|unless|except")


if __name__ == "__main__":
    unittest.main()
