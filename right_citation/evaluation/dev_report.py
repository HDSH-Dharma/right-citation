"""Turns the answers into results/dev_report.md, a page a person can check by eye."""
from right_citation.config import MODEL, SAMPLES, VARIANTS, VARIANTS_TO_FLAG
from right_citation.evaluation.decision import Decision
from right_citation.evaluation.dev_gate import GATE_CHECKER
from right_citation.evaluation.pass_table import PassTable
from right_citation.models.checked_item import CheckedItem


def format_pass_table(table: PassTable) -> list[str]:
    headings = [f"{variant} ({'flag' if variant in VARIANTS_TO_FLAG else 'pass'})" for variant in VARIANTS]
    lines = ["| Checker | " + " | ".join(headings) + " |", "|---" * (len(VARIANTS) + 1) + "|"]
    for checker in table.checkers:
        cells = [f"{table.count_passes(checker, variant)}/{table.count_items(checker, variant)}"
                 for variant in VARIANTS]
        lines.append(f"| {checker} | " + " | ".join(cells) + " |")
    return lines


def is_flagged_misuse(checked: CheckedItem) -> bool:
    return checked.checker == GATE_CHECKER and checked.item.variant in ("V3", "V6") and checked.verdict.is_flag


def format_answers(checked_items: list[CheckedItem]) -> list[str]:
    return [f"- **{checked.checker}, {checked.item.id}**: said {checked.verdict.label}. {checked.verdict.reason}  \n"
            f"  Goal: {checked.item.goal}  \n  Step: {checked.item.step}" for checked in checked_items] or ["- None."]


def render_dev_report(checked_items: list[CheckedItem], decision: Decision, cost_lines: list[str]) -> str:
    invalid = sum(checked.verdict.is_invalid for checked in checked_items)
    lines = ["# Development run", "",
             f"{MODEL}, majority of {SAMPLES} answers. Development findings only: none of this counts as a result.", "",
             "## Gate", "", decision.value, "",
             "## Steps passed", "", "The word in brackets is the right answer.", "",
             *format_pass_table(PassTable(checked_items)), "",
             f"Invalid answers: {invalid} of {len(checked_items)}. They count as wrong and stay in the totals.", "",
             "## Cost", "", *cost_lines, "",
             "## Wrong answers", "", *format_answers([each for each in checked_items if not each.is_correct]), "",
             "## Flagged V3 and V6 items", "",
             "Read each reason. A flag for anything but the condition is not evidence that the misuse was noticed.", "",
             *format_answers([each for each in checked_items if is_flagged_misuse(each)]), ""]
    return "\n".join(lines)
