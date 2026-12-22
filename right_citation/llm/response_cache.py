import hashlib
import json
from pathlib import Path
from typing import Any, Optional

from right_citation.config import API_KEY_PREFIX


class ResponseCache:
    """Keeps every model response on disk under a hash of its request, so reruns make no API calls.

    The request holds only what the model sees (model id, prompts, schema, settings), never the
    API key, so the hash and the stored file are safe to commit.
    """

    def __init__(self, directory: Path):
        self._directory = directory

    @staticmethod
    def key_for(request: dict) -> str:
        canonical = json.dumps(request, sort_keys=True, ensure_ascii=False)
        return hashlib.sha256(canonical.encode("utf-8")).hexdigest()

    def get(self, request: dict) -> Optional[Any]:
        path = self._path_for(request)
        if not path.exists():
            return None
        return json.loads(path.read_text(encoding="utf-8"))["response"]

    def put(self, request: dict, response: Any) -> None:
        self._refuse_secrets(request)
        self._directory.mkdir(parents=True, exist_ok=True)
        path = self._path_for(request)
        temporary = path.with_suffix(".tmp")
        entry = {"request": request, "response": response}
        temporary.write_text(json.dumps(entry, indent=2, ensure_ascii=False), encoding="utf-8")
        temporary.replace(path)  # atomic rename: a crash never leaves half a cache file

    def all_responses(self) -> list[Any]:
        return [json.loads(path.read_text(encoding="utf-8"))["response"]
                for path in sorted(self._directory.glob("*.json"))]

    def _path_for(self, request: dict) -> Path:
        return self._directory / f"{self.key_for(request)}.json"

    @staticmethod
    def _refuse_secrets(request: dict) -> None:
        if API_KEY_PREFIX in json.dumps(request):
            raise ValueError("Request contains an API key; refusing to write it to the cache.")
