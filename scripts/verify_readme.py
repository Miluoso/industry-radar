#!/usr/bin/env python3
"""Catch stale numbers before they rot.

Every externally-sourced number in README must (a) exist in FACT_CHECKS with
a source file and an 'as of' date, and (b) still appear in the source file.
If a number is older than MAX_AGE_DAYS, emit a warning so CI fails on rot.

    python scripts/verify_readme.py
    python scripts/verify_readme.py --json
"""
from __future__ import annotations

import argparse
import json
import re
from datetime import date, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAX_AGE_DAYS = 365  # competitive prices / paper stats are re-checked yearly

# README token -> (source file, as-of ISO date, why it matters, source token)
# The source token may differ from the README rendering (e.g. en-dash vs "至").
FACT_CHECKS = {
    "46,984": ("references/competitive-landscape.md", "2026-12-01", "CB Insights median contract"),
    "1504": ("demo/DEMO-REPORT.md", "2026-12-21", "1504 comments vs one payment"),
    "42%": ("references/scientific-foundations.md", "2026-12-01", "CB Insights no-market-need share"),
    "43%": ("references/scientific-foundations.md", "2026-12-01", "CB Insights poor-PMF share"),
    "385": ("references/scientific-foundations.md", "2026-12-01", "classifiable shutdowns"),
    "101": ("references/scientific-foundations.md", "2026-12-01", "early post-mortems"),
    "21%": ("references/scientific-foundations.md", "2026-12-01", "hypothetical WTP bias"),
    "26%": ("references/scientific-foundations.md", "2026-12-01", "optional stopping false positive"),
    "56%": ("references/scientific-foundations.md", "2026-12-01", "base-rate neglect"),
    "7–30%": ("references/competitive-landscape.md", "2026-12-01",
              "Deep Research citation failure", "7–30%"),
    "+146%": ("references/competitive-landscape.md", "2026-12-01", "Exploding Topics card vs actual", "+146%"),
}
# Normalize legacy 3-tuples to 4-tuples.
FACT_CHECKS = {
    k: (v if len(v) == 4 else (*v, k)) for k, v in FACT_CHECKS.items()
}


def read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--today", help="override today (YYYY-MM-DD) for deterministic tests")
    args = ap.parse_args(argv)

    today = date.fromisoformat(args.today) if args.today else date.today()
    readme = read("README.md")
    problems: list[str] = []
    stale: list[str] = []
    verified = 0

    for token, (source, as_of, label, source_token) in FACT_CHECKS.items():
        if token not in readme:
            problems.append(f"README no longer contains {token} ({label}); update FACT_CHECKS")
            continue
        if source_token not in read(source):
            problems.append(f"{source_token} ({label}) missing from {source}")
            continue
        verified += 1
        age = (today - date.fromisoformat(as_of)).days
        if age > MAX_AGE_DAYS:
            stale.append(f"{token} ({label}) is {age} days old — re-check {source}")

    # Any number-like token in README that is NOT tracked: flag for review.
    tracked = set(FACT_CHECKS)
    untracked = []
    for m in re.finditer(r"(?<![\w.])\d[\d,]*(?:\.\d+)?\s*%|\$\s?\d[\d,]*|(?<![\w.])\d{3,}(?![\w.])", readme):
        tok = m.group(0).strip()
        if not any(tok in t or t in tok for t in tracked):
            untracked.append(tok)
    untracked = sorted(set(untracked))

    result = {
        "verified": verified,
        "stale": stale,
        "problems": problems,
        "untracked_numbers": untracked,
        "ok": not problems and not stale,
    }
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"verified={verified} problems={len(problems)} stale={len(stale)}")
        for p in problems:
            print(f"  [PROBLEM] {p}")
        for s in stale:
            print(f"  [STALE] {s}")
        if untracked:
            print(f"  untracked numbers (informational): {', '.join(untracked[:12])}")
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
