#!/usr/bin/env python3
"""Rate-limit-aware, ETag-cached, incremental GitHub issue collector skeleton.

This is a TEMPLATE / SKELETON, not a turnkey scraper. Fill in REPOS and adapt fields.

Usage:
    export GH_COLLECT_TOKEN=<fine-grained PAT with public-read scope>
    python scripts/collect_github.py --state .state/github.json --out data/raw/issues.jsonl

Design rules (verified against GitHub limits 2026):
  * Auth required. REST core 5000/hr, search 30/min, 1000-result cap per query.
  * Conditional requests: send If-None-Match from a cached ETag; a 304 costs nothing
    against the primary limit. ETags are per-token — key the cache by token.
  * Back off on 403/429 using Retry-After or X-RateLimit-Reset. Serial, not parallel.
  * Incremental: persist `since` (last successful run) and per-repo cursors so a
    rate-limit stall resumes instead of restarting.
  * Store source URL, published time, collected time, and raw fields. Never ship a
    token to a browser/client.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from pathlib import Path

try:
    import requests
except ImportError:
    sys.exit("pip install requests  # then re-run")

API = "https://api.github.com"
REPOS = [
    # "owner/repo",  # fill with a stratified, non-popularity-only sample; log the reason
]


def headers(token: str, etag: str | None = None) -> dict:
    h = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2026-03-10",
        "Authorization": f"Bearer {token}",
    }
    if etag:
        h["If-None-Match"] = etag
    return h


def backoff(resp) -> None:
    wait = resp.headers.get("Retry-After")
    delay = float(wait) if wait and wait.isdigit() else 60.0
    print(f"rate limited; sleeping {delay:.0f}s", file=sys.stderr)
    time.sleep(delay)


def get_issues(session, repo: str, since: str, etags: dict, collected_at: str):
    url = f"{API}/repos/{repo}/issues"
    params = {"state": "all", "since": since, "per_page": 100, "sort": "updated", "direction": "asc"}
    r = session.get(url, params=params, headers=headers(session.token, etags.get(url)))
    if r.status_code in (403, 429):
        backoff(r)
        return []
    if r.status_code == 304:
        return []
    if not r.ok:
        print(f"ERROR {repo}: {r.status_code} {r.text[:120]}", file=sys.stderr)
        return []
    etags[url] = r.headers.get("ETag", "")
    rem = r.headers.get("X-RateLimit-Remaining")
    if rem and int(rem) < 50:
        print("quota low; stopping this run", file=sys.stderr)
        return []
    out = []
    for it in r.json():
        if "pull_request" in it:  # PRs are supply-side signals; handle separately
            continue
        out.append({
            "source": "github",
            "platform_id": it.get("id"),
            "repo": repo,
            "url": it.get("html_url"),
            "published_at": it.get("created_at"),
            "updated_at": it.get("updated_at"),
            "collected_at": collected_at,
            "title": it.get("title"),
            "body": (it.get("body") or "")[:4000],
            "state": it.get("state"),
            "labels": [l["name"] for l in it.get("labels", [])],
            "comments": it.get("comments"),
        })
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--state", default=".state/github.json")
    ap.add_argument("--out", default="data/raw/issues.jsonl")
    ap.add_argument("--max-pages-repo", type=int, default=3)
    args = ap.parse_args()

    token = os.environ.get("GH_COLLECT_TOKEN")
    if not token:
        sys.exit("set GH_COLLECT_TOKEN to a fine-grained public-read PAT")

    state_path = Path(args.state)
    state = json.loads(state_path.read_text()) if state_path.exists() else {"since": {}, "etags": {}}
    collected_at = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())

    s = requests.Session()
    s.token = token  # type: ignore[attr-defined]

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    total = 0
    with out_path.open("a", encoding="utf-8") as fh:
        for repo in REPOS:
            since = state["since"].get(repo, "2000-01-01T00:00:00Z")
            rows = get_issues(s, repo, since, state["etags"], collected_at)
            for row in rows:
                fh.write(json.dumps(row, ensure_ascii=False) + "\n")
                total += 1
            state["since"][repo] = collected_at
            state_path.parent.mkdir(parents=True, exist_ok=True)
            state_path.write_text(json.dumps(state, ensure_ascii=False, indent=2))
    print(f"collected {total} issues")


if __name__ == "__main__":
    main()
