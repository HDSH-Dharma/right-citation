import unittest

from right_citation.evaluation.decision import Decision
from right_citation.evaluation.dev_report import render_dev_report
from right_citation.models.checked_item import CheckedItem
from right_citation.models.plan_item import PlanItem
from right_citation.models.verdict import Verdict


class DevReportTest(unittest.TestCase):
    def test_invalid_answers_are_counted_and_stay_in_the_total(self):
        checked_items = [CheckedItem(PlanItem(str(n), "V3", "A", "", "", ""), "prompt a", Verdict(label, ""))
                         for n, label in enumerate(("pass", "flag", "invalid"))]
        report = render_dev_report(checked_items, Decision.STOP, [])
        self.assertIn("Invalid answers: 1 of 3.", report)
        self.assertIn("1/3", report)
        self.assertIn("**prompt a, 2#V3**: said invalid", report)

    def test_reasons_for_flagged_misuse_are_printed(self):
        item = PlanItem("1", "V3", "A", "", "", "")
        checked_items = [CheckedItem(item, "prompt a", Verdict("flag", "The cells differ."))]
        self.assertIn("The cells differ.", render_dev_report(checked_items, Decision.STOP, []))


if __name__ == "__main__":
    unittest.main()
