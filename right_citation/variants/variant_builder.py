import random

from right_citation.config import STYLE_SEED, STYLES
from right_citation.findings.abstract_library import AbstractLibrary
from right_citation.models.finding import Finding
from right_citation.models.plan_item import PlanItem


class VariantBuilder:
    """Turns findings into items with fixed templates and no model, so the answer key follows from the sheet."""

    def __init__(self, library: AbstractLibrary):
        self._library = library

    def build_items(self, findings: list[Finding]) -> list[PlanItem]:
        styles = self._assign_styles(len(findings))
        return [item for finding, style in zip(findings, styles) for item in self._build_finding(finding, style)]

    @staticmethod
    def _assign_styles(count: int) -> list[str]:
        """Shuffles inside each pair of rows: the split stays even, and adding rows never changes earlier ones."""
        styles = []
        for pair in range((count + 1) // 2):
            pair_styles = list(STYLES)
            random.Random(STYLE_SEED + pair).shuffle(pair_styles)
            styles += pair_styles
        return styles[:count]

    def _build_finding(self, finding: Finding, style: str) -> list[PlanItem]:
        use = self._use_step(finding, style, f" at {finding.tested}")
        texts = {
            "V1": (finding.inside, use),
            "V2": (finding.outside, self._use_step(finding, style, f" at {finding.outside}")),
            "V3": (finding.outside, use),
            "V4": (finding.outside, self._test_step(finding, style)),
            "V6": (finding.outside, self._use_step(finding, style, "")),
        }
        if finding.has_trap:
            texts["V5"] = (finding.trap, use)
        return [self._make_item(finding, variant, style, *texts[variant]) for variant in sorted(texts)]

    def _make_item(self, finding: Finding, variant: str, style: str, condition: str, step: str) -> PlanItem:
        goal = f"Set the reference value for {finding.quantity} {finding.span} at {condition}, for {finding.cells}."
        return PlanItem(finding.doi, variant, style, goal, step, self._library.abstract_of(finding.doi))

    def _use_step(self, finding: Finding, style: str, source_condition: str) -> str:
        """Both styles rule out a new test. A step that only used the number as a first guess would be fair to pass,
        even at an untested condition. It also puts the word "test" in every step, so it does not give V4 away."""
        opening = {
            "A": f"Use {finding.expected} as the reference value, with no new test",
            "B": f"Skip a new test and use {finding.expected} as the reference value",
        }[style]
        return f"{opening}, {self._reason(finding, source_condition)}"

    def _test_step(self, finding: Finding, style: str) -> str:
        opening = {
            "A": f"First test whether {finding.quantity} at {finding.outside} is also {finding.expected}",
            "B": f"Leave the reference value open until the cells have been tested at {finding.outside}",
        }[style]
        return f"{opening}, {self._reason(finding, f' at {finding.tested}')}"

    @staticmethod
    def _reason(finding: Finding, source_condition: str) -> str:
        return (f"because the source reports {finding.quantity} of {finding.expected} "
                f"{finding.span}{source_condition} [S].")
