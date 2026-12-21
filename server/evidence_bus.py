"""SQLite evidence ledger: atomic, idempotent writes; index entries only.

Mirrors the reference project's privacy rule: the ledger stores keys,
tiers and counts — never raw comments or source text.
"""
from __future__ import annotations

import json
import os
import sqlite3
import threading
from contextlib import contextmanager
from pathlib import Path
from typing import Iterator

from .contracts import Event

SCHEMA_VERSION = 1
_lock = threading.Lock()


def database_path() -> Path:
    configured = os.environ.get("EVIDENCE_DB_PATH", "").strip()
    return Path(configured).expanduser() if configured else Path(__file__).resolve().parent / "evidence.sqlite3"


def _conn() -> sqlite3.Connection:
    path = database_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    c = sqlite3.connect(str(path), timeout=10.0)
    c.row_factory = sqlite3.Row
    c.execute("PRAGMA busy_timeout=10000")
    return c


@contextmanager
def _transaction() -> Iterator[sqlite3.Connection]:
    c = _conn()
    try:
        with c:
            yield c
    finally:
        c.close()


def init_db() -> None:
    with _lock, _transaction() as c:
        version = int(c.execute("PRAGMA user_version").fetchone()[0])
        if version > SCHEMA_VERSION:
            raise RuntimeError(f"schema {version} newer than supported {SCHEMA_VERSION}")
        c.execute("PRAGMA journal_mode=WAL")
        c.execute("""
            CREATE TABLE IF NOT EXISTS events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                event_type TEXT NOT NULL,
                event_key TEXT NOT NULL UNIQUE,
                source_agent TEXT NOT NULL,
                payload TEXT NOT NULL,
                ts INTEGER NOT NULL
            )
        """)
        c.execute("CREATE INDEX IF NOT EXISTS ix_events_type ON events(event_type, ts)")
        c.execute(f"PRAGMA user_version = {SCHEMA_VERSION}")


def record(event: Event) -> int:
    """Idempotent insert. Returns row id; duplicate key returns existing id."""
    init_db()
    with _lock, _transaction() as c:
        cur = c.execute(
            "INSERT OR IGNORE INTO events(event_type,event_key,source_agent,payload,ts) "
            "VALUES(?,?,?,?,?)",
            (event.event_type, event.key, event.source_agent,
             json.dumps(event.payload, ensure_ascii=False, sort_keys=True), event.ts),
        )
        if cur.rowcount == 0:
            row = c.execute("SELECT id FROM events WHERE event_key=?", (event.key,)).fetchone()
            return int(row["id"])
        return int(cur.lastrowid)


def count(event_type: str | None = None) -> int:
    init_db()
    with _transaction() as c:
        if event_type:
            return int(c.execute("SELECT COUNT(*) FROM events WHERE event_type=?", (event_type,)).fetchone()[0])
        return int(c.execute("SELECT COUNT(*) FROM events").fetchone()[0])


def recent(limit: int = 20) -> list[dict]:
    init_db()
    with _transaction() as c:
        rows = c.execute("SELECT * FROM events ORDER BY ts DESC LIMIT ?", (limit,)).fetchall()
    return [dict(r) for r in rows]
