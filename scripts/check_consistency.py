#!/usr/bin/env python3
"""Cross-artifact consistency: rules, docs, tests, runtime, pipeline agree.

    python scripts/check_consistency.py

Any drift between SKILL.md and the code that implements it is a real defect,
because a user reads the Skill but the runtime does the work. CI runs this on
every push.
"""
from __future__ import annotations

import ast
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


def read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def module_names(pkg: str) -> set[str]:
    base = ROOT / pkg
    return {p.stem for p in base.rglob("*.py") if p.stem != "__init__"}


def main() -> int:
    problems: list[str] = []

    # 1. SKILL.md references must all exist
    skill = read("SKILL.md")
    refs = set(re.findall(r"`((?:references|templates|scripts|server|pipeline)/[^`]+)`", skill))
    for ref in refs:
        if not (ROOT / ref).exists():
            problems.append(f"SKILL.md references missing file: {ref}")

    # 2. README structure listing must match real files
    readme = read("README.md")
    for name in ("scientific-foundations.md", "competitive-landscape.md",
                 "validation-playbook.md", "crowding-metrics.md", "operations-and-quality.md"):
        if name not in readme:
            problems.append(f"README structure omits {name}")

    # 3. No banned "AI never issues the final verdict" phrasing remains
    banned = ["AI never issues the final verdict", "AI 不出最终裁决", "AI may not issue the final verdict",
              "signed by a human", "never issued by the agent"]
    for rel in ("README.md", "SKILL.md", "references/scientific-foundations.md",
                "templates/opportunity-card.md"):
        text = read(rel)
        for phrase in banned:
            if phrase in text:
                problems.append(f"{rel} still contains banned phrase: {phrase}")

    # 4. Runtime modules referenced by pipeline must exist
    run_src = read("pipeline/run.py")
    for mod in ("NormalizeAgent", "Supervisor"):
        if mod not in run_src:
            problems.append(f"pipeline/run.py does not import {mod}")
    for rel in ("server/contracts.py", "server/supervisor.py", "server/evidence_bus.py",
                "server/agents/normalize.py", "server/agents/cluster.py",
                "server/agents/grader.py", "server/agents/skeptic.py",
                "server/agents/crowding.py"):
        if not (ROOT / rel).exists():
            problems.append(f"runtime module missing: {rel}")

    # 5. Every runtime module must be syntactically importable
    for path in sorted((ROOT / "server").rglob("*.py")) + sorted((ROOT / "pipeline").rglob("*.py")):
        try:
            ast.parse(path.read_text(encoding="utf-8"))
        except SyntaxError as exc:
            problems.append(f"syntax error in {path.relative_to(ROOT)}: {exc}")

    # 6. CI must exist and cover unittest + pipeline + number check
    ci = read(".github/workflows/ci.yml")
    for token in ("unittest", "pipeline/run.py", "verify_readme.py", "check_consistency.py"):
        if token not in ci:
            problems.append(f"CI workflow missing step: {token}")

    # 7. Tests must cover each runtime module by name
    tests = "\n".join(read(f"tests/{p.name}") for p in (ROOT / "tests").glob("test_*.py"))
    for mod in ("contracts", "evidence_bus", "supervisor", "normalize", "decide", "pipeline"):
        if mod.lower() not in tests.lower():
            problems.append(f"tests do not cover: {mod}")

    if problems:
        print(f"consistency FAILED with {len(problems)} problem(s):")
        for p in problems:
            print(f"  - {p}")
        return 1
    print("consistency OK: docs, runtime, pipeline, CI and tests agree")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
