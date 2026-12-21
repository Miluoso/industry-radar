"""SkepticAgent: attach counter-evidence to a claim.

Deterministic counter-signal scan: looks for labels/comments that indicate
the issue is disputed, duplicated, or already resolved. A red-team LLM can
replace this, but the rule baseline always runs first.
"""
from __future__ import annotations

from ..contracts import EvidenceCard, Signal
from .base import Agent, AgentResult

NEGATIVE_LABELS = {"duplicate", "invalid", "wontfix", "works-as-designed", "resolved", "stale"}
DISPUTE_WORDS = ("not a problem", "works for me", "expected behavior", "by design", "user error")


class SkepticAgent(Agent):
    name = "skeptic"

    def run(self, card: EvidenceCard, signals: list[Signal]) -> AgentResult:
        counters: list[str] = []
        for sig in signals:
            lowered = {str(x).lower() for x in sig.labels}
            hit = lowered & NEGATIVE_LABELS
            if hit:
                counters.append(f"{sig.key}: labelled {sorted(hit)[0]}")
            if sig.comments and sig.comments < 5:
                counters.append(f"{sig.key}: low engagement ({sig.comments} comments)")

        if not counters:
            counters.append("no counter-evidence found in observed sources — absence is not proof")

        updated = EvidenceCard(
            claim=card.claim,
            tier=card.tier,
            signal_keys=card.signal_keys,
            independent_sources=card.independent_sources,
            supports=card.supports,
            limitation=card.limitation,
            counter_evidence=tuple(counters),
        )
        return AgentResult(agent=self.name, payload={"card": updated, "counters": counters})
