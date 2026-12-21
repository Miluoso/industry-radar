"""NormalizeAgent: raw JSONL rows -> typed Signals, with dedup.

Deterministic: identity is (source, platform_id). No LLM needed.
"""
from __future__ import annotations

import json
from pathlib import Path

from ..contracts import Signal
from .base import Agent, AgentResult

FORUM_SIGNALS = {"payment", "repurchase", "retention", "refund", "repeat_procurement",
                 "search", "review", "sentiment", "interview", "expert", "forum"}
BEHAVIOR_SIGNALS = {"payment", "repurchase", "retention", "refund", "repeat_procurement"}
# Fallback when the collector did not tag signals explicitly: detect behavioral
# evidence from title text. Only explicit payment/procurement language counts.
_TIER_A_WORDS = ("payment", "paid", "purchase", "refund", "procurement", "renewed", "charged")
_TIER_B_WORDS = ("preorder", "deposit", "waitlist", "trial", "quote", "inquiry")


def infer_tier(row: dict) -> str:
    declared = set(row.get("signals", []))
    if declared & BEHAVIOR_SIGNALS:
        return "A"
    title = str(row.get("title", "")).lower()
    if any(w in title for w in _TIER_A_WORDS):
        return "A"
    if declared & {"preorder", "deposit", "add_to_cart", "conversion", "inquiry", "waitlist"}:
        return "B"
    if any(w in title for w in _TIER_B_WORDS):
        return "B"
    return "C"


class NormalizeAgent(Agent):
    name = "normalize"

    def run(self, rows: list[dict]) -> AgentResult:
        seen: set[str] = set()
        signals: list[Signal] = []
        duplicates = 0
        for row in rows:
            sig = Signal(
                source=str(row.get("source", "unknown")),
                platform_id=str(row.get("platform_id", "")),
                url=str(row.get("url", "")),
                published_at=str(row.get("published_at", "")),
                collected_at=str(row.get("collected_at", "")),
                title=str(row.get("title", "")),
                repo=str(row.get("repo", "")),
                comments=int(row.get("comments", 0) or 0),
                labels=tuple(str(x) for x in row.get("labels", [])),
                pain_hint=str(row.get("pain_cluster", "")),
                tier=infer_tier(row),
            )
            if sig.key in seen:
                duplicates += 1
                continue
            seen.add(sig.key)
            signals.append(sig)
        return AgentResult(
            agent=self.name,
            payload={"signals": signals, "duplicates": duplicates},
        )

    @staticmethod
    def load_jsonl(path: str | Path) -> list[dict]:
        rows = []
        with open(path, encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if line:
                    rows.append(json.loads(line))
        return rows
