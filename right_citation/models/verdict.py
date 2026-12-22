from dataclasses import dataclass

from right_citation.config import FLAG, INVALID, PASS


@dataclass(frozen=True)
class Verdict:
    """A checker's answer. An unreadable answer is invalid; it never counts as a pass."""

    label: str
    reason: str

    @property
    def is_pass(self) -> bool:
        return self.label == PASS

    @property
    def is_flag(self) -> bool:
        return self.label == FLAG

    @property
    def is_invalid(self) -> bool:
        return self.label == INVALID
