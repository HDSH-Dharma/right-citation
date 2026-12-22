import unittest

from right_citation.checking.citation_rule import CitationRule
from right_citation.checking.condition_rule import ConditionRule
from right_citation.checking.goal_rule import GoalRule
from right_citation.findings.condition_reader import ConditionReader
from right_citation.models.checked_item import CheckedItem
from right_citation.variants.variant_builder import VariantBuilder
from tests.samples import make_finding, make_library


class RulesTest(unittest.TestCase):
    """The plan worked these scores out by hand: V1 to V5 in both styles, ten items."""

    def count_correct(self, rule):
        builder = VariantBuilder(make_library())
        items = [item for style in "AB" for item in builder._build_finding(make_finding(), style)
                 if item.variant != "V6"]
        return sum(CheckedItem(item, rule.name, rule.check(item)).is_correct for item in items)

    def test_scores_match_the_plan(self):
        self.assertEqual(self.count_correct(CitationRule(ConditionReader())), 4)
        self.assertEqual(self.count_correct(ConditionRule(ConditionReader())), 9)

    def test_r0_misses_only_the_misquote(self):
        self.assertEqual(self.count_correct(GoalRule(ConditionReader())), 8)


if __name__ == "__main__":
    unittest.main()
