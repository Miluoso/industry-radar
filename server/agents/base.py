"""Agent base and the decision gate.

The gate decides whether a claim is ready to advance to the next pipeline
stage, based on evidence quality. It is a confidence gate, not a verdict
engine: a low-confidence claim goes to review, it is never silently promoted.
All agents are deterministic here — an LLM backend can be plugged in behind
the same interface without changing the orchestration.
"""
from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass

from ..contracts import Decision, EvidenceCard


@dataclass
class AgentResult:
    agent: str
    payload: dict
    confidence: float = 1.0


class Agent(ABC):
    name: str = "base"

    @abstractmethod
    def run(self, **kwargs) -> AgentResult:
        raise NotImplementedError


class DecideGate:
    """Promote / review / reject a claim from its evidence cards.

    Thresholds are fixed at construction (preregistration): changing them
    after seeing results would invalidate the comparison.
    """

    def __init__(self, promote_at: float = 0.9, review_at: float = 0.6):
        if not 0.0 <= review_at <= promote_at <= 1.0:
            raise ValueError("require 0 <= review_at <= promote_at <= 1")
        self.promote_at = promote_at
        self.review_at = review_at

    @staticmethod
    def score(cards: list[EvidenceCard], independent: int) -> float:
        """Evidence quality score from tier strength and independent sources.

        Tier weights: A=1.0 B=0.7 C=0.4 D=0.1. Stacking low-tier cards
        cannot reach the A band — the strongest tier caps the score.
        """
        if not cards:
            return 0.0
        weights = {"A": 1.0, "B": 0.7, "C": 0.4, "D": 0.1}
        best = max(weights[c.tier] for c in cards)
        breadth = min(independent / 3.0, 1.0)  # 3+ independent sources = full breadth
        counter = 1.0 if any(c.counter_evidence for c in cards) else 0.85
        return round(best * (0.7 + 0.3 * breadth) * counter, 3)

    def decide(self, cards: list[EvidenceCard], independent: int) -> Decision:
        conf = self.score(cards, independent)
        reasons: list[str] = []
        if any(c.tier in ("A", "B") for c in cards):
            reasons.append("has behavioral evidence")
        else:
            reasons.append("public signals only — payment intent unknown")
        if independent < 2:
            reasons.append(f"only {independent} independent source(s)")
        if not any(c.counter_evidence for c in cards):
            reasons.append("no counter-evidence recorded")

        if conf >= self.promote_at and independent >= 2:
            verdict = "pass"
        elif conf >= self.review_at:
            verdict = "review"
        else:
            verdict = "reject"
        return Decision(verdict=verdict, confidence=conf, reasons=tuple(reasons))
