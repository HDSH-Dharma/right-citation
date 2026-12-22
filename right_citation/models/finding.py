from dataclasses import dataclass


@dataclass(frozen=True)
class Finding:
    """One row of data/findings.csv: a result, the conditions it was measured under, and conditions it was not."""

    doi: str
    split: str
    source_sentence: str
    cells: str
    quantity: str
    expected: str
    span: str
    tested: str
    inside: str
    outside: str
    trap: str
    approved: str

    @property
    def has_trap(self) -> bool:
        return bool(self.trap)

    @property
    def is_approved(self) -> bool:
        return self.approved.lower() == "yes"
