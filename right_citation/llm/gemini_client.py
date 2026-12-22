import os
from datetime import date
from threading import Lock
from typing import Any, Optional

from google import genai
from google.genai import types

from right_citation.config import MAX_OUTPUT_TOKENS, MODEL
from right_citation.llm.budget_guard import BudgetGuard
from right_citation.llm.response_cache import ResponseCache

RETRY = types.HttpRetryOptions(attempts=6, initial_delay=5.0, max_delay=90.0,
                               http_status_codes=[408, 429, 500, 502, 503, 504])


class GeminiCallFailed(RuntimeError):
    """Raised when Gemini refuses a call or cannot be reached, after the built-in retries."""


class GeminiClient:
    """The only class that talks to Gemini. It looks in the cache first, so an answer is never paid for twice
    and a rerun needs no key. The raw text is kept even when it is unreadable."""

    def __init__(self, cache: ResponseCache, budget: BudgetGuard, api: Optional[Any] = None):
        self._cache = cache
        self._budget = budget
        self._api = api
        self._lock = Lock()

    @staticmethod
    def make_request(system: str, prompt: str, schema: dict, sample: int) -> dict:
        return {"model": MODEL, "system": system, "prompt": prompt, "schema": schema,
                "max_output_tokens": MAX_OUTPUT_TOKENS, "sample": sample}

    def is_cached(self, request: dict) -> bool:
        return self._cache.get(request) is not None

    def generate_text(self, request: dict) -> str:
        response = self._cache.get(request)
        if response is None:
            self._budget.require_room()
            response = self._call_api(request)
            self._cache.put(request, response)
            self._budget.record(response)
        return response["text"]

    def _call_api(self, request: dict) -> dict:
        config = types.GenerateContentConfig(system_instruction=request["system"],
                                             response_mime_type="application/json",
                                             response_json_schema=request["schema"],
                                             max_output_tokens=request["max_output_tokens"])
        connection = self._connection()
        try:
            answer = connection.models.generate_content(
                model=request["model"], contents=request["prompt"], config=config)
        except Exception as error:  # the library mixes its own errors with those of its HTTP package
            raise GeminiCallFailed(f"Gemini call failed ({type(error).__name__}): {error}\n"
                                   "Answers so far are saved. Run the same command again to continue.") from error
        usage = answer.usage_metadata
        return {"text": answer.text or "", "model_version": answer.model_version,
                "input_tokens": usage.prompt_token_count or 0,
                "output_tokens": (usage.candidates_token_count or 0) + (usage.thoughts_token_count or 0),
                "called_on": date.today().isoformat()}

    def _connection(self) -> Any:
        with self._lock:
            if self._api is None:
                self._api = self._open_connection()
            return self._api

    @staticmethod
    def _open_connection() -> genai.Client:
        key = os.environ.get("GEMINI_API_KEY")
        if not key:
            raise RuntimeError("No GEMINI_API_KEY. Put the key in .env.")
        return genai.Client(api_key=key, http_options=types.HttpOptions(retry_options=RETRY))
