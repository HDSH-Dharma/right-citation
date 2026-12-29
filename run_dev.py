"""
Runs the development items through both prompts and prints the gate decision.

  python run_dev.py          # pays nothing; rebuilds the report, or shows how many calls are missing and their cost
  python run_dev.py --paid   # makes the missing calls, with GEMINI_API_KEY from .env

Answers are cached, so an interrupted run continues where it stopped and a finished one needs no key.
"""
import argparse
from datetime import date

from dotenv import load_dotenv

from right_citation.checking.citation_rule import CitationRule
from right_citation.checking.condition_rule import ConditionRule
from right_citation.checking.gemini_checker import GeminiChecker
from right_citation.checking.goal_rule import GoalRule
from right_citation.checking.majority_checker import MajorityChecker
from right_citation.checking.prompts import PROMPTS
from right_citation.config import (ABSTRACTS_PATH, CACHE_DIR, DEV_BUDGET_IDR, DEV_SPLIT, EXPECTED_INPUT_TOKENS,
                                   EXPECTED_OUTPUT_TOKENS, FINDINGS_PATH, GATE_THRESHOLDS, RESULTS_DIR, ROOT, SAMPLES)
from right_citation.evaluation.cost_summary import CostSummary
from right_citation.evaluation.dev_gate import DevGate
from right_citation.evaluation.dev_report import render_dev_report
from right_citation.evaluation.dev_run import DevRun
from right_citation.evaluation.pass_table import PassTable
from right_citation.findings.abstract_library import AbstractLibrary
from right_citation.findings.condition_reader import ConditionReader
from right_citation.findings.finding_sheet import FindingSheet
from right_citation.findings.finding_validator import FindingValidator
from right_citation.llm.budget_guard import BudgetGuard
from right_citation.llm.gemini_client import GeminiClient
from right_citation.llm.price_list import PriceList
from right_citation.llm.response_cache import ResponseCache
from right_citation.models.finding import Finding
from right_citation.variants.variant_builder import VariantBuilder


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Development run and gate.")
    parser.add_argument("--paid", action="store_true", help="make the missing Gemini calls")
    return parser.parse_args()


def require_ready(findings: list[Finding]) -> None:
    if len(findings) not in GATE_THRESHOLDS:
        raise SystemExit(f"The gate needs one of {sorted(GATE_THRESHOLDS)} development findings; "
                         f"the sheet has {len(findings)}.")
    waiting = [finding.doi for finding in findings if not finding.is_approved]
    if waiting:
        raise SystemExit("Read results/dev_items.md, then set approved to yes for:\n- " + "\n- ".join(waiting))


def make_dev_run(findings: list[Finding], library: AbstractLibrary, cache: ResponseCache) -> DevRun:
    client = GeminiClient(cache, BudgetGuard(DEV_BUDGET_IDR, PriceList(), cache.all_responses()))
    reader = ConditionReader()
    model_checkers = [MajorityChecker(name, [GeminiChecker(client, name, system, sample) for sample in range(SAMPLES)])
                      for name, system in PROMPTS.items()]
    rules = [GoalRule(reader), CitationRule(reader), ConditionRule(reader)]
    return DevRun(VariantBuilder(library).build_items(findings), rules, model_checkers)


def describe_missing(calls: int) -> str:
    cost = calls * PriceList().cost_idr(EXPECTED_INPUT_TOKENS, EXPECTED_OUTPUT_TOKENS, date.today())
    return f"{calls} calls missing, about Rp{cost:,.0f} today. Run again with --paid to make them."


def write_report(dev_run: DevRun, cache: ResponseCache) -> None:
    checked_items = dev_run.run()
    decision = DevGate().decide(PassTable(checked_items))
    cost_lines = CostSummary(cache.all_responses(), PriceList()).describe()
    RESULTS_DIR.mkdir(exist_ok=True)
    (RESULTS_DIR / "dev_report.md").write_text(render_dev_report(checked_items, decision, cost_lines), encoding="utf-8")
    print(f"{decision.value}\nWrote results/dev_report.md")


def main() -> None:
    args = parse_args()
    load_dotenv(ROOT / ".env")
    library = AbstractLibrary.from_file(ABSTRACTS_PATH)
    cache = ResponseCache(CACHE_DIR)
    try:
        findings = FindingSheet(FINDINGS_PATH, FindingValidator(library, ConditionReader())).load_split(DEV_SPLIT)
        require_ready(findings)
        dev_run = make_dev_run(findings, library, cache)
        missing = dev_run.count_missing_calls()
        if missing and not args.paid:
            print(describe_missing(missing))
            return
        write_report(dev_run, cache)
    except (ValueError, RuntimeError) as error:
        raise SystemExit(str(error))


if __name__ == "__main__":
    main()
