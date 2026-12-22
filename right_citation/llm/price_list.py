from datetime import date

from right_citation.config import IDR_PER_USD

PRICE_RISE = date(2027, 1, 1)
# USD per million tokens (input, output) for gemini-3.8-flash; output includes thinking tokens.
# Read on 22 Dec 2026 from https://aistudio.google.com/docs/pricing
PRICES_BEFORE_RISE = (0.75, 3.75)
PRICES_AFTER_RISE = (1.50, 7.50)
TOKENS_PER_PRICE = 1_000_000


class PriceList:
    """Converts token counts into rupiah, at the price of the day the call was made."""

    def cost_idr(self, input_tokens: float, output_tokens: float, day: date) -> float:
        input_price, output_price = PRICES_AFTER_RISE if day >= PRICE_RISE else PRICES_BEFORE_RISE
        usd = (input_tokens * input_price + output_tokens * output_price) / TOKENS_PER_PRICE
        return usd * IDR_PER_USD

    def cost_of_response(self, response: dict) -> float:
        return self.cost_idr(response["input_tokens"], response["output_tokens"],
                             date.fromisoformat(response["called_on"]))
