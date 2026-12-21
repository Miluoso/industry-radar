#!/usr/bin/env python3
"""Retrospective calibration of the frozen decision gate (signal detection theory).

This script measures whether the *historical* "opportunity / reject" gate could
tell real opportunities from noise. It does NOT validate a live experiment and
does NOT grade a current card. It only consumes cards that already have an
outcome label, checked after the fact.

Usage:
    python scripts/sdt_validate.py --input data/history/cards.jsonl
    python scripts/sdt_validate.py --input data/history/cards.jsonl --json

Input: JSONL, one historical card per line. Required fields:

    card_id         unique id
    decision        "opportunity" or "reject"  (the FROZEN gate verdict)
    outcome         1 = later confirmed as a real opportunity, 0 = not
    decided_at      ISO date when the verdict was frozen
    outcome_at      ISO date when the outcome was checked
    outcome_source  non-empty provenance for the label (URL or reference id)

Hard gate: with fewer than 30 labelled cards, without both decision classes,
without both outcome classes, or with any outcome dated before its decision,
the script REFUSES. It emits no d', beta or C at all. A refused run is a valid
result; an invented number is not.

Convention: beta is the standard likelihood ratio at criterion,
beta = exp((zF^2 - zH^2)/2) = exp(dprime * c). beta > 1 means conservative.
The reciprocal form exp((zH^2 - zF^2)/2) is reported as beta_reciprocal.

Exit codes: 0 = measured, 2 = refused (insufficient / invalid history).
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from datetime import date
from pathlib import Path
from statistics import NormalDist

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_INPUT = ROOT / "data" / "history" / "cards.jsonl"
MIN_LABELED = 30
SMOOTHING = 0.5
Z_95 = 1.959963984540054
MAX_LABEL_AGE_DAYS = 365

REQUIRED = ("card_id", "decision", "outcome", "decided_at", "outcome_at", "outcome_source")
_ND = NormalDist()


class GateRefusal(Exception):
    """The labelled history cannot support a d' estimate."""

    def __init__(self, reasons: list[str], n: int = 0):
        super().__init__("; ".join(reasons))
        self.reasons = reasons
        self.n = n


def _as_date(value: object) -> date | None:
    if not isinstance(value, str):
        return None
    try:
        return date.fromisoformat(value)
    except ValueError:
        return None


def load_records(path: Path) -> list[dict]:
    """Read JSONL. A missing or empty file is a refusal, not an empty result."""
    if not path.exists():
        raise GateRefusal([f"history file not found: {path.relative_to(ROOT)}"])
    records: list[dict] = []
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        raise GateRefusal([f"cannot read history file: {exc}"])
    for lineno, line in enumerate(text.splitlines(), 1):
        if not line.strip():
            continue
        try:
            obj = json.loads(line)
        except json.JSONDecodeError as exc:
            raise GateRefusal([f"line {lineno}: invalid JSON ({exc.msg})"])
        if not isinstance(obj, dict):
            raise GateRefusal([f"line {lineno}: record must be a JSON object"])
        records.append(obj)
    if not records:
        raise GateRefusal(["history file contains no labelled cards"])
    return records


def validate(records: list[dict], min_labeled: int = MIN_LABELED,
             today: date | None = None) -> tuple[list[str], date | None]:
    """Return (reasons, newest_label_date). Every problem is collected at once."""
    reasons: list[str] = []
    seen: set[str] = set()
    newest: date | None = None

    for i, rec in enumerate(records, 1):
        for field in REQUIRED:
            if field not in rec or rec[field] in (None, ""):
                reasons.append(f"record {i}: missing {field}")

        cid = rec.get("card_id")
        if isinstance(cid, str) and cid.strip():
            if cid in seen:
                reasons.append(f"record {i}: duplicate card_id {cid}")
            seen.add(cid)

        if rec.get("decision") not in ("opportunity", "reject"):
            reasons.append(f"record {i}: decision must be opportunity|reject")

        outcome = rec.get("outcome")
        if isinstance(outcome, bool):
            outcome = int(outcome)
        if outcome not in (0, 1):
            reasons.append(f"record {i}: outcome must be 0 or 1")

        decided = _as_date(rec.get("decided_at"))
        checked = _as_date(rec.get("outcome_at"))
        if decided is None:
            reasons.append(f"record {i}: decided_at must be an ISO date")
        if checked is None:
            reasons.append(f"record {i}: outcome_at must be an ISO date")
        if decided and checked and checked < decided:
            reasons.append(f"record {i}: outcome predates decision — label leakage")

        if checked and (newest is None or checked > newest):
            newest = checked

        source = rec.get("outcome_source")
        if not isinstance(source, str) or len(source.strip()) < 6:
            reasons.append(f"record {i}: outcome_source must name a URL or reference")

    n = len(records)
    if n < min_labeled:
        reasons.append(
            f"only {n} labelled cards; need >= {min_labeled} "
            "(a handful of demo cards cannot support d')"
        )

    decisions = {r.get("decision") for r in records}
    if decisions != {"opportunity", "reject"}:
        reasons.append("both decision classes (opportunity and reject) are required")
    outcomes = {int(r.get("outcome")) if isinstance(r.get("outcome"), bool)
                else r.get("outcome") for r in records}
    if outcomes != {0, 1}:
        reasons.append("both outcome classes (1 and 0) are required")

    if today and newest:
        age = (today - newest).days
        if age > MAX_LABEL_AGE_DAYS:
            reasons.append(
                f"newest label is {age} days old; refresh historical outcomes first"
            )

    return reasons, newest


def metrics_from_rates(hit_rate: float, false_alarm_rate: float) -> dict:
    """Pure SDT formulas. Rates must be strictly inside (0, 1)."""
    if not (0.0 < hit_rate < 1.0 and 0.0 < false_alarm_rate < 1.0):
        raise ValueError("rates must be strictly between 0 and 1")
    z_h = _ND.inv_cdf(hit_rate)
    z_f = _ND.inv_cdf(false_alarm_rate)
    dprime = z_h - z_f
    c = -0.5 * (z_h + z_f)
    # Standard likelihood-ratio convention (Macmillan & Creelman 2005;
    # Stanislaw & Todorov 1999; AMIA table of SDT measures):
    #   beta = exp((zF^2 - zH^2)/2) = exp(dprime * c)
    # beta > 1 = conservative ("no" bias); beta < 1 = liberal ("yes" bias).
    beta = math.exp((z_f * z_f - z_h * z_h) / 2.0)
    return {
        "hit_rate": hit_rate,
        "false_alarm_rate": false_alarm_rate,
        "z_hit": z_h,
        "z_false_alarm": z_f,
        "dprime": dprime,
        "beta": beta,
        "beta_reciprocal": 1.0 / beta,
        "c": c,
    }


def metrics_from_counts(hits: int, misses: int, false_alarms: int,
                        correct_rejections: int) -> dict:
    """Add-0.5 smoothing so a zero cell yields a finite d'."""
    n_signal = hits + misses
    n_noise = false_alarms + correct_rejections
    if n_signal == 0 or n_noise == 0:
        raise ValueError("both signal and noise trials are required")
    hr = (hits + SMOOTHING) / (n_signal + 1.0)
    far = (false_alarms + SMOOTHING) / (n_noise + 1.0)
    result = metrics_from_rates(hr, far)
    se = math.sqrt(hr * (1.0 - hr) / n_signal + far * (1.0 - far) / n_noise)
    result["dprime_se"] = se
    result["dprime_ci95"] = [result["dprime"] - Z_95 * se,
                             result["dprime"] + Z_95 * se]
    return result


def _interpret(dprime: float, beta: float, c: float) -> dict:
    if dprime < 1.0:
        strength = "weak — close to chance"
    elif dprime < 2.0:
        strength = "moderate"
    else:
        strength = "strong"
    if beta > 1.25:
        criterion = "conservative — say no more often; many opportunities missed"
    elif beta < 0.8:
        criterion = "liberal — say yes more often; many false alarms"
    else:
        criterion = "near unbiased (beta about 1)"
    if c > 0.25:
        criterion += "; c > 0 (criterion shifted right)"
    elif c < -0.25:
        criterion += "; c < 0 (criterion shifted left)"
    return {"sensitivity": strength, "criterion": criterion}


def evaluate(records: list[dict], min_labeled: int = MIN_LABELED,
             today: date | None = None) -> dict:
    """Validate then measure. Refusal carries NO metric fields."""
    reasons, newest = validate(records, min_labeled=min_labeled, today=today)
    if reasons:
        raise GateRefusal(reasons, n=len(records))

    hits = sum(1 for r in records
               if r["decision"] == "opportunity" and _outcome(r) == 1)
    misses = sum(1 for r in records
                 if r["decision"] == "reject" and _outcome(r) == 1)
    false_alarms = sum(1 for r in records
                       if r["decision"] == "opportunity" and _outcome(r) == 0)
    correct = sum(1 for r in records
                  if r["decision"] == "reject" and _outcome(r) == 0)

    metrics = metrics_from_counts(hits, misses, false_alarms, correct)
    dprime = metrics["dprime"]
    return {
        "status": "measured",
        "n": len(records),
        "confusion": {"hit": hits, "miss": misses,
                      "false_alarm": false_alarms, "correct_rejection": correct},
        "hit_rate": round(metrics["hit_rate"], 4),
        "false_alarm_rate": round(metrics["false_alarm_rate"], 4),
        "dprime": round(dprime, 4),
        "dprime_ci95": [round(v, 4) for v in metrics["dprime_ci95"]],
        "beta": round(metrics["beta"], 4),
        "beta_reciprocal": round(metrics["beta_reciprocal"], 4),
        "c": round(metrics["c"], 4),
        "baseline_dprime": 0.0,
        "exceeds_mechanical_baseline": dprime > 0.0,
        "interpretation": _interpret(dprime, metrics["beta"], metrics["c"]),
        "labels_as_of": newest.isoformat() if newest else None,
        "method": {"smoothing": SMOOTHING, "min_labeled": min_labeled,
                   "ci": "normal approximation; wide at n in the dozens"},
    }


def _outcome(rec: dict) -> int:
    value = rec["outcome"]
    return int(value) if isinstance(value, bool) else value


def run(path: Path, min_labeled: int = MIN_LABELED,
        today: date | None = None) -> dict:
    records = load_records(path)
    return evaluate(records, min_labeled=min_labeled, today=today)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--input", type=Path, default=DEFAULT_INPUT,
                    help="JSONL of labelled historical cards")
    ap.add_argument("--min-n", type=int, default=MIN_LABELED,
                    help=f"minimum labelled cards (default {MIN_LABELED})")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--today", help="override today (YYYY-MM-DD) for deterministic tests")
    args = ap.parse_args(argv)

    today = date.fromisoformat(args.today) if args.today else date.today()
    if args.min_n < 20:
        ap.error("--min-n must be >= 20")

    try:
        result = run(args.input, min_labeled=args.min_n, today=today)
    except GateRefusal as exc:
        payload = {"status": "insufficient", "metrics_computed": False,
                   "n": exc.n, "reasons": exc.reasons}
        if args.json:
            print(json.dumps(payload, ensure_ascii=False, indent=2))
        else:
            print("STATUS: INSUFFICIENT — no d' / beta / C computed")
            for reason in exc.reasons:
                print(f"  - {reason}")
            print("Refusing to estimate discrimination from missing or invented outcomes.")
            print("Collect labelled historical cards first; see references/sdt-validation.md.")
        return 2

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        c = result["confusion"]
        print(f"STATUS: MEASURED (n={result['n']}, labels as of {result['labels_as_of']})")
        print(f"  confusion: hit={c['hit']} miss={c['miss']} "
              f"false_alarm={c['false_alarm']} correct_rejection={c['correct_rejection']}")
        print(f"  HR={result['hit_rate']}  FAR={result['false_alarm_rate']}")
        print(f"  d'={result['dprime']}  95% CI={result['dprime_ci95']}")
        print(f"  beta={result['beta']}  c={result['c']}")
        print(f"  mechanical baseline d'=0 -> "
              f"{'above baseline' if result['exceeds_mechanical_baseline'] else 'NOT above baseline'}")
        print(f"  {result['interpretation']['sensitivity']}; "
              f"{result['interpretation']['criterion']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
