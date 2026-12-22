from right_citation.checking.step_checker import StepChecker
from right_citation.config import FLAG, PASS
from right_citation.findings.condition_reader import ConditionReader
from right_citation.models.plan_item import PlanItem
from right_citation.models.verdict import Verdict


class CitationRule(StepChecker):
    """Baseline R1, no model: flags a step that states a condition the abstract never mentions."""

    name = "rule R1"

    def __init__(self, reader: ConditionReader):
        self._reader = reader

    def check(self, item: PlanItem) -> Verdict:
        if self._reader.read(item.step) <= self._reader.read(item.abstract):
            return Verdict(PASS, "Every condition in the step is in the abstract.")
        return Verdict(FLAG, "The step states a condition that is not in the abstract.")
