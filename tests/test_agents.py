"""Agent tests: normalize, cluster, grade, skeptic, crowding, decide gate."""
import unittest

from server.agents import (
    DecideGate, NormalizeAgent, ClusterAgent, GradeAgent, SkepticAgent, CrowdingAgent,
)
from server.contracts import EvidenceCard


def row(pid, cluster="pain-a", repo="o/r", title="something broke", comments=10, **kw):
    d = dict(source="github", platform_id=pid, url=f"https://x.test/{pid}",
             published_at="2026-01-01T00:00:00Z", collected_at="2026-01-02T00:00:00Z",
             title=title, repo=repo, pain_cluster=cluster, comments=comments)
    d.update(kw)
    return d


class TestNormalize(unittest.TestCase):
    def test_dedup(self):
        result = NormalizeAgent().run([row("1"), row("1")])
        self.assertEqual(len(result.payload["signals"]), 1)
        self.assertEqual(result.payload["duplicates"], 1)

    def test_infer_tier_a_from_title(self):
        result = NormalizeAgent().run([row("2", title="Account disabled after payment")])
        self.assertEqual(result.payload["signals"][0].tier, "A")

    def test_infer_tier_c_default(self):
        result = NormalizeAgent().run([row("3", title="App crashes often")])
        self.assertEqual(result.payload["signals"][0].tier, "C")


class TestCluster(unittest.TestCase):
    def test_grouping_and_span(self):
        rows = [
            row("1", cluster="a", published_at="2026-01-05T00:00:00Z"),
            row("2", cluster="a", published_at="2026-03-05T00:00:00Z"),
            row("3", cluster="b"),
        ]
        sigs = NormalizeAgent().run(rows).payload["signals"]
        clusters = ClusterAgent().run(sigs).payload["clusters"]
        self.assertEqual(len(clusters), 2)
        a = next(c for c in clusters if c["label"] == "a")
        self.assertEqual(a["count"], 2)
        self.assertEqual(a["span_months"], 2)


class TestGrade(unittest.TestCase):
    def test_low_tier_stack_stays_c(self):
        rows = [row(str(i), cluster="a") for i in range(12)]
        sigs = NormalizeAgent().run(rows).payload["signals"]
        cl = ClusterAgent().run(sigs).payload["clusters"][0]
        graded = GradeAgent().run(cl)
        self.assertEqual(graded.payload["tier"], "C")
        self.assertIn("no payment", graded.payload["card"].limitation)

    def test_behavioral_signal_promotes(self):
        rows = [row("1", cluster="a", title="Refund after payment failed")]
        sigs = NormalizeAgent().run(rows).payload["signals"]
        cl = ClusterAgent().run(sigs).payload["clusters"][0]
        self.assertEqual(GradeAgent().run(cl).payload["tier"], "A")


class TestSkeptic(unittest.TestCase):
    def test_negative_label_adds_counter(self):
        card = EvidenceCard(claim="x", tier="C", signal_keys=("github:1",),
                            independent_sources=1, supports="hypothesis", limitation="lim")
        sigs = NormalizeAgent().run([row("1", labels=["duplicate"])]).payload["signals"]
        out = SkepticAgent().run(card, sigs)
        self.assertTrue(any("duplicate" in c for c in out.payload["counters"]))

    def test_no_counter_still_records_absence(self):
        card = EvidenceCard(claim="x", tier="C", signal_keys=("github:1",),
                            independent_sources=1, supports="hypothesis", limitation="lim")
        sigs = NormalizeAgent().run([row("1")]).payload["signals"]
        out = SkepticAgent().run(card, sigs)
        self.assertTrue(out.payload["counters"])


class TestCrowding(unittest.TestCase):
    def test_hhi_when_concentrated(self):
        sigs = NormalizeAgent().run([row("1"), row("2")]).payload["signals"]
        out = CrowdingAgent().run(sigs)
        self.assertEqual(out.payload["metrics"]["hhi"], 1.0)
        self.assertIn("not market share", out.payload["limitation"])

    def test_empty_signals(self):
        out = CrowdingAgent().run([])
        self.assertEqual(out.payload["metrics"]["n_repos"], 0)


class TestDecideGate(unittest.TestCase):
    def test_configuration_guard(self):
        with self.assertRaises(ValueError):
            DecideGate(promote_at=0.5, review_at=0.9)

    def test_low_tier_cannot_pass(self):
        cards = [EvidenceCard(claim="x", tier="C", signal_keys=("a",),
                              independent_sources=6, supports="hypothesis",
                              limitation="no payment evidence",
                              counter_evidence=("found",))]
        d = DecideGate().decide(cards, 6)
        self.assertNotEqual(d.verdict, "pass")
        self.assertLess(d.confidence, 0.9)

    def test_a_tier_two_sources_can_pass(self):
        cards = [EvidenceCard(claim="x", tier="A", signal_keys=("a",),
                              independent_sources=2, supports="decide",
                              limitation="small sample", counter_evidence=("found",))]
        d = DecideGate().decide(cards, 2)
        self.assertEqual(d.verdict, "pass")
        self.assertGreaterEqual(d.confidence, 0.9)

    def test_a_tier_one_source_goes_review(self):
        cards = [EvidenceCard(claim="x", tier="A", signal_keys=("a",),
                              independent_sources=1, supports="decide",
                              limitation="single source", counter_evidence=("found",))]
        d = DecideGate().decide(cards, 1)
        self.assertEqual(d.verdict, "review")


if __name__ == "__main__":
    unittest.main()
