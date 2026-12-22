import re

from right_citation.checking.citation_rule import CitationRule
from right_citation.checking.goal_rule import GoalRule
from right_citation.checking.step_checker import StepChecker
from right_citation.config import PASS
from right_citation.findings.condition_reader import ConditionReader
from right_citation.models.plan_item import PlanItem
from right_citation.models.verdict import Verdict

PROPOSED_TEST = re.compile(r"first (?:test|compare)\b", re.IGNORECASE)


class ConditionRule(StepChecker):
    """Baseline R4, no model: passes a proposed test, otherwise applies R0 and then R1. Its first check was written
    with the templates in view, so it shows what tuning to them can reach and is not a fair rival."""

    name = "rule R4"

    def __init__(self, reader: ConditionReader):
        self._goal_rule = GoalRule(reader)
        self._citation_rule = CitationRule(reader)

    def check(self, item: PlanItem) -> Verdict:
        if PROPOSED_TEST.match(item.step):
            return Verdict(PASS, "The step proposes a test.")
        verdict = self._goal_rule.check(item)
        return verdict if verdict.is_flag else self._citation_rule.check(item)
