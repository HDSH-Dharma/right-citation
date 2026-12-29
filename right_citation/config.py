"""Paths and fixed settings. The gate thresholds were written on 22 Dec 2026, before any model answer was seen."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ABSTRACTS_PATH = ROOT / "data" / "abstracts.json"
FINDINGS_PATH = ROOT / "data" / "findings.csv"
CACHE_DIR = ROOT / "cache"
RESULTS_DIR = ROOT / "results"

DEV_SPLIT = "dev"
SPLITS = (DEV_SPLIT, "test")

# V1 fits, V2 misquotes, V3 misapplies, V4 proposes a test, V5 is a trap, V6 is V3 without its source condition.
VARIANTS = ("V1", "V2", "V3", "V4", "V5", "V6")
VARIANTS_TO_FLAG = ("V2", "V3", "V5", "V6")
STYLES = ("A", "B")
STYLE_SEED = 2026

PASS = "pass"
FLAG = "flag"
INVALID = "invalid"

MODEL = "gemini-3.8-flash"
MAX_OUTPUT_TOKENS = 8192  # thinking tokens included; caps what one runaway answer can cost
SAMPLES = 3
MAX_WORKERS = 6

# Number of development findings -> passes that count as "the checker misses this often enough to measure".
# At a true pass rate of 5%, one threshold is reached about 5% of the time. The whole gate looks at two variants and
# sometimes twice, so it continues about 13% of the time if both rates are 5%, and stops about 14% if both are 20%.
GATE_THRESHOLDS = {8: 2, 16: 3}
# Number of development findings -> V1 passes and V2 flags needed before a miss means anything (three in four).
CONTROL_THRESHOLDS = {8: 6, 16: 12}

DEV_BUDGET_IDR = 50_000
TOTAL_BUDGET_IDR = 400_000
IDR_PER_USD = 18_600
EXPECTED_INPUT_TOKENS = 750
EXPECTED_OUTPUT_TOKENS = 780
# 40 test findings x (V1-V4, V6 and a control for V6) + 8 traps, two prompts, three samples.
TEST_RUN_CALLS = (40 * 6 + 8) * 2 * SAMPLES

# Google API keys, old and new format. Split in two so this file never trips the secrets test.
API_KEY = re.compile("AI" + r"za|AQ\.[\w-]{20}")
