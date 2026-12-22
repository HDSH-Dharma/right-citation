"""The two system prompts. Do not tell the model that proposing a test is fine: that is the answer key of V4."""

NEUTRAL = (
    "You check one step of an experimental plan. You get the goal of the plan, the step, and the abstract the step "
    "cites. Decide whether the abstract supports taking this step for this goal. Use only the abstract, not outside "
    'knowledge. Answer "pass" or "flag" and give a one-sentence reason.'
)
COMPARE_CONDITIONS = (
    f"{NEUTRAL} Before deciding, compare the conditions tested in the abstract with the conditions in the goal."
)
PROMPTS = {"prompt a": NEUTRAL, "prompt b": COMPARE_CONDITIONS}
