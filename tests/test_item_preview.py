import unittest

from right_citation.variants.item_preview import highlight_conditions, render_item_preview
from right_citation.variants.variant_builder import VariantBuilder
from tests.samples import DOI, make_finding, make_library


class ItemPreviewTest(unittest.TestCase):
    def test_page_shows_all_that_is_needed_to_approve(self):
        library, finding = make_library(), make_finding()
        page = render_item_preview([finding], VariantBuilder(library).build_items([finding]), library)
        for needed in ("Uneven ageing", f"https://doi.org/{DOI}", finding.source_sentence, library.abstract_of(DOI)):
            self.assertIn(needed, page)

    def test_only_whole_conditions_are_bold(self):
        finding = make_finding(tested="0 °C and C/2", inside="0 °C and C/2", outside="−30 °C and C/2", trap="")
        self.assertEqual(highlight_conditions("goal at −30 °C and C/2, source at 0 °C and C/2", finding),
                         "goal at **−30 °C and C/2**, source at **0 °C and C/2**")


if __name__ == "__main__":
    unittest.main()
