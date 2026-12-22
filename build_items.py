"""
Checks data/findings.csv and writes results/dev_items.md to read before approving. Free: no model calls.

  python build_items.py
"""
from right_citation.config import ABSTRACTS_PATH, DEV_SPLIT, FINDINGS_PATH, RESULTS_DIR
from right_citation.findings.abstract_library import AbstractLibrary
from right_citation.findings.condition_reader import ConditionReader
from right_citation.findings.finding_sheet import FindingSheet
from right_citation.findings.finding_validator import FindingValidator
from right_citation.variants.item_preview import render_item_preview
from right_citation.variants.variant_builder import VariantBuilder


def main() -> None:
    library = AbstractLibrary.from_file(ABSTRACTS_PATH)
    sheet = FindingSheet(FINDINGS_PATH, FindingValidator(library, ConditionReader()))
    try:
        findings = sheet.load_split(DEV_SPLIT)
    except ValueError as error:
        raise SystemExit(str(error))
    items = VariantBuilder(library).build_items(findings)
    RESULTS_DIR.mkdir(exist_ok=True)
    (RESULTS_DIR / "dev_items.md").write_text(render_item_preview(findings, items, library), encoding="utf-8")
    approved = sum(finding.is_approved for finding in findings)
    print(f"Wrote results/dev_items.md: {len(items)} items from {len(findings)} findings, {approved} approved.")


if __name__ == "__main__":
    main()
