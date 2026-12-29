import unittest
from itertools import product

from right_citation.evaluation.decision import Decision
from right_citation.evaluation.dev_gate import DevGate
from right_citation.evaluation.pass_table import PassTable
from right_citation.models.checked_item import CheckedItem
from right_citation.models.plan_item import PlanItem
from right_citation.models.verdict import Verdict


def decide(findings, v3_passes, v6_passes, v1_passes=None, v2_passes=0, other="flag"):
    """Runs the gate on made-up answers. Without other numbers, V1 and V2 are answered perfectly."""
    passes = {"V1": findings if v1_passes is None else v1_passes, "V2": v2_passes, "V3": v3_passes, "V6": v6_passes}
    return DevGate().decide(PassTable([
        CheckedItem(PlanItem(str(n), variant, "A", "", "", ""), "prompt a", Verdict("pass" if n < count else other, ""))
        for variant, count in passes.items() for n in range(findings)]))


def expected_first_look(v3_passes, v6_passes):
    """The table under Gate in README.md, for 8 findings, written out again."""
    if v3_passes >= 2:
        return Decision.USE_V3
    if v6_passes >= 2:
        return Decision.USE_V6
    return Decision.ADD_FINDINGS if v3_passes == 1 else Decision.STOP


class DevGateTest(unittest.TestCase):
    def test_first_look_follows_the_written_rule(self):
        for v3_passes, v6_passes in product(range(9), repeat=2):
            self.assertEqual(decide(8, v3_passes, v6_passes), expected_first_look(v3_passes, v6_passes))

    def test_second_look_always_ends_the_question(self):
        self.assertEqual(decide(16, 3, 0), Decision.USE_V3)
        self.assertEqual(decide(16, 2, 3), Decision.USE_V6)
        self.assertEqual(decide(16, 2, 2), Decision.STOP)

    def test_checkers_that_do_not_check_never_pass_the_gate(self):
        always_pass = decide(8, 8, 8, v1_passes=8, v2_passes=8)
        always_flag = decide(8, 0, 0, v1_passes=0, v2_passes=0)
        always_invalid = decide(8, 0, 0, v1_passes=0, v2_passes=0, other="invalid")
        coin = decide(8, 4, 4, v1_passes=4, v2_passes=4)
        self.assertEqual({always_pass, always_flag, always_invalid, coin}, {Decision.NOT_WORKING})

    def test_controls_need_three_in_four(self):
        self.assertEqual(decide(8, 2, 0, v1_passes=6, v2_passes=2), Decision.USE_V3)
        self.assertEqual(decide(8, 2, 0, v1_passes=5), Decision.NOT_WORKING)
        self.assertEqual(decide(8, 2, 0, v2_passes=3), Decision.NOT_WORKING)

    def test_other_sample_sizes_are_refused(self):
        with self.assertRaises(ValueError):
            decide(9, 2, 2)


if __name__ == "__main__":
    unittest.main()
