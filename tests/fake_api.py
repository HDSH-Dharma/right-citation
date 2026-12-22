import json
from types import SimpleNamespace


class FakeApi:
    """Stands in for genai.Client: counts calls, and can break down after a number of them."""

    def __init__(self, text=json.dumps({"verdict": "flag", "reason": "x"}), calls_before_failure=None):
        self.models = self
        self.calls = 0
        self._text = text
        self._calls_before_failure = calls_before_failure

    def generate_content(self, model, contents, config):
        if self.calls == self._calls_before_failure:
            raise ConnectionError("connection lost")
        self.calls += 1
        usage = SimpleNamespace(prompt_token_count=750, candidates_token_count=80, thoughts_token_count=700)
        return SimpleNamespace(text=self._text, model_version="fake", usage_metadata=usage)
