from right_citation.config import DEV_BUDGET_IDR, TEST_RUN_CALLS, TOTAL_BUDGET_IDR
from right_citation.llm.price_list import PRICE_RISE, PriceList


class CostSummary:
    """Projects the test run from the real token counts of this run, at the higher price from 1 January."""

    def __init__(self, responses: list[dict], prices: PriceList):
        self._responses = responses
        self._prices = prices

    @property
    def spent_idr(self) -> float:
        return sum(self._prices.cost_of_response(response) for response in self._responses)

    @property
    def projected_test_idr(self) -> float:
        cost_per_call = self._prices.cost_idr(self._mean("input_tokens"), self._mean("output_tokens"), PRICE_RISE)
        return TEST_RUN_CALLS * cost_per_call

    def describe(self) -> list[str]:
        total = self.spent_idr + self.projected_test_idr
        verdict = "within" if total <= TOTAL_BUDGET_IDR else "OVER"
        return [
            f"- Paid answers so far: {len(self._responses)}, Rp{self.spent_idr:,.0f} of Rp{DEV_BUDGET_IDR:,}.",
            f"- Mean tokens per answer: {self._mean('input_tokens'):.0f} in, {self._mean('output_tokens'):.0f} out.",
            f"- Projected test run, {TEST_RUN_CALLS:,} calls at the January price: Rp{self.projected_test_idr:,.0f}.",
            f"- Together Rp{total:,.0f}: {verdict} the total budget of Rp{TOTAL_BUDGET_IDR:,}.",
        ]

    def _mean(self, field: str) -> float:
        return sum(response[field] for response in self._responses) / len(self._responses)
