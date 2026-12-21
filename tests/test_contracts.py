"""Contract validation tests: bad data must be rejected at the boundary."""
import unittest

from server.contracts import EvidenceCard, Event, Playbook, Signal, require_id


def sample_signal(**kw):
    base = dict(source="github", platform_id="1", url="https://x.test/1",
                published_at="2026-01-01T00:00:00Z", collected_at="2026-01-02T00:00:00Z",
                title="something broke", tier="C")
    base.update(kw)
    return Signal(**base)


class TestContracts(unittest.TestCase):
    def test_signal_accepts_valid(self):
        s = sample_signal()
        self.assertEqual(s.key, "github:1")

    def test_signal_rejects_bad_url(self):
        with self.assertRaises(ValueError):
            sample_signal(url="ftp://bad")

    def test_signal_rejects_negative_comments(self):
        with self.assertRaises(ValueError):
            sample_signal(comments=-1)

    def test_signal_rejects_bad_tier(self):
        with self.assertRaises(ValueError):
            sample_signal(tier="Z")

    def test_require_id_pattern(self):
        self.assertEqual(require_id("a.b:c-1", "x"), "a.b:c-1")
        with self.assertRaises(ValueError):
            require_id("bad id!", "x")

    def test_evidence_card_requires_limitation(self):
        with self.assertRaises(ValueError):
            EvidenceCard(claim="x", tier="C", signal_keys=("a",), independent_sources=1,
                         supports="hypothesis", limitation="")

    def test_evidence_card_rejects_bad_tier(self):
        with self.assertRaises(ValueError):
            EvidenceCard(claim="x", tier="X", signal_keys=(), independent_sources=1,
                         supports="x", limitation="y")

    def test_playbook_requires_sample(self):
        kw = dict(hypothesis="h", method="m", sample_size=0, pass_if="p", fail_if="f",
                  inconclusive_if="i", not_counted_as_support=(), evaluator="e")
        with self.assertRaises(ValueError):
            Playbook(**kw)

    def test_event_rejects_nested_payload(self):
        with self.assertRaises(ValueError):
            Event(event_type="signal", key="k", source_agent="a",
                  payload={"nested": {"raw": "comment text"}})

    def test_event_accepts_scalars(self):
        e = Event(event_type="signal", key="k", source_agent="a", payload={"count": 3})
        self.assertEqual(e.payload["count"], 3)


if __name__ == "__main__":
    unittest.main()
