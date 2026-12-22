from enum import Enum


class Decision(Enum):
    """What to do after the development run."""

    USE_V3 = "Continue. V3 stays the main variant."
    USE_V6 = "Continue. V6 becomes the main variant, and the test run needs a control: V1 without its condition."
    ADD_FINDINGS = "Add 8 more development findings, then decide once more."
    STOP = "Stop. The checker catches these too easily to measure; move to the Poisoned Sources paper."
    NOT_WORKING = ("Not decided. The checker gets too many V1 or V2 items wrong, so its V3 and V6 passes mean nothing. "
                   "Read the wrong answers, change the prompt or the templates, and use new findings.")
