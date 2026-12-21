"""Tests for the guarded signal-detection validator.

Key invariant: no metric may be emitted unless the labelled history passes the
hard gate. These tests are the executable version of that promise.
"""
import json
import math
import subprocess
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from sdt_validate import GateRefusal, evaluate, load_records, metrics_from_counts, metrics_from_rates  # noqa: E402


def card(i, decision, outcome, decided="2026-01-01", checked="2026-06-01",
         source="https://example.com/check"):
    return {"card_id": f"CARD-{i:03d}", "decision": decision, "outcome": outcome,
            "decided_at": decided, "outcome_at": checked, "outcome_source": source}


def balanced_history():
    """30 labelled cards: 12 hits, 3 misses, 3 false alarms, 12 correct rejections."""
    rows = []
    for i in range(12):
        rows.append(card(i, "opportunity", 1))
    for i in range(12, 15):
        rows.append(card(i, "opportunity", 0))
    for i in range(15, 18):
        rows.append(card(i, "reject", 1))
    for i in range(18, 30):
        rows.append(card(i, "reject", 0))
    return rows


class TestSdtFormulas(unittest.TestCase):
    def test_worked_points_match_reference_table(self):
        cases = [(0.90, 0.30, 1.806, 1.981), (0.80, 0.20, 1.683, 1.000),
                 (0.70, 0.50, 0.524, 1.147), (0.95, 0.05, 3.290, 1.000)]
        for hr, far, d_expect, reciprocal_expect in cases:
            m = metrics_from_rates(hr, far)
            self.assertAlmostEqual(m["dprime"], d_expect, places=3)
            self.assertAlmostEqual(m["beta_reciprocal"], reciprocal_expect, places=3)

    def test_beta_identity_and_direction(self):
        m = metrics_from_rates(0.90, 0.30)
        self.assertAlmostEqual(m["beta"], math.exp(m["dprime"] * m["c"]), places=10)
        self.assertLess(m["beta"], 1.0)          # standard: liberal
        self.assertLess(m["c"], 0.0)
        self.assertGreater(m["beta_reciprocal"], 1.0)

    def test_zero_cell_is_smoothed_to_finite_value(self):
        m = metrics_from_counts(0, 10, 0, 10)
        self.assertTrue(math.isfinite(m["dprime"]))
        self.assertTrue(math.isfinite(m["beta"]))
        self.assertAlmostEqual(m["hit_rate"], 0.5 / 11)
        self.assertAlmostEqual(m["false_alarm_rate"], 0.5 / 11)

    def test_mechanical_baseline_is_zero(self):
        self.assertEqual(metrics_from_rates(0.5, 0.5)["dprime"], 0.0)


class TestSdtGate(unittest.TestCase):
    def test_refuses_demo_sized_history(self):
        with self.assertRaises(GateRefusal) as ctx:
            evaluate(balanced_history()[:6], today=date(2026, 12, 21))
        self.assertTrue(any("need >= 30" in r for r in ctx.exception.reasons))

    def test_refuses_missing_outcome_class(self):
        rows = [card(i, "opportunity", 1) for i in range(30)]
        with self.assertRaises(GateRefusal) as ctx:
            evaluate(rows, today=date(2026, 12, 21))
        self.assertTrue(any("both outcome classes" in r for r in ctx.exception.reasons))

    def test_refuses_label_leakage(self):
        rows = balanced_history()
        rows[0]["decided_at"] = "2026-07-01"
        with self.assertRaises(GateRefusal) as ctx:
            evaluate(rows, today=date(2026, 12, 21))
        self.assertTrue(any("label leakage" in r for r in ctx.exception.reasons))

    def test_refuses_duplicate_and_missing_provenance(self):
        rows = balanced_history()
        rows[1]["card_id"] = rows[0]["card_id"]
        rows[2]["outcome_source"] = ""
        with self.assertRaises(GateRefusal) as ctx:
            evaluate(rows, today=date(2026, 12, 21))
        joined = " ".join(ctx.exception.reasons)
        self.assertIn("duplicate card_id", joined)
        self.assertIn("outcome_source", joined)

    def test_refuses_stale_labels(self):
        with self.assertRaises(GateRefusal) as ctx:
            evaluate(balanced_history(), today=date(2028, 1, 1))
        self.assertTrue(any("days old" in r for r in ctx.exception.reasons))

    def test_measures_qualified_history(self):
        result = evaluate(balanced_history(), today=date(2026, 12, 21))
        self.assertEqual(result["status"], "measured")
        self.assertEqual(result["confusion"],
                         {"hit": 12, "miss": 3, "false_alarm": 3, "correct_rejection": 12})
        self.assertGreater(result["dprime"], 0.0)
        self.assertTrue(result["exceeds_mechanical_baseline"])
        self.assertEqual(len(result["dprime_ci95"]), 2)
        self.assertIn("beta_reciprocal", result)


class TestSdtCli(unittest.TestCase):
    def test_cli_refuses_without_file_and_emits_no_metrics(self):
        proc = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "sdt_validate.py"),
             "--input", str(ROOT / "data" / "history" / "__missing__.jsonl"), "--json"],
            capture_output=True, text=True, cwd=ROOT,
        )
        self.assertEqual(proc.returncode, 2, proc.stdout + proc.stderr)
        payload = json.loads(proc.stdout)
        self.assertEqual(payload["status"], "insufficient")
        self.assertFalse(payload["metrics_computed"])
        for forbidden in ("dprime", "beta", "c", "hit_rate"):
            self.assertNotIn(forbidden, payload)

    def test_cli_measures_valid_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "cards.jsonl"
            path.write_text("\n".join(json.dumps(r) for r in balanced_history()),
                            encoding="utf-8")
            proc = subprocess.run(
                [sys.executable, str(ROOT / "scripts" / "sdt_validate.py"),
                 "--input", str(path), "--json", "--today", "2026-12-21"],
                capture_output=True, text=True, cwd=ROOT,
            )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        payload = json.loads(proc.stdout)
        self.assertEqual(payload["status"], "measured")
        self.assertGreater(payload["dprime"], 0.0)

    def test_loader_rejects_malformed_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "bad.jsonl"
            path.write_text("{not json}\n", encoding="utf-8")
            with self.assertRaises(GateRefusal):
                load_records(path)


if __name__ == "__main__":
    unittest.main()
