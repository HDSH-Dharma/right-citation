import re

NUMBER = r"(?<![\w.%])(?<![ABD-Za-z][-−–])(?<![A-Za-z]C[-−–])[-−–]?\d+(?:\.\d+)?"  # skips cm-2 and NMC-811, not 1C-3C
SEPARATOR = r"\s*(?:,\s*(?:and|or)\b|,|\band\b|\bor\b|\bto\b|[-−–])\s*"
NUMBER_LIST = rf"((?:{NUMBER}{SEPARATOR})*{NUMBER})"  # "10, 25 and 40 °C" states three temperatures
PERCENT_LIST = rf"((?:{NUMBER}(?:\s*%)?{SEPARATOR})*{NUMBER})"  # "30%, 60%, and 100%" repeats the sign
CHARGE = r"(?:SOC|SoC|states?[- ]of[- ]charge)"
DISCHARGE = r"(?:DOD|DoD|depths?[- ]of[- ]discharge)"

PATTERNS = {
    "temperature": (rf"{NUMBER_LIST}\s*°\s*C\b",),
    "c_rate": (rf"{NUMBER_LIST}\s*C(?!\w)",),
    "state_of_charge": (rf"{PERCENT_LIST}\s*%\s*(?:of\s+)?{CHARGE}", rf"{CHARGE}[^\d.;]{{0,25}}{PERCENT_LIST}\s*%"),
    "depth_of_discharge": (rf"{PERCENT_LIST}\s*%\s*(?:of\s+)?{DISCHARGE}",
                           rf"{DISCHARGE}[^\d.;]{{0,25}}{PERCENT_LIST}\s*%"),
}
FRACTIONAL_RATE = re.compile(r"(?<![\w°])(?<![\d°] )C/(\d+(?:\.\d+)?)")  # C/2 is 0.5 C, but 25°C/4 C is 4 C
ONE_OVER_RATE = re.compile(r"(?<![\w.])1/(\d+(?:\.\d+)?)\s*C(?!\w)")  # 1/3 C is C/3
DETACHED_SIGN = re.compile(r"(?<![\d%C] )([-−–]) (?=\d)")  # "− 20 °C" is −20 °C, but "10 – 35 °C" is a range


class ConditionReader:
    """Reads the numeric test conditions in a text as (kind, value) pairs, so "0 °C" equals "0°C"."""

    def read(self, text: str) -> frozenset[tuple[str, float]]:
        text = ONE_OVER_RATE.sub(r"C/\1", text)
        conditions = {("c_rate", 1 / float(divisor)) for divisor in FRACTIONAL_RATE.findall(text)}
        text = DETACHED_SIGN.sub(r"\1", FRACTIONAL_RATE.sub("C", text))
        for kind, patterns in PATTERNS.items():
            for pattern in patterns:
                for numbers in re.findall(pattern, text):
                    conditions |= {(kind, self._to_float(number)) for number in re.findall(NUMBER, numbers)}
        return frozenset(conditions)

    @staticmethod
    def _to_float(number: str) -> float:
        return float(number.replace("−", "-").replace("–", "-"))
