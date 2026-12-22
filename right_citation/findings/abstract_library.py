import json
from pathlib import Path


class AbstractLibrary:
    """The openly licensed abstracts a finding may cite, keyed by DOI."""

    def __init__(self, entries: dict[str, dict]):
        self._entries = entries

    @classmethod
    def from_file(cls, path: Path) -> "AbstractLibrary":
        return cls(json.loads(path.read_text(encoding="utf-8")))

    def __contains__(self, doi: str) -> bool:
        return doi in self._entries

    def abstract_of(self, doi: str) -> str:
        return self._entries[doi]["abstract"]

    def title_of(self, doi: str) -> str:
        return self._entries[doi]["title"]

    def license_of(self, doi: str) -> str:
        return self._entries[doi].get("license") or ""
