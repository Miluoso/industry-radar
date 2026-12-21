"""Tests for the guard scripts: number freshness and cross-artifact consistency."""
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


class TestScripts(unittest.TestCase):
    def test_verify_readme_current_date_passes(self):
        proc = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "verify_readme.py"),
             "--today", "2026-12-21"],
            capture_output=True, text=True, cwd=ROOT,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertIn("problems=0", proc.stdout)

    def test_verify_readme_detects_stale(self):
        proc = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "verify_readme.py"),
             "--today", "2028-01-01"],
            capture_output=True, text=True, cwd=ROOT,
        )
        self.assertEqual(proc.returncode, 1)
        self.assertIn("STALE", proc.stdout)

    def test_check_consistency_passes(self):
        proc = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "check_consistency.py")],
            capture_output=True, text=True, cwd=ROOT,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)

    def test_banned_phrases_absent(self):
        files = ["README.md", "SKILL.md", "references/scientific-foundations.md",
                 "templates/opportunity-card.md", "docs/INDEX.md", "docs/DECISION-FINAL.md",
                 "docs/FALSIFICATION.md", "docs/DATA-COMPLIANCE.md"]
        banned = ["AI never issues the final verdict", "AI 不出最终裁决", "signed by a human",
                  "最终判断由人签署", "带签字栏", "裁决可签字", "人签字裁决"]
        for rel in files:
            text = (ROOT / rel).read_text(encoding="utf-8")
            for phrase in banned:
                self.assertNotIn(phrase, text, f"{rel} still has {phrase}")

    def test_docs_have_status_lines(self):
        statuses = ("【当前有效】", "【历史快照·结论已撤回】", "【方法记录】")
        for path in (ROOT / "docs").glob("*.md"):
            text = path.read_text(encoding="utf-8")
            self.assertTrue(any(s in text for s in statuses), f"{path.name} missing status line")


if __name__ == "__main__":
    unittest.main()
