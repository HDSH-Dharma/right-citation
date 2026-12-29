import unittest

from right_citation.findings.condition_reader import ConditionReader


class ConditionReaderTest(unittest.TestCase):
    def assert_reads(self, text, kind, *values):
        self.assertEqual(ConditionReader().read(text), {(kind, value) for value in values}, text)

    def test_spacing_and_minus_signs_do_not_matter(self):
        for text in ("at −20 °C", "at -20°C", "at –20 ° C"):
            self.assert_reads(text, "temperature", -20)

    def test_lists_and_ranges_give_every_value(self):
        self.assert_reads("10, 25, and 40 °C", "temperature", 10, 25, 40)
        self.assert_reads("a range of 10−35 °C", "temperature", 10, 35)
        self.assert_reads("10 mg cm-2 and -30 °C", "temperature", -30)

    def test_rates(self):
        self.assert_reads("at C/2", "c_rate", 0.5)
        self.assert_reads("cycled 1C/2C", "c_rate", 1, 2)

    def test_charge_states(self):
        self.assert_reads("stored at 100% SOC", "state_of_charge", 100)
        self.assert_reads("a depth of discharge of 80 %", "depth_of_discharge", 80)

    def test_formulas_and_plain_numbers_are_not_conditions(self):
        self.assertFalse(ConditionReader().read("LiNi0.8Co0.1Mn0.1O2 lost 12% after 500 cycles"))


if __name__ == "__main__":
    unittest.main()
