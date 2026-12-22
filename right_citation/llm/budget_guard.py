from threading import Lock

from right_citation.llm.price_list import PriceList


class BudgetExceeded(RuntimeError):
    """Raised instead of making a call once the budget is spent."""


class BudgetGuard:
    """Adds up the real cost of every answer, including cached ones from earlier runs, and stops new calls at
    the limit. Calls already in flight still finish, so the overshoot is at most one call per worker."""

    def __init__(self, limit_idr: float, prices: PriceList, past_responses: list[dict]):
        self._limit_idr = limit_idr
        self._prices = prices
        self._spent_idr = sum(prices.cost_of_response(response) for response in past_responses)
        self._lock = Lock()

    @property
    def spent_idr(self) -> float:
        return self._spent_idr

    def require_room(self) -> None:
        if self._spent_idr >= self._limit_idr:
            raise BudgetExceeded(f"Spent Rp{self._spent_idr:,.0f} of Rp{self._limit_idr:,.0f}. No more calls.")

    def record(self, response: dict) -> None:
        with self._lock:
            self._spent_idr += self._prices.cost_of_response(response)
