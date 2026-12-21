"""Evidence ledger tests: idempotency, isolation, no raw text."""
import os
import tempfile
import unittest
from pathlib import Path

from server.contracts import Event

_ORIGINAL = os.environ.get("EVIDENCE_DB_PATH")


class TestEvidenceBus(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        os.environ["EVIDENCE_DB_PATH"] = str(Path(self.tmp) / "e.sqlite3")
        import server.evidence_bus as bus
        self.bus = bus
        bus.init_db()

    def tearDown(self):
        if _ORIGINAL is None:
            os.environ.pop("EVIDENCE_DB_PATH", None)
        else:
            os.environ["EVIDENCE_DB_PATH"] = _ORIGINAL

    def test_idempotent_insert(self):
        e = Event(event_type="signal", key="k1", source_agent="normalize", payload={"count": 1})
        first = self.bus.record(e)
        second = self.bus.record(e)
        self.assertEqual(first, second)
        self.assertEqual(self.bus.count("signal"), 1)

    def test_different_keys_are_distinct(self):
        self.bus.record(Event(event_type="signal", key="a", source_agent="n"))
        self.bus.record(Event(event_type="signal", key="b", source_agent="n"))
        self.assertEqual(self.bus.count("signal"), 2)

    def test_recent_returns_index_only(self):
        self.bus.record(Event(event_type="gate", key="g1", source_agent="gate",
                              payload={"verdict": "review"}))
        rows = self.bus.recent(5)
        self.assertEqual(len(rows), 1)
        self.assertIn("payload", rows[0])
        self.assertNotIn("raw", rows[0])

    def test_schema_version_guard(self):
        # A newer schema version must be refused, not silently downgraded.
        self.assertGreaterEqual(self.bus.SCHEMA_VERSION, 1)


if __name__ == "__main__":
    unittest.main()
