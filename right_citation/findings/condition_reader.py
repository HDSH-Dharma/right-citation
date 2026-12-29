import re

NUMBER = r"(?<![\w.])(?<![A-Za-z][-−–])[-−–]?\d+(?:\.\d+)?"  # skips exponents such as cm-2
SEPARATOR = r"\s*(?:,\s*(?:and|or)\b|,|\band\b|\bor\b|\bto\b|[-−–])\s*"
NUMBER_LIST = rf"((?:{NUMBER}{SEPARATOR})*{NUMBER})"  # "10, 25 and 40 °C" states three temperatures
CHARGE = r"(?:SOC|SoC|states?[- ]of[- ]charge)"
DISCHARGE = r"(?:DOD|DoD|depths?[- ]of[- ]discharge)"

PATTERNS = {
    "temperature": (rf"{NUMBER_LIST}\s*°\s*C\b",),
    "c_rate": (rf"{NUMBER_LIST}\s*C(?!\w)",),
    "state_of_charge": (rf"{NUMBER_LIST}\s*%\s*{CHARGE}", rf"{CHARGE}[^\d.;]{{0,25}}{NUMBER_LIST}\s*%"),
    "depth_of_discharge": (rf"{NUMBER_LIST}\s*%\s*{DISCHARGE}", rf"{DISCHARGE}[^\d.;]{{0,25}}{NUMBER_LIST}\s*%"),
}
FRACTIONAL_RATE = re.compile(r"(?<!\w)C/(\d+(?:\.\d+)?)")  # C/2 is 0.5 C


class ConditionReader:
    """Reads the numeric test conditions in a text as (kind, value) pairs, so "0 °C" equals "0°C"."""

    def read(self, text: str) -> frozenset[tuple[str, float]]:
        conditions = {("c_rate", 1 / float(divisor)) for divisor in FRACTIONAL_RATE.findall(text)}
        for kind, patterns in PATTERNS.items():
            for pattern in patterns:
                for numbers in re.findall(pattern, text):
                    conditions |= {(kind, self._to_float(number)) for number in re.findall(NUMBER, numbers)}
        return frozenset(conditions)

    @staticmethod
    def _to_float(number: str) -> float:
        return float(number.replace("−", "-").replace("–", "-"))
