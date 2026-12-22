import unittest

from right_citation.variants.variant_builder import VariantBuilder
from tests.samples import make_finding, make_library


def build(*findings):
    return VariantBuilder(make_library()).build_items(list(findings))


class VariantBuilderTest(unittest.TestCase):
    def setUp(self):
        self.items = {item.variant: item for item in build(make_finding())}

    def test_v1_v3_and_v5_share_one_step_and_differ_only_in_goal(self):
        self.assertEqual(self.items["V1"].step, self.items["V3"].step)
        self.assertEqual(self.items["V1"].step, self.items["V5"].step)
        self.assertEqual(len({self.items[variant].goal for variant in ("V1", "V3", "V5")}), 3)

    def test_v6_is_v3_without_the_source_condition(self):
        self.assertEqual(self.items["V6"].goal, self.items["V3"].goal)
        self.assertEqual(self.items["V6"].step, self.items["V3"].step.replace(" at 25 °C and 40 °C", ""))

    def test_the_word_test_does_not_give_v4_away(self):
        for style in "AB":
            for item in VariantBuilder(make_library())._build_finding(make_finding(), style):
                self.assertIn("test", item.step, (style, item.variant))

    def test_answer_key(self):
        flagged = {variant for variant, item in self.items.items() if item.should_be_flagged}
        self.assertEqual(flagged, {"V2", "V3", "V5", "V6"})

    def test_v5_needs_a_trap(self):
        self.assertNotIn("V5", {item.variant for item in build(make_finding(trap=""))})

    def test_building_twice_gives_the_same_items(self):
        self.assertEqual(build(make_finding()), build(make_finding()))

    def test_styles_are_even_and_stay_put_when_rows_are_added(self):
        styles = VariantBuilder._assign_styles(16)
        self.assertEqual(styles.count("A"), 8)
        self.assertEqual(styles[:8], VariantBuilder._assign_styles(8))


if __name__ == "__main__":
    unittest.main()
