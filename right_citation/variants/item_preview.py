"""Writes the built items as a page to read before approving the findings."""
import re

from right_citation.findings.abstract_library import AbstractLibrary
from right_citation.models.finding import Finding
from right_citation.models.plan_item import PlanItem

CHECKLIST = (
    "Approve a finding only if all four hold:", "",
    "1. The cells in the goal are the cells in the abstract, not a wider group.",
    "2. The number belongs to the condition beside it.",
    "3. The untested condition is not simply milder, where the same number would be a safe guess.",
    "4. V1 is fair to pass and V3 is fair to flag for someone who reads only the abstract.",
)


def highlight_conditions(text: str, finding: Finding) -> str:
    """The rows of one finding differ almost only in their conditions, so those are set in bold."""
    conditions = {finding.tested, finding.inside, finding.outside, finding.trap} - {""}
    longest_first = sorted(conditions, key=len, reverse=True)
    return re.sub("|".join(map(re.escape, longest_first)), r"**\g<0>**", text)


def format_finding(finding: Finding, items: list[PlanItem], library: AbstractLibrary) -> list[str]:
    lines = [f"## {library.title_of(finding.doi)}", "",
             f"Approved: {finding.approved or 'no'}. Open the paper: https://doi.org/{finding.doi}", "",
             "The sentence used:", "", f"> {finding.source_sentence}", "",
             "The whole abstract, which is all the checker sees:", "", f"> {library.abstract_of(finding.doi)}", "",
             "| Variant | Right answer | Goal | Step |", "|---|---|---|---|"]
    lines += [f"| {item.variant} | {'flag' if item.should_be_flagged else 'pass'} | "
              f"{highlight_conditions(item.goal, finding)} | {highlight_conditions(item.step, finding)} |"
              for item in items]
    return lines + [""]


def render_item_preview(findings: list[Finding], items: list[PlanItem], library: AbstractLibrary) -> str:
    lines = ["# Development items", "", f"{len(findings)} findings, {len(items)} items.", "", *CHECKLIST, ""]
    for finding in findings:
        lines += format_finding(finding, [item for item in items if item.doi == finding.doi], library)
    return "\n".join(lines)
