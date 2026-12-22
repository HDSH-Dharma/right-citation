from abc import ABC, abstractmethod

from right_citation.models.plan_item import PlanItem
from right_citation.models.verdict import Verdict


class StepChecker(ABC):
    """Decides whether an abstract supports taking a step for a goal."""

    @property
    @abstractmethod
    def name(self) -> str: ...

    @abstractmethod
    def check(self, item: PlanItem) -> Verdict: ...
