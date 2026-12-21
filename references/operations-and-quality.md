# Operations, data layers, and quality control

This file carries the dimensions from the original product document that are not
covered elsewhere. Load it when designing a data pipeline, setting an evaluation
target, deciding what to build first, or reviewing risks. The research method itself
lives in `SKILL.md` and `research-methods.md`.

## 1. Eight dimensions of an opportunity judgment

Every opportunity card answers these. A claim about one dimension cannot stand in
for another.

| Dimension | Question | Common misread |
|---|---|---|
| Demand reality | Do users actually hit this? Is there behavior, not just talk? | Treating discussion heat as demand |
| Demand persistence | Does it recur and last? | Treating a one-off event as a chronic pain |
| Impact | How much time, money, risk or experience loss? | Equating emotional intensity with impact |
| Supply coverage | How well do existing solutions solve it? Why are users still unhappy? | Counting competitors instead of checking effectiveness |
| Buying intent | Budget, procurement, payment, switching or substitution behavior? | Treating "I want this" as willingness to pay |
| Competition structure | Is the market crowded? Is there room to differentiate? | Taking low competition as automatically good |
| Feasibility | Technology, data, channel, compliance, delivery cost acceptable? | Only checking whether the tech can be built |
| Counter-evidence | What suggests the opportunity does not hold? | Collecting only supporting evidence |

## 2. Feature priority matrix (what to build first)

| Priority | Capability | Role |
|---|---|---|
| P0 | Industry trend navigation | Discover market change |
| P0 | Cross-platform pain radar | Find real problems |
| P0 | Pain clustering and deduplication | Merge repeated problems |
| P0 | Persistence analysis | Separate chronic from occasional |
| P0 | Demand growth analysis | Find growing needs |
| P0 | Solution coverage analysis | Judge whether supply is adequate |
| P0 | Supply-demand mismatch detection | Locate segments worth testing |
| P1 | User scale and adoption | Size the potential market |
| P1 | Buying intent | Judge real payment demand |
| P1 | Manual substitution cost | Surface hidden cost and inefficient workflows |
| P1 | Competition crowding | Read market structure |
| P1 | Emerging pain alerts | Catch problems before they become mainstream |
| P1 | Cross-industry pain migration | Reuse solutions across industries |
| P2 | Mature product / success-pattern research | Study solutions that already worked |

P0 means "must form a closed loop in the first verifiable version" — not that every
item is a fully automated subsystem. Crowding is deliberately P0: finding pain
without judging supply just builds a more sophisticated complaint collector.

## 3. Four-layer data architecture

Keep these physically and logically separate. When the model changes, you should be
able to re-analyze history without re-collecting it.

| Layer | Content | Retention |
|---|---|---|
| L1 raw | Original responses, short-term cache | Only within license; automatic cleanup policy |
| L2 normalized | Deduplicated problems, products, events with standard fields | Long-term, structured and traceable |
| L3 analysis | Trends, pain clusters, demand metrics, supply and competition | Long-term; keep calculation rules, model version, time snapshot |
| L4 research | Opportunity cards, reports, falsification results, past conclusions | Versioned; keep evidence chain and reasons a verdict changed |

**Compliance rule:** do not commit whole comment-platform corpora to Git. Keep source
URL, platform ID, published time, collected time, a short summary and structured
fields. Full text only when the platform terms allow it.

## 4. Twelve base fields for a pain point

| Field | Purpose |
|---|---|
| Raw text or compliant summary | Keep necessary text; if full text cannot be retained, keep summary + link |
| Source and source ID | Trace evidence, avoid double counting |
| Published / collected time | Separate when it happened from when the system found it |
| Product / project / organization | Identify the supply object involved |
| Industry / segment / scenario | Build the five-level exploration structure |
| Problem type | Unified pain-point taxonomy |
| Severity and frequency | Estimate separately; never merge into one number |
| Duplicate / cluster ID | Deduplication and clustering |
| Resolution state | unresolved / partially resolved / resolved / unknown |
| User intent | complaint / help-seeking / substitution / procurement / payment / churn |
| Evidence confidence | Uncertainty of classification, attribution and judgment |
| Metric definition | Name, unit, period, version of any number attached |

## 5. Five-layer cost ladder (cheap first, expensive last)

This is the main answer to "how do I avoid API costs running away". Never send raw
firehose data to an advanced model.

| Layer | Method | Task |
|---|---|---|
| 1. Rule filter | Keywords, language, length, empty text, source whitelist, spam rules | Drop obviously irrelevant and low-quality data |
| 2. Local analysis | TF-IDF, BM25, rule classification, local embeddings | Similarity search, initial clustering, candidate ranking |
| 3. Small model | Batch classification, structured extraction | Industry, scenario, intent, problem type |
| 4. Advanced model | Only high-value candidates, cross-source reasoning, falsification | Deep research, opportunity analysis, report synthesis |
| 5. Human sampling | Labeling, review, correction, test-set maintenance | Quality evaluation and key verdicts |

Supporting cost measures:
- Incremental collection: only new or changed records since last successful run.
- Caching: same URL, same text, same model input is never processed twice.
- Batch calls: merge similar tasks to reduce request overhead.
- Tiered escalation: only low-confidence or high-value items go to a stronger model.
- Result reuse: do not reclassify unchanged content.
- Cadence by source volatility: high-change daily, low-change weekly or monthly.
- Retention control: keep structured results and evidence locators, not all raw text.
- Budget breaker: pause non-critical tasks when budget, error rate or quota is hit.

**Do not treat free tiers as permanent.** Cloudflare, Supabase and similar services
change pricing. Verify at deployment time; never design a critical dependency on a
current free allowance.

## 6. AI classification and clustering quality evaluation

Overall accuracy is not enough. Sample manually and report per category:

- Precision, recall, false-positive rate, false-negative rate **for each pain type**
- Cross-industry migration performance
- Low-confidence sample behavior
- Taxonomy version, and re-evaluation on a fixed test set after every model upgrade

A single GitHub repository's issues represent that repository's users only. Never
extrapolate them to a whole industry. Cross-check with community discussion, product
reviews, procurement behavior or interviews.

## 7. Collection status fields

For every source track: last collection time, next collection time, last success,
request spend, record count, updated count, error type, consecutive failure count,
data-quality state, whether it entered a pause queue, source version, field changes,
rate-limit state, recovery strategy. A source that fails repeatedly goes to an
exception queue — it does not retry forever.

## 8. Risk register

| Risk | Symptom | Control |
|---|---|---|
| Source bias | Only developers / English communities; conclusions skew technical | Add industry, region, role and source diversity; report sample boundaries |
| Metric mixing | Different periods and definitions compared directly | Store definition, unit, period, update time, version |
| Duplicate counting | Reposts and cross-site copies counted as independent | Source dedupe, event linking, independent-source weighting |
| Model hallucination | Speculation written as fact; invented competitors or data | Per-claim evidence citation; mark unverifiable as unknown |
| Popularity bias | Only high-star projects or hot topics analyzed | Layered sampling and long-tail discovery |
| Over-automation | Low-quality data propagates into reports | Quality gates, human sampling, failure breaker |
| Cost runaway | Full fetch, per-row advanced-model calls | Incremental, cache, batch, tiering, budget cap |
| Compliance | Out-of-scope scraping, long-term comment/PII storage | Official API first, respect terms, data minimization, retention limits |
| Opportunity misjudgment | Heat, complaints or low competition read as opportunity | Cross-check demand, payment, supply and counter-evidence |

## 9. Glossary

| Term | Meaning |
|---|---|
| Industry Radar | Industry trend and market pain point research system |
| Pain Point | A problem users repeatedly hit in a specific scenario, causing cost or loss |
| Pain Point Persistence | Degree to which a pain recurs over time, or stays unresolved |
| Demand Signal | A signal of demand in behavior, search, discussion, usage or procurement |
| Solution Coverage | Degree to which existing products, services or workflows solve a pain |
| Hidden Demand | Demand not stated as a product request but visible in workarounds and workflow cost |
| Market Crowding | Combined state of competitor count, positioning overlap and differentiation room |
| Opportunity Falsification | Actively seeking counter-evidence to test an opportunity hypothesis |
| Historical Backtesting | Testing the system with data available at a past point in time |
| Research Orchestrator | The layer that decomposes tasks, organizes sources, analyzes and verifies evidence |

## 10. Historical backtesting metrics

Use past data only — no future information, or you create look-ahead bias.

| Metric | Definition |
|---|---|
| Lead time | How early the signal appeared before mainstream attention |
| Hit rate | Share of flagged candidates that later showed real demand |
| False-alarm rate | Share of flags that never materialized |
| Hypothesis survival rate | Share of opportunity hypotheses still alive after a fixed window |
| Evidence completeness | Fraction of claims with a traceable source and metric definition |
| Incremental value | Whether it beats a simple trending/news list on the same cases |
