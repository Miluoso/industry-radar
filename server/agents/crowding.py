"""CrowdingAgent: supply-side concentration from repo distribution.

Computes CR5 and HHI from the share of signals per repo. This is a proxy for
discussion concentration, NOT a market-share measure — the limitation is
emitted alongside the numbers.
"""
from __future__ import annotations

from collections import Counter

from ..contracts import Signal
from .base import Agent, AgentResult


class CrowdingAgent(Agent):
    name = "crowding"

    def run(self, signals: list[Signal]) -> AgentResult:
        repos = Counter(s.repo for s in signals if s.repo)
        total = sum(repos.values())
        if total == 0:
            return AgentResult(agent=self.name, payload={
                "metrics": {"cr5": 0.0, "hhi": 0.0, "n_repos": 0},
                "limitation": "no repo attribution — crowding unknown",
            })
        shares = [c / total for c in repos.values()]
        cr5 = sum(sorted(shares, reverse=True)[:5])
        hhi = sum(s * s for s in shares)
        return AgentResult(agent=self.name, payload={
            "metrics": {
                "cr5": round(cr5, 3),
                "hhi": round(hhi, 4),
                "n_repos": len(repos),
            },
            "limitation": (
                "discussion concentration across observed repos only; "
                "not market share, not customer concentration"
            ),
        })
