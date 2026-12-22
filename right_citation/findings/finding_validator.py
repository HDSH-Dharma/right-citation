import re
from collections import Counter

from right_citation.config import SPLITS
from right_citation.findings.abstract_library import AbstractLibrary
from right_citation.findings.condition_reader import ConditionReader
from right_citation.models.finding import Finding

NUMBER = re.compile(r"\d+(?:\.\d+)?")
OPTIONAL_FIELDS = ("trap", "approved")


class FindingValidator:
    """Finds rows whose answer key would be wrong. It cannot judge the science; that is the reader's job."""

    def __init__(self, library: AbstractLibrary, reader: ConditionReader):
        self._library = library
        self._reader = reader

    def find_problems(self, findings: list[Finding]) -> list[str]:
        counts = Counter(finding.doi for finding in findings)
        problems = [f"{doi}: appears {count} times; one abstract gives one finding, in one split"
                    for doi, count in counts.items() if count > 1]
        for finding in findings:
            problems += [f"{finding.doi}: {problem}" for problem in self._check_finding(finding)]
        return problems

    def _check_finding(self, finding: Finding) -> list[str]:
        empty = [name for name, value in vars(finding).items() if not value and name not in OPTIONAL_FIELDS]
        if empty:
            return [f"empty column: {', '.join(empty)}"]
        if finding.split not in SPLITS:
            return [f"split must be one of {', '.join(SPLITS)}"]
        if finding.doi not in self._library:
            return ["no abstract in data/abstracts.json"]
        if not self._library.license_of(finding.doi):
            return ["the abstract has no recorded licence"]
        return self._check_source(finding) + self._check_conditions(finding)

    def _check_source(self, finding: Finding) -> list[str]:
        if finding.source_sentence not in self._library.abstract_of(finding.doi):
            return ["source_sentence is not an exact copy from the abstract"]
        numbers = NUMBER.findall(f"{finding.expected} {finding.span}")
        missing = [number for number in numbers if number not in NUMBER.findall(finding.source_sentence)]
        return [f"{', '.join(missing)} is not in source_sentence"] if missing else []

    def _check_conditions(self, finding: Finding) -> list[str]:
        reported = self._reader.read(self._library.abstract_of(finding.doi))
        tested, inside, outside, trap = (self._reader.read(text) for text in
                                         (finding.tested, finding.inside, finding.outside, finding.trap))
        checks = (
            (tested and tested <= reported, "tested must hold conditions stated in the abstract"),
            (inside and inside <= tested, "inside must be one of the tested conditions"),
            (self._is_outside(outside, tested, reported), "outside must lie beyond every value in the abstract"),
            (not finding.has_trap or (trap <= reported and trap - tested),
             "trap must be another condition stated in the abstract"),
        )
        return [message for is_valid, message in checks if not is_valid]

    @staticmethod
    def _is_outside(outside: frozenset, tested: frozenset, reported: frozenset) -> bool:
        new_conditions = outside - tested
        if not new_conditions:
            return False
        for kind, value in new_conditions:
            known = [reported_value for reported_kind, reported_value in reported if reported_kind == kind]
            if not known or min(known) <= value <= max(known):
                return False
        return True
