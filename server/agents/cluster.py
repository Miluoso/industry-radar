"""ClusterAgent: group signals into pain clusters and measure persistence.

Deterministic: groups by the `pain_hint` tag assigned at collection time.
An LLM-based rewriter can replace the hint step without touching this agent.
"""
from __future__ import annotations

from collections import defaultdict

from ..contracts import Signal
from .base import Agent, AgentResult


def _month(stamp: str) -> str:
    return stamp[:7] if len(stamp) >= 7 else "unknown"


class ClusterAgent(Agent):
    name = "cluster"

    def run(self, signals: list[Signal]) -> AgentResult:
        groups: dict[str, list[Signal]] = defaultdict(list)
        for sig in signals:
            key = sig.pain_hint or f"untagged:{sig.key}"
            groups[key].append(sig)

        clusters = []
        for key, items in sorted(groups.items()):
            months = sorted({_month(s.published_at) for s in items if s.published_at})
            repos = sorted({s.repo for s in items if s.repo})
            sources = sorted({s.source for s in items})
            clusters.append({
                "cluster_id": key.replace("/", "-").replace(":", "-")[:64],
                "label": key,
                "signals": items,
                "count": len(items),
                "months": months,
                "span_months": len(months),
                "repos": repos,
                "independent_sources": len(sources),
                "total_comments": sum(s.comments for s in items),
            })
        return AgentResult(agent=self.name, payload={"clusters": clusters})
