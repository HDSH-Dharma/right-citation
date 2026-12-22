from concurrent.futures import ThreadPoolExecutor
from itertools import product

from right_citation.checking.majority_checker import MajorityChecker
from right_citation.checking.step_checker import StepChecker
from right_citation.config import MAX_WORKERS
from right_citation.models.checked_item import CheckedItem
from right_citation.models.plan_item import PlanItem


class DevRun:
    """Puts every item to every checker. Only the model checkers can cost money."""

    def __init__(self, items: list[PlanItem], rules: list[StepChecker], model_checkers: list[MajorityChecker]):
        self._items = items
        self._rules = rules
        self._model_checkers = model_checkers

    def count_missing_calls(self) -> int:
        return sum(checker.count_missing_calls(item) for checker, item in product(self._model_checkers, self._items))

    def run(self) -> list[CheckedItem]:
        tasks = list(product(self._model_checkers + self._rules, self._items))
        executor = ThreadPoolExecutor(MAX_WORKERS)
        try:
            return list(executor.map(self._check_task, tasks))
        finally:
            executor.shutdown(cancel_futures=True)  # after an error, do not pay for the calls still queued

    @staticmethod
    def _check_task(task: tuple[StepChecker, PlanItem]) -> CheckedItem:
        checker, item = task
        return CheckedItem(item, checker.name, checker.check(item))
