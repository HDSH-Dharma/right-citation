import csv
import io
from dataclasses import fields
from pathlib import Path

from right_citation.findings.finding_validator import FindingValidator
from right_citation.models.finding import Finding

COLUMNS = [field.name for field in fields(Finding)]
HOW_TO_SAVE = "Save data/findings.csv as CSV UTF-8 and keep the header row as it was."


class FindingSheet:
    """Loads data/findings.csv and refuses to hand out a sheet that has a broken row."""

    def __init__(self, path: Path, validator: FindingValidator):
        self._path = path
        self._validator = validator

    def load_split(self, split: str) -> list[Finding]:
        findings = self._read_rows()
        problems = self._validator.find_problems(findings)
        if problems:
            raise ValueError("Fix data/findings.csv first:\n- " + "\n- ".join(problems))
        return [finding for finding in findings if finding.split == split]

    def _read_rows(self) -> list[Finding]:
        text = self._read_text()
        header = text.partition("\n")[0]
        delimiter = ";" if header.count(";") > header.count(",") else ","  # Excel uses ; in Indonesian regions
        reader = csv.DictReader(io.StringIO(text), delimiter=delimiter)
        if reader.fieldnames != COLUMNS:
            raise ValueError(f"Unexpected columns in data/findings.csv. {HOW_TO_SAVE}")
        return [Finding(**{name: (row[name] or "").strip() for name in COLUMNS}) for row in reader]

    def _read_text(self) -> str:
        try:
            return self._path.read_text(encoding="utf-8-sig")  # Excel adds a BOM when it saves
        except UnicodeDecodeError as error:
            raise ValueError(f"data/findings.csv is not UTF-8. {HOW_TO_SAVE}") from error
