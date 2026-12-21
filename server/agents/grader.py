"""GradeAgent: turn a cluster into an EvidenceCard with an explicit ceiling.

Reuses the tier logic in scripts/evidence_grade.py by importing its table
directly (no subprocess). Low-tier stacks never upgrade.
"""
from __future__ import annotations

import importlib.util
from pathlib import Path

from ..contracts import EvidenceCard, Signal
from .base import Agent, AgentResult


def _load_grade_module():
    path = Path(__file__).resolve().parents[2] / "scripts" / "evidence_grade.py"
    spec = importlib.util.spec_from_file_location("evidence_grade", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class GradeAgent(Agent):
    name = "grade"

    def __init__(self):
        self.mod = _load_grade_module()

    def run(self, cluster: dict) -> AgentResult:
        signals: list[Signal] = cluster["signals"]
        tiers = [s.tier for s in signals]
        best = min(tiers, key=lambda t: "ABCD".index(t))  # A strongest
        tier_info = self.mod.TIERS[best]
        keys = tuple(s.key for s in signals)
        independent = int(cluster["independent_sources"])

        limitations = {
            "A": "behavioral evidence present; still check sample size and independence",
            "B": "commitment signals, not completed payment; cannot confirm retention",
            "C": "public discussion only — no payment, procurement, or retention evidence",
            "D": "speculative signal; cannot enter the argument chain alone",
        }
        card = EvidenceCard(
            claim=f"Persistent pain cluster: {cluster['label']} ({cluster['count']} signals)",
            tier=best,
            signal_keys=keys,
            independent_sources=independent,
            supports=tier_info["supports"],
            limitation=limitations[best],
            counter_evidence=(),
        )
        return AgentResult(
            agent=self.name,
            payload={"card": card, "tier": best, "promoted": tier_info["supports"]},
        )
