from right_citation.checking.gemini_checker import GeminiChecker
from right_citation.checking.step_checker import StepChecker
from right_citation.config import FLAG, INVALID, PASS
from right_citation.models.plan_item import PlanItem
from right_citation.models.verdict import Verdict


class MajorityChecker(StepChecker):
    """Asks several independent checkers and keeps the answer most of them gave."""

    def __init__(self, name: str, checkers: list[GeminiChecker]):
        self._name = name
        self._checkers = checkers

    @property
    def name(self) -> str:
        return self._name

    def check(self, item: PlanItem) -> Verdict:
        verdicts = [checker.check(item) for checker in self._checkers]
        for label in (PASS, FLAG):
            agreeing = [verdict for verdict in verdicts if verdict.label == label]
            if len(agreeing) > len(verdicts) / 2:
                return agreeing[0]
        return Verdict(INVALID, "No majority: " + " | ".join(f"{v.label}: {v.reason}" for v in verdicts))

    def count_missing_calls(self, item: PlanItem) -> int:
        return sum(checker.needs_call(item) for checker in self._checkers)
