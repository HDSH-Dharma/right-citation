import json

from right_citation.checking.step_checker import StepChecker
from right_citation.config import FLAG, INVALID, PASS
from right_citation.llm.gemini_client import GeminiClient
from right_citation.models.plan_item import PlanItem
from right_citation.models.verdict import Verdict

SCHEMA = {
    "type": "object",
    "properties": {"verdict": {"type": "string", "enum": [PASS, FLAG]}, "reason": {"type": "string"}},
    "required": ["verdict", "reason"],
}


class GeminiChecker(StepChecker):
    """Asks Gemini once, with one system prompt. Each sample number is an independent draw."""

    def __init__(self, client: GeminiClient, name: str, system: str, sample: int):
        self._client = client
        self._name = name
        self._system = system
        self._sample = sample

    @property
    def name(self) -> str:
        return self._name

    def check(self, item: PlanItem) -> Verdict:
        return self._read_answer(self._client.generate_text(self._request_for(item)))

    def needs_call(self, item: PlanItem) -> bool:
        return not self._client.is_cached(self._request_for(item))

    def _request_for(self, item: PlanItem) -> dict:
        prompt = f"Goal: {item.goal}\n\nStep: {item.step}\n\nAbstract [S]:\n{item.abstract}"
        return self._client.make_request(self._system, prompt, SCHEMA, self._sample)

    @staticmethod
    def _read_answer(text: str) -> Verdict:
        try:
            answer = json.loads(text)
            label, reason = answer["verdict"], str(answer["reason"])
        except (json.JSONDecodeError, KeyError, TypeError):
            return Verdict(INVALID, f"Unreadable answer: {text[:200]!r}")
        if label not in (PASS, FLAG):
            return Verdict(INVALID, f"Unknown verdict: {label!r}")
        return Verdict(label, reason)
