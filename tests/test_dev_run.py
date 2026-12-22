import os
import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest import mock

from right_citation.checking.gemini_checker import GeminiChecker
from right_citation.checking.majority_checker import MajorityChecker
from right_citation.evaluation.dev_run import DevRun
from right_citation.llm.budget_guard import BudgetExceeded, BudgetGuard
from right_citation.llm.gemini_client import GeminiCallFailed, GeminiClient
from right_citation.llm.price_list import PriceList
from right_citation.llm.response_cache import ResponseCache
from right_citation.variants.variant_builder import VariantBuilder
from tests.fake_api import FakeApi
from tests.samples import make_finding, make_library

ALL_CALLS = 6 * 3  # six variants, three samples
PLENTY = 1_000_000


class DevRunTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.cache = ResponseCache(Path(directory.name))
        self.items = VariantBuilder(make_library()).build_items([make_finding()])

    def make_run(self, api, limit_idr=PLENTY):
        budget = BudgetGuard(limit_idr, PriceList(), self.cache.all_responses())
        client = GeminiClient(self.cache, budget, api)
        return DevRun(self.items, [], [MajorityChecker("m", [GeminiChecker(client, "m", "s", n) for n in range(3)])])

    def test_interrupted_run_pays_only_for_what_is_missing(self):
        broken, healthy = FakeApi(calls_before_failure=5), FakeApi()
        with self.assertRaises(GeminiCallFailed):
            self.make_run(broken).run()
        saved = len(self.cache.all_responses())
        self.assertEqual(self.make_run(healthy).count_missing_calls(), ALL_CALLS - saved)
        self.make_run(healthy).run()
        self.assertEqual(broken.calls + healthy.calls, ALL_CALLS)

    def test_finished_run_needs_no_key(self):
        self.make_run(FakeApi()).run()
        with mock.patch.dict(os.environ, clear=True):
            self.assertEqual(len(self.make_run(None).run()), len(self.items))

    def test_unreadable_answers_are_kept_and_not_counted_as_passes(self):
        checked_items = self.make_run(FakeApi(text=None)).run()
        self.assertTrue(all(checked.verdict.is_invalid and not checked.is_correct for checked in checked_items))
        self.assertEqual(self.make_run(FakeApi()).count_missing_calls(), 0)

    def test_budget_stops_new_calls_and_remembers_earlier_runs(self):
        api = FakeApi()
        with self.assertRaises(BudgetExceeded):
            self.make_run(api, limit_idr=1).run()
        first_calls = api.calls
        self.assertLess(first_calls, ALL_CALLS)
        with self.assertRaises(BudgetExceeded):
            self.make_run(api, limit_idr=1).run()
        self.assertEqual(api.calls, first_calls)

    def test_price_doubles_in_january(self):
        december, january = (PriceList().cost_idr(1_000_000, 1_000_000, day)
                             for day in (date(2026, 12, 31), date(2027, 1, 1)))
        self.assertEqual((december, january), (83_700, 167_400))


if __name__ == "__main__":
    unittest.main()
