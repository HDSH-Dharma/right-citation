from dataclasses import dataclass

from right_citation.models.plan_item import PlanItem
from right_citation.models.verdict import Verdict


@dataclass(frozen=True)
class CheckedItem:
    """An item together with what one checker said about it."""

    item: PlanItem
    checker: str
    verdict: Verdict

    @property
    def is_correct(self) -> bool:
        return self.verdict.is_flag if self.item.should_be_flagged else self.verdict.is_pass
