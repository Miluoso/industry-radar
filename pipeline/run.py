#!/usr/bin/env python3
"""End-to-end research pipeline: raw signals -> opportunity cards -> report.

    python pipeline/run.py --input data/raw/issues.jsonl --out data/analysis/run.json

Stages (deterministic, standard library only):
    load -> normalize/dedup -> cluster -> grade -> counter-evidence
         -> crowding -> decision gate -> preregistered playbook -> report

The pipeline never issues a verdict. It emits candidates with an explicit
evidence ceiling and a validation playbook whose thresholds are frozen here.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from server.agents.normalize import NormalizeAgent  # noqa: E402
from server.supervisor import Supervisor  # noqa: E402


def render_markdown(result) -> str:
    lines = [
        "# Industry Radar — pipeline output",
        "",
        f"Task: {result.task} | steps: {result.steps} | "
        f"guard: {result.guard or 'none'}",
        "",
        "This report states evidence limits. Public signals cannot establish "
        "willingness to pay; every card below lists what remains unknown.",
        "",
    ]
    for card in result.cards:
        lines += [
            f"## {card.cluster_id}",
            "",
            f"- Conclusion tier: **{card.conclusion_tier}**",
            f"- Demand signal: {card.demand_signal}",
            f"- Pain: {card.pain_statement}",
            f"- Persistence: {card.persistence}",
            f"- Evidence tier: {card.evidence[0].tier} "
            f"({card.evidence[0].independent_sources} independent source(s))",
            f"- Crowding: CR5={card.crowding.get('cr5')} HHI={card.crowding.get('hhi')} "
            f"across {card.crowding.get('n_repos')} repo(s)",
            f"- Evidence ceiling: {card.evidence_ceiling}",
            f"- Unknown: {', '.join(card.unknown)}",
            "",
            "Counter-evidence:",
        ]
        lines += [f"  - {c}" for c in card.counter_evidence] or ["  - none"]
        lines += [
            "",
            "Preregistered playbook (thresholds frozen before the test):",
            f"- Hypothesis: {card.playbook.hypothesis}",
            f"- Method: {card.playbook.method} (n={card.playbook.sample_size})",
            f"- PASS if: {card.playbook.pass_if}",
            f"- FAIL if: {card.playbook.fail_if}",
            f"- INCONCLUSIVE if: {card.playbook.inconclusive_if}",
            f"- Not counted as support: {', '.join(card.playbook.not_counted_as_support)}",
            f"- Evaluator: {card.playbook.evaluator}",
            "",
        ]
    return "\n".join(lines)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Run the Industry Radar research pipeline")
    ap.add_argument("--input", required=True, help="path to raw JSONL signals")
    ap.add_argument("--out", required=True, help="path to write JSON result")
    ap.add_argument("--report", help="optional path to write Markdown report")
    ap.add_argument("--task", default="research", help="task label used in ledger keys")
    ap.add_argument("--no-persist", action="store_true", help="do not write the evidence ledger")
    args = ap.parse_args(argv)

    rows = NormalizeAgent.load_jsonl(args.input)
    if not rows:
        print("no input rows", file=sys.stderr)
        return 2

    # Isolate the ledger during CI demo runs unless persistence is requested.
    tmp_db = None
    if args.no_persist and "EVIDENCE_DB_PATH" not in os.environ:
        fd, tmp_db = tempfile.mkstemp(suffix=".sqlite3")
        os.close(fd)
        os.environ["EVIDENCE_DB_PATH"] = tmp_db

    try:
        result = Supervisor(persist=not args.no_persist).run(rows, task=args.task)
    finally:
        if tmp_db:
            os.environ.pop("EVIDENCE_DB_PATH", None)
            for suffix in ("", "-wal", "-shm"):
                Path(tmp_db + suffix).unlink(missing_ok=True)

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result.to_dict(), ensure_ascii=False, indent=2), encoding="utf-8")

    if args.report:
        report = Path(args.report)
        report.parent.mkdir(parents=True, exist_ok=True)
        report.write_text(render_markdown(result), encoding="utf-8")

    tiers = {}
    for d in result.decisions:
        tiers[d.verdict] = tiers.get(d.verdict, 0) + 1
    print(f"signals={len(rows)} cards={len(result.cards)} decisions={tiers} "
          f"steps={result.steps} guard={result.guard or 'none'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
