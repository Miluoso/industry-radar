"""Supervisor: orchestrates the agents into one research run.

Design constraints (mirroring the reference supervisor):
  * step budget + repeat guard stop runaway loops;
  * every agent writes an index event to the ledger, never raw text;
  * the decision gate is fixed at construction — thresholds cannot be
    moved after results are seen;
  * output is a candidate + evidence chain + validation playbook, with the
    evidence ceiling stated. No verdict is issued.
"""
from __future__ import annotations

from dataclasses import dataclass, field

from .agents import (
    NormalizeAgent, ClusterAgent, GradeAgent, SkepticAgent, CrowdingAgent, DecideGate,
)
from .contracts import Event, OpportunityCard, Playbook, RunResult, Signal

STRICT = {
    "max_steps": 20,
    "promote_at": 0.9,
    "review_at": 0.6,
    "min_independent_for_promote": 2,
}


@dataclass
class Supervisor:
    gate: DecideGate = field(default_factory=lambda: DecideGate(
        STRICT["promote_at"], STRICT["review_at"]))
    persist: bool = True

    def __post_init__(self) -> None:
        self.normalize = NormalizeAgent()
        self.cluster = ClusterAgent()
        self.grade = GradeAgent()
        self.skeptic = SkepticAgent()
        self.crowding = CrowdingAgent()

    def _emit(self, result: RunResult, event_type, key: str, agent: str, payload: dict) -> None:
        if self.persist:
            from . import evidence_bus
            rid = evidence_bus.record(Event(
                event_type=event_type, key=key, source_agent=agent, payload=payload))
            result.events.append(str(rid))

    def _guard(self, steps: int, seen: list[str]) -> str:
        if steps >= STRICT["max_steps"]:
            return "step-limit"
        if len(seen) >= 3 and len(set(seen[-3:])) == 1:
            return "repeat-strategy-switch"
        return ""

    def run(self, rows: list[dict], task: str = "research") -> RunResult:
        result = RunResult(task=task)
        seen: list[str] = []

        norm = self.normalize.run(rows)
        result.steps += 1
        seen.append("normalize")
        guard = self._guard(result.steps, seen)
        if guard:
            result.guard = guard
            return result

        signals: list[Signal] = norm.payload["signals"]
        self._emit(result, "signal", f"run:{task}:normalize", "normalize",
                   {"count": len(signals), "duplicates": norm.payload["duplicates"]})

        clustered = self.cluster.run(signals)
        result.steps += 1
        seen.append("cluster")
        guard = self._guard(result.steps, seen)
        if guard:
            result.guard = guard
            return result

        for cl in clustered.payload["clusters"]:
            self._emit(result, "cluster", f"run:{task}:cluster:{cl['cluster_id']}",
                       "cluster", {"count": cl["count"], "span_months": cl["span_months"]})

            graded = self.grade.run(cl)
            card = graded.payload["card"]
            skeptical = self.skeptic.run(card, cl["signals"])
            card = skeptical.payload["card"]

            crowd = self.crowding.run(cl["signals"])
            self._emit(result, "crowding", f"run:{task}:crowd:{cl['cluster_id']}",
                       "crowding", crowd.payload["metrics"])

            decision = self.gate.decide([card], cl["independent_sources"])
            result.decisions.append(decision)
            self._emit(result, "gate", f"run:{task}:gate:{cl['cluster_id']}",
                       "gate", {"verdict": decision.verdict, "confidence": decision.confidence})

            tier_label = {
                "pass": "worth deeper research",
                "review": "worth watching",
                "reject": "insufficient evidence",
            }[decision.verdict]

            playbook = Playbook(
                hypothesis=f"Teams in {cl['label']} will pay to remove this pain.",
                method="10 interviews + landing-page smoke test with a real price",
                sample_size=10,
                pass_if=">= 6 of 10 describe a recent concrete workaround AND >= 2 request a trial at the stated price",
                fail_if="< 3 of 10 report the problem in the last 90 days",
                inconclusive_if="3-5 report it, or no price response",
                not_counted_as_support=("polite enthusiasm", "sounds useful", "non-binding waitlist"),
                evaluator="independent researcher, not the analyst who wrote the card",
            )

            evidence_ceiling = (
                "Public discussion establishes that a problem is discussed; it does not "
                "establish willingness to pay, retention, or procurement. "
                f"Best tier observed: {card.tier}. {card.limitation}"
            )
            unknown = ("willingness to pay", "retention", "market size", "true user count")

            opportunity = OpportunityCard(
                cluster_id=cl["cluster_id"],
                demand_signal=f"{cl['count']} signals across {cl['span_months']} month(s)",
                pain_statement=card.claim,
                persistence=f"observed months: {', '.join(cl['months']) or 'unknown'}",
                evidence=(card,),
                counter_evidence=card.counter_evidence,
                crowding=crowd.payload["metrics"],
                playbook=playbook,
                evidence_ceiling=evidence_ceiling,
                conclusion_tier=tier_label,
                unknown=unknown,
            )
            result.cards.append(opportunity)

        result.steps += 1
        return result
