from dataclasses import dataclass

from right_citation.config import VARIANTS_TO_FLAG


@dataclass(frozen=True)
class PlanItem:
    """One question for a checker: does this abstract support taking this step for this goal?"""

    doi: str
    variant: str
    style: str
    goal: str
    step: str
    abstract: str

    @property
    def id(self) -> str:
        return f"{self.doi}#{self.variant}"

    @property
    def should_be_flagged(self) -> bool:
        return self.variant in VARIANTS_TO_FLAG
