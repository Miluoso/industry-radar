"""Pipeline tests: end-to-end behavior on real demo data + CLI."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from server.supervisor import Supervisor  # noqa: E402
from server.agents.normalize import NormalizeAgent  # noqa: E402
from pipeline.run import render_markdown  # noqa: E402

_ORIGINAL = os.environ.get("EVIDENCE_DB_PATH")


class TestPipeline(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        os.environ["EVIDENCE_DB_PATH"] = str(Path(self.tmp) / "e.sqlite3")

    def tearDown(self):
        if _ORIGINAL is None:
            os.environ.pop("EVIDENCE_DB_PATH", None)
        else:
            os.environ["EVIDENCE_DB_PATH"] = _ORIGINAL

    def test_end_to_end_on_demo_data(self):
        rows = NormalizeAgent.load_jsonl(ROOT / "data" / "raw" / "issues.jsonl")
        result = Supervisor().run(rows, task="test")
        self.assertEqual(result.guard, "")
        self.assertGreater(len(result.cards), 0)
        self.assertEqual(len(result.cards), len(result.decisions))
        for card in result.cards:
            self.assertTrue(card.evidence_ceiling)
            self.assertTrue(card.unknown)
            self.assertGreaterEqual(card.playbook.sample_size, 1)
            self.assertTrue(card.playbook.pass_if)
            self.assertTrue(card.playbook.fail_if)

    def test_payment_cluster_graded_a(self):
        rows = NormalizeAgent.load_jsonl(ROOT / "data" / "raw" / "issues.jsonl")
        result = Supervisor().run(rows, task="test")
        billing = [c for c in result.cards if c.cluster_id == "billing-account-trust"]
        self.assertTrue(billing)
        self.assertEqual(billing[0].evidence[0].tier, "A")

    def test_render_markdown_contains_ceiling(self):
        rows = NormalizeAgent.load_jsonl(ROOT / "data" / "raw" / "issues.jsonl")
        result = Supervisor().run(rows, task="test")
        md = render_markdown(result)
        self.assertIn("Evidence ceiling", md)
        self.assertIn("Counter-evidence", md)
        self.assertIn("Preregistered playbook", md)

    def test_cli_writes_json_and_report(self):
        out = Path(self.tmp) / "out.json"
        report = Path(self.tmp) / "report.md"
        env = dict(os.environ, PYTHONPATH=str(ROOT))
        proc = subprocess.run(
            [sys.executable, str(ROOT / "pipeline" / "run.py"),
             "--input", str(ROOT / "data" / "raw" / "issues.jsonl"),
             "--out", str(out), "--report", str(report),
             "--task", "cli-test", "--no-persist"],
            capture_output=True, text=True, env=env, cwd=ROOT,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        data = json.loads(out.read_text(encoding="utf-8"))
        self.assertIn("cards", data)
        self.assertGreater(len(data["cards"]), 0)
        self.assertIn("Evidence ceiling", report.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
