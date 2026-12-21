---
name: industry-radar
description: Research an industry's trends, discover genuine customer pain points from public signals, and validate or falsify market opportunities with an evidence-graded method. Given an industry or segment, produce traceable research reports and opportunity cards carrying evidence tiers, counter-evidence, and explicit uncertainty. Use when the user asks for industry research, market pain point discovery, demand validation, solution/competitor coverage mapping, opportunity assessment, cross-industry pain point migration, or historical backtesting; also trigger on 行业研究, 痛点发现, 需求验证, 市场机会, 选品调研, 竞品格局, 行业雷达. Skip when the user wants live real-time alerting — this skill is a slow, evidence-first research system, not a monitoring service.
license: MIT
compatibility: Requires Python 3.10+ and network access for collectors. Core research workflow runs with no API keys; GitHub collection needs a read-only fine-grained PAT.
metadata:
  version: "0.1.0"
  owner: industry-radar
---

# Industry Radar

A research system that turns scattered public signals into defensible judgments about
where an industry is moving, what problems keep recurring, and whether an opportunity
is real. It is deliberately **evidence-first and falsification-oriented**: it produces
traceable, comparable, disprovable findings, and refuses to declare "this is a great
business" on thin evidence.

## When to use / when not to

- **Use** for open-ended research questions: "what are the recurring pain points in X",
  "is demand for Y real and growing", "is this opportunity worth pursuing", "which
  problems in industry A already have mature solutions in industry B".
- **Do not use** for real-time monitoring, price tickers, or "alert me the moment X
  happens". This is a batch, slow, verification-heavy system. Scheduled runs may be
  delayed by minutes; that is acceptable here.

## Core principles (never violate)

1. **Distinguish the concepts.** User scale ≠ demand intensity ≠ pain severity ≠
   willingness to pay. Industry hype ≠ business value. GitHub issues ≠ market pain.
   Search interest ≠ purchase. One loud complaint ≠ a general need.
2. **Every judgment carries an evidence tier** (see `references/evidence-standards.md`).
   Low-tier evidence generates hypotheses; it never closes a decision.
3. **Falsification is mandatory**, not a disclaimer. Every opportunity card must list
   counter-evidence and a "what would disprove this" line.
4. **Traceability over neatness.** Every claim links to a source URL, a timestamp
   (published vs collected), and a definition of the metric used. If it cannot be
   sourced, mark it `unknown` — do not fill the gap with a guess.
5. **Separate the three layers.** This Skill is the research method and orchestration
   layer. A collection engine moves data. A platform visualizes it. Do not pretend the
   Skill itself is a running server or a dashboard.
6. **Know the evidence ceiling.** Public signals (discussions, stars, funding,
   search trends) cannot establish willingness to pay, retention, or procurement.
   That gap can only be closed by payment, purchase, or interview evidence. Output
   therefore stops at candidate + evidence chain + a preregistered validation
   playbook; treating an exploratory result as confirmation distorts the conclusion
   (see `references/scientific-foundations.md`).

## The research chain

```
industry change -> demand change -> user problem -> persistence
-> existing solutions -> unmet need -> opportunity hypothesis -> falsification
```

Follow it in order. Skipping from "change" straight to "opportunity" is the single
most common failure mode.

## Five-level exploration structure

```
industry -> segment -> concrete scenario -> pain point -> solution
```

Support both directions: top-down (macro to specific) and bottom-up (from one raw
complaint back to its scenario, segment, and driving change). Industry, segment,
scenario and pain point are four different objects — never collapse them into one
classification list.

## Four kinds of change (keep them distinct)

| Change | Observe | Question answered |
|---|---|---|
| Industry trend | attention, adoption, new entrants, procurement, investment, substitution pressure, maturity | growing / transforming / mature / declining, and why |
| Pain-point change | frequency, severity, duration, recurrence, workarounds, unresolved status | which problems recur, worsen, or spread |
| Demand change | user scale, growth, frequency, depth, retention, churn, substitution, payment | is demand real, persistent, growing; do users act |
| Opportunity change | supply coverage, solution effectiveness, crowding, buying intent, manual cost | is there a workable supply gap worth testing |

Never use one of these as a proxy for another. Discussion volume is not severity;
star count is not adoption; competitor count is not opportunity.

## Ten research capabilities

1. Industry Discovery — industries and segments worth investigating
2. Trend Analysis — signal detection and time-series change
3. Demand Discovery — explicit and hidden demand
4. Pain Point Mining — extracting problems from text and behavioral traces
5. Pain Point Clustering — merging synonyms into underlying problems
6. Persistence Analysis — recurrence, duration, and spread
7. Solution Mapping — existing products and degree of coverage
8. Competition Analysis — competitors, positioning, price, substitutes
9. Opportunity Discovery — forming investigable opportunity hypotheses
10. Opportunity Validation — testing with users, procurement, payment, and counter-evidence

## Six task modes

| Mode | Trigger example | Primary output |
|---|---|---|
| Industry research | "what changed in X recently" | trend card, drivers, evidence |
| Pain discovery | "unresolved problems in X" | standardized pain clusters with evidence |
| Product research | "how well do products in X solve it" | product list, coverage, gaps |
| Market opportunity | "is X worth pursuing" | opportunity card + validation playbook |
| Cross-industry | "does this problem appear in A, B, C" | pain network, migration candidates |
| Periodic monitoring | scheduled by an external runner | change digest; the Skill itself does not run in the background |

## Workflow (Research Orchestrator)

When given a research request, execute these steps. Ask the user to confirm scope at
step 1–2 before collecting anything.

1. **Frame** — restate the question as a falsifiable hypothesis using the seven-part
   sentence in `references/research-methods.md`. Define target user, scenario, region,
   time window, and the decision this research is meant to inform.
2. **Scope** — name the industry, segment, and time window. For v0.1 keep to the three
   pilot directions (Agent, AI Coding, enterprise knowledge/RAG); everything else is
   watchlist only.
3. **Discover sources** — pick sources by tier from `references/data-sources.md`.
   Prefer official API > RSS/Atom > static public pages > (last resort) browser
   automation. Verify access terms before collection; if uncertain, stop and ask.
4. **Collect** — run the relevant script in `scripts/`, incrementally, with rate limits
   and ETag caching. Store raw evidence with source URL, published time, collected time.
5. **Normalize & dedupe** — unify time/language/source/industry/scenario fields; exact
   dedupe, then near-duplicate, then semantic clustering. Keep representative quotes.
6. **Classify & cluster** — assign taxonomy codes (`references/taxonomy.md`), intent,
   evidence type, severity and frequency **as separate fields**. Map to pain clusters.
7. **Persistence & time** — track whether a problem recurs, persists, and spreads; do
   not treat a one-off spike as a pain point.
8. **Solution mapping** — for each major pain cluster, find existing products, OSS
   tools, or manual workarounds; record coverage using `references/crowding-metrics.md`.
9. **Opportunity + falsification** — form hypotheses, then actively search for
   counter-evidence (see `references/research-methods.md`). Apply the evidence tiers.
10. **Gate + playbook** — generate a preregistered validation playbook from
    `references/validation-playbook.md`: fixed pass/stop thresholds written before
    any test, a named human decision owner, and a sealed holdout where feasible.
11. **Report** — fill the matching template in `templates/`, attach an evidence card,
    state the conclusion tier, confidence, and next verification step.

Stop conditions: evidence insufficient -> report "worth watching" and list what to
verify next. Never manufacture an opportunity conclusion to complete the output.
The preregistered experiment itself is executed outside the agent; the agent may
only re-score *historical* cards that already carry a retrospective outcome
label, through `scripts/sdt_validate.py`, and only when the labelled sample
passes that script's hard gate.

## Output contract

Every report must contain: research question and scope; industry overview and drivers;
demand signals with source/period/definition; pain clusters with representative quotes,
frequency, persistence; user workaround behavior; solution/competitor coverage and gaps;
behavioral evidence (payment, procurement, churn); opportunity hypothesis with target
user; counter-evidence and failure conditions; conclusion tier, confidence, evidence
chain, and **a preregistered validation playbook** with fixed thresholds and a named
decision owner. State explicitly which claims public signals cannot support, so the
remaining evidence gap is visible to the reader.

## Reference index (load on demand)

- `references/evidence-standards.md` — evidence tiers A–D ordered by cost paid, conclusion tiers, confidence, acceptance thresholds. **Load whenever deciding how strong a claim is.**
- `references/research-methods.md` — JTBD, falsifiable hypothesis, falsification, cross-industry migration, backtesting, hype-vs-demand. **Load at steps 1 and 9.**
- `references/data-sources.md` — source tiers, API limits, compliance, collection status fields. **Load at steps 3–4.**
- `references/taxonomy.md` — industry / pain-point / evidence classification and versioning. **Load at step 6.**
- `references/crowding-metrics.md` — CR5, HHI, entrant rate, homogeneity, price band, switching cost, workarounds. **Load at step 8.**
- `references/validation-playbook.md` — seven human-run experiments, costs/cycles/pass lines, preregistration, self-deception checklist. **Load at step 10.**
- `references/scientific-foundations.md` — why the gate, evidence ladder, and falsification rules hold; Popper, preregistration, WTP meta-analysis, signal detection, base rates. **Load when justifying a rule or setting a threshold.**
- `references/sdt-validation.md` — retrospective d′/β/C measurement of the frozen gate, β convention, history schema, refusal conditions, limits. **Load before interpreting any d′ number or collecting outcome labels.**
- `references/competitive-landscape.md` — what similar products do, cost, and the honest differentiation. **Load when writing README or positioning.**
- `references/operations-and-quality.md` — eight opportunity dimensions, feature priority, four data layers, 12 pain fields, five-layer cost ladder, AI quality evaluation, risk register, glossary, backtesting metrics. **Load when designing the pipeline or evaluating quality.**
- `templates/` — report and opportunity-card templates. **Load at step 11.**

## Scripts

- `scripts/collect_github.py` — rate-limit-aware, ETag-cached, incremental GitHub issue collector skeleton.
- `scripts/evidence_grade.py` — helper to grade a piece of evidence into tier A–D and print what decision it can support.
- `scripts/sdt_validate.py` — guarded retrospective d′/β/C calibration; refuses to emit metrics without ≥30 labelled historical cards.

Scripts are executed, never read into context. See each file's docstring for usage.

## Multi-client installation

The single source of truth lives in `.agents/skills/industry-radar/`. Symlink it into
each client's discovery directory as needed. See `README.md` and `install.sh`.
