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

    # 1b. description must fit the strictest client (claude.ai = 200 chars).
    # Anthropic's own ceiling is 1024; we target 200 so the Skill uploads everywhere.
    desc_line = next((l for l in skill.splitlines() if l.startswith("description:")), "")
    desc = desc_line.split(":", 1)[1].strip().strip('"').strip("'") if desc_line else ""
    if not desc:
        problems.append("SKILL.md has no description")
    elif len(desc) > 200:
        problems.append(f"SKILL.md description is {len(desc)} chars; claude.ai limit is 200")
    for kw in ("industry research", "痛点发现", "市场机会", "选品调研"):
        if kw not in desc:
            problems.append(f"SKILL.md description missing trigger: {kw}")

    # 2. README points at the docs entry points; every docs file exists with a status line
    readme = read("README.md")
    for rel in ("docs/INDEX.md", "docs/HISTORY.md", "references/sdt-validation.md",
                "scripts/sdt_validate.py"):
        if rel not in readme:
            problems.append(f"README omits required entry point: {rel}")
    statuses = ("【当前有效】", "【历史快照·结论已撤回】", "【方法记录】")
    for path in sorted((ROOT / "docs").glob("*.md")):
        text = path.read_text(encoding="utf-8")
        if not any(s in text for s in statuses):
            problems.append(f"docs file missing status line: {path.name}")

    # 3. No banned verdict slogans remain (HISTORY documents withdrawn phrases on purpose)
    banned = ["AI never issues the final verdict", "AI 不出最终裁决", "AI may not issue the final verdict",
              "AI may not declare a verdict", "signed by a human", "never issued by the agent",
              "最终判断由人签署", "带签字栏", "裁决可签字", "人签字裁决"]
    scanned = ["README.md", "SKILL.md", "templates/opportunity-card.md",
               "references/scientific-foundations.md", "references/validation-playbook.md"]
    scanned += [f"docs/{p.name}" for p in (ROOT / "docs").glob("*.md") if p.name != "HISTORY.md"]
    for rel in scanned:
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
    for token in ("unittest", "pipeline/run.py", "verify_readme.py", "check_consistency.py",
                  "sdt_validate.py"):
        if token not in ci:
            problems.append(f"CI workflow missing step: {token}")

    # 6b. Guard the YAML shape that broke Actions before: a single-line
    # `run: python -c "..."` containing escaped quotes. GitHub reported
    # "Invalid workflow file" and no job ran, while local steps all passed.
    for line in ci.splitlines():
        stripped = line.strip()
        if stripped.startswith("run: python -c ") and '\\"' in stripped:
            problems.append("CI has a single-line run: python -c with escaped quotes; "
                            "use a run: | block instead (invalid YAML on Actions)")

    # 7. Tests must cover each runtime module by name
    tests = "\n".join(read(f"tests/{p.name}") for p in (ROOT / "tests").glob("test_*.py"))
    for mod in ("contracts", "evidence_bus", "supervisor", "normalize", "decide", "pipeline", "sdt"):
        if mod.lower() not in tests.lower():
            problems.append(f"tests do not cover: {mod}")

    # 7b. Inputs referenced by CI and tests must ship in the repository.
    # A published tree without these makes Actions fail while local runs pass.
    inputs = ("data/raw/issues.jsonl",)
    for rel in inputs:
        path = ROOT / rel
        if not path.is_file() or path.stat().st_size == 0:
            problems.append(f"CI/test input missing or empty in repository: {rel}")
        # CI spells the path literally; tests build it from pathlib segments.
        leaf = rel.rsplit("/", 1)[-1]
        if leaf not in ci or leaf not in tests:
            problems.append(f"CI and tests must both reference shipped input: {leaf}")

    # 8. The SDT gate must claim standard beta and never invert the convention
    sdt = read("scripts/sdt_validate.py")
    if "beta_reciprocal" not in sdt:
        problems.append("sdt_validate.py does not expose beta_reciprocal")
    if "math.exp((z_f * z_f - z_h * z_h) / 2.0)" not in sdt:
        problems.append("sdt_validate.py does not use the standard beta convention")

    if problems:
        print(f"consistency FAILED with {len(problems)} problem(s):")
        for p in problems:
            print(f"  - {p}")
        return 1
    print("consistency OK: docs, runtime, pipeline, CI and tests agree")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
