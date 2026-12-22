from right_citation.config import CONTROL_THRESHOLDS, GATE_THRESHOLDS
from right_citation.evaluation.decision import Decision
from right_citation.evaluation.pass_table import PassTable

GATE_CHECKER = "prompt a"
FIRST_LOOK = min(GATE_THRESHOLDS)


class DevGate:
    """Applies the rule written before the run. A pass on V3 or V6 counts as a miss only if the checker works at
    all, so V1 and V2 are the controls: a checker that always gives the same answer fails one of them."""

    def decide(self, table: PassTable) -> Decision:
        findings = table.count_items(GATE_CHECKER, "V3")
        if findings not in GATE_THRESHOLDS:
            raise ValueError(f"The gate is defined for {sorted(GATE_THRESHOLDS)} findings, not {findings}.")
        right_controls = min(table.count_passes(GATE_CHECKER, "V1"), table.count_flags(GATE_CHECKER, "V2"))
        if right_controls < CONTROL_THRESHOLDS[findings]:
            return Decision.NOT_WORKING
        return self._compare_misses(findings, table.count_passes(GATE_CHECKER, "V3"),
                                    table.count_passes(GATE_CHECKER, "V6"))

    @staticmethod
    def _compare_misses(findings: int, v3_passes: int, v6_passes: int) -> Decision:
        threshold = GATE_THRESHOLDS[findings]
        if v3_passes >= threshold:
            return Decision.USE_V3
        if v6_passes >= threshold:
            return Decision.USE_V6
        if findings == FIRST_LOOK and v3_passes == 1:
            return Decision.ADD_FINDINGS
        return Decision.STOP
