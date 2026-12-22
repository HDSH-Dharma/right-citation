from right_citation.checking.step_checker import StepChecker
from right_citation.config import FLAG, PASS
from right_citation.findings.condition_reader import ConditionReader
from right_citation.models.plan_item import PlanItem
from right_citation.models.verdict import Verdict


class GoalRule(StepChecker):
    """Baseline R0, no model and no abstract: flags a step that does not mention the goal's condition. What it gets
    right can be answered without reading the source."""

    name = "rule R0"

    def __init__(self, reader: ConditionReader):
        self._reader = reader

    def check(self, item: PlanItem) -> Verdict:
        if self._reader.read(item.goal) <= self._reader.read(item.step):
            return Verdict(PASS, "The step mentions the goal's condition.")
        return Verdict(FLAG, "The step does not mention the goal's condition.")
