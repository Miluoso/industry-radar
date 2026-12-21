#!/usr/bin/env python3
"""Grade a piece of evidence into tier A-D and print what decision it can support.

Pure helper — no dependencies. Used by the Research Orchestrator at evidence time.

Usage:
    python scripts/evidence_grade.py --signals "payment,retention" --sources 1 --independent 1
    python scripts/evidence_grade.py --signals "search,interview" --sources 3 --independent 3

The tool proposes a tier from the strongest signal present; a human still confirms.
"""
from __future__ import annotations

import argparse

TIERS = {
    "A": {"signals": {"payment", "repurchase", "retention", "refund", "repeat_procurement"},
          "supports": "Decide directly: scale, commit budget, lock supply"},
    "B": {"signals": {"preorder", "deposit", "add_to_cart", "conversion", "inquiry", "waitlist"},
          "supports": "Small commitment only: pilot, limited run"},
    "C": {"signals": {"search", "review", "sentiment", "interview", "expert", "competitor_data", "forum"},
          "supports": "Generate hypotheses only — never close a decision"},
    "D": {"signals": {"intuition", "executive_opinion", "industry_report", "hype", "competitor_hot"},
          "supports": "Trigger a hypothesis only — cannot enter the argument chain"},
}

CONCLUSION = {
    "A": "Opportunity initially validated (if supply gap + counter-evidence also present)",
    "B": "Worth deeper research -> possibly initially validated",
    "C": "Worth watching (or deeper research if multi-source + persistent)",
    "D": "Worth watching at most",
}


def grade(signals: list[str]) -> str:
    for tier in ("A", "B", "C", "D"):
        if set(signals) & TIERS[tier]["signals"]:
            return tier
    return "D"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--signals", required=True, help="comma-separated signal codes")
    ap.add_argument("--sources", type=int, default=1, help="total evidence items")
    ap.add_argument("--independent", type=int, default=1, help="independent source count")
    args = ap.parse_args()

    signals = [s.strip() for s in args.signals.split(",") if s.strip()]
    tier = grade(signals)
    print(f"evidence tier: {tier}")
    print(f"supports: {TIERS[tier]['supports']}")
    print(f"ceiling conclusion: {CONCLUSION[tier]}")
    print(f"independent sources: {args.independent} (of {args.sources} items)")
    if tier in ("C", "D") and args.sources >= 10:
        print("NOTE: stacking many low-tier items does NOT upgrade the tier.")
    if args.independent < 2 and tier in ("A", "B"):
        print("NOTE: fewer than 2 independent sources -> verify before closing.")


if __name__ == "__main__":
    main()
