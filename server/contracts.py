"""Structured contracts shared by the multi-agent runtime.

Zero third-party dependencies. Dataclasses replace the reference project's
pydantic models so the whole pipeline runs on a stock Python 3.10+ install.
Every model is immutable-ish and validates its own boundaries.
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field, asdict
from datetime import datetime, timezone
from typing import Any, Literal

Tier = Literal["A", "B", "C", "D"]
Verdict = Literal["pass", "review", "reject"]
EventType = Literal["signal", "cluster", "evidence", "crowding", "gate", "cost"]

_ID_RE = re.compile(r"^[A-Za-z0-9_.:-]{1,64}$")


def now_ms() -> int:
    return int(datetime.now(timezone.utc).timestamp() * 1000)


def require_id(value: str, label: str) -> str:
    if not isinstance(value, str) or not _ID_RE.fullmatch(value):
        raise ValueError(f"invalid {label}: expected 1-64 chars of [A-Za-z0-9_.:-]")
    return value


@dataclass(frozen=True)
class Signal:
    """One normalized observation. Raw text stays in the source system, not here."""

    source: str
    platform_id: str
    url: str
    published_at: str
    collected_at: str
    title: str
    repo: str = ""
    comments: int = 0
    labels: tuple[str, ...] = ()
    pain_hint: str = ""
    tier: Tier = "C"

    def __post_init__(self) -> None:
        require_id(self.source, "source")
        require_id(self.platform_id, "platform_id")
        if not self.url.startswith(("http://", "https://")):
            raise ValueError("url must be http(s)")
        if self.comments < 0:
            raise ValueError("comments must be >= 0")
        if self.tier not in ("A", "B", "C", "D"):
            raise ValueError("tier must be A-D")

    @property
    def key(self) -> str:
        return f"{self.source}:{self.platform_id}"


@dataclass(frozen=True)
class EvidenceCard:
    """A graded claim plus what it cannot establish."""

    claim: str
    tier: Tier
    signal_keys: tuple[str, ...]
    independent_sources: int
    supports: str
    limitation: str
    counter_evidence: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if not self.claim.strip():
            raise ValueError("claim must not be empty")
        if self.tier not in ("A", "B", "C", "D"):
            raise ValueError("tier must be A-D")
        if self.independent_sources < 0:
            raise ValueError("independent_sources must be >= 0")
        if not self.limitation.strip():
            raise ValueError("limitation must state what this evidence cannot establish")


@dataclass(frozen=True)
class Playbook:
    """Preregistered validation: thresholds frozen before the test runs."""

    hypothesis: str
    method: str
    sample_size: int
    pass_if: str
    fail_if: str
    inconclusive_if: str
    not_counted_as_support: tuple[str, ...]
    evaluator: str

    def __post_init__(self) -> None:
        if self.sample_size < 1:
            raise ValueError("sample_size must be >= 1")
        for name in ("hypothesis", "method", "pass_if", "fail_if", "inconclusive_if"):
            if not getattr(self, name).strip():
                raise ValueError(f"{name} must not be empty")


@dataclass(frozen=True)
class OpportunityCard:
    """The unit of output. Never a verdict — a claim with a stated ceiling."""

    cluster_id: str
    demand_signal: str
    pain_statement: str
    persistence: str
    evidence: tuple[EvidenceCard, ...]
    counter_evidence: tuple[str, ...]
    crowding: dict[str, float]
    playbook: Playbook
    evidence_ceiling: str
    conclusion_tier: str
    unknown: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        require_id(self.cluster_id, "cluster_id")
        if not self.evidence:
            raise ValueError("an opportunity card needs at least one evidence card")
        if not self.evidence_ceiling.strip():
            raise ValueError("evidence_ceiling must state the limitation")


@dataclass(frozen=True)
class Decision:
    """Decision gate output. Confidence is about evidence quality, not a verdict."""

    verdict: Verdict
    confidence: float
    reasons: tuple[str, ...]

    def __post_init__(self) -> None:
        if not 0.0 <= self.confidence <= 1.0:
            raise ValueError("confidence must be within [0, 1]")
        if self.verdict not in ("pass", "review", "reject"):
            raise ValueError("invalid verdict")


@dataclass
class Event:
    """Ledger row: an index entry, never a transcript."""

    event_type: EventType
    key: str
    source_agent: str
    payload: dict[str, Any] = field(default_factory=dict)
    ts: int = field(default_factory=now_ms)

    def __post_init__(self) -> None:
        require_id(self.key, "event key")
        require_id(self.source_agent, "source_agent")
        encoded = json.dumps(self.payload, ensure_ascii=False, allow_nan=False, sort_keys=True)
        if len(encoded.encode("utf-8")) > 16 * 1024:
            raise ValueError("payload exceeds 16 KiB")
        if any(not isinstance(v, (str, int, float, bool, type(None))) for v in self.payload.values()):
            raise ValueError("payload values must be scalars; no raw text or nested data")


@dataclass
class RunResult:
    task: str
    cards: list[OpportunityCard] = field(default_factory=list)
    decisions: list[Decision] = field(default_factory=list)
    events: list[str] = field(default_factory=list)
    steps: int = 0
    guard: str = ""
    warnings: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
