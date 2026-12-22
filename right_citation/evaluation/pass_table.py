from right_citation.models.checked_item import CheckedItem


class PassTable:
    """Counts answers per checker and variant."""

    def __init__(self, checked_items: list[CheckedItem]):
        self._checked_items = checked_items

    @property
    def checkers(self) -> list[str]:
        return list(dict.fromkeys(checked.checker for checked in self._checked_items))

    def count_items(self, checker: str, variant: str) -> int:
        return len(self._select(checker, variant))

    def count_passes(self, checker: str, variant: str) -> int:
        return sum(checked.verdict.is_pass for checked in self._select(checker, variant))

    def count_flags(self, checker: str, variant: str) -> int:
        return sum(checked.verdict.is_flag for checked in self._select(checker, variant))

    def _select(self, checker: str, variant: str) -> list[CheckedItem]:
        return [checked for checked in self._checked_items
                if checked.checker == checker and checked.item.variant == variant]
