# Evidence standards

This file is the single source of truth for how strong a claim is. It merges the
original document's three conclusion tiers with the evidence-tier practice from
market-validation research. **Evidence tier and conclusion tier are different axes**:
tier measures distance from real payment; conclusion tier is the verdict you are
allowed to state. Never confuse them.

## Evidence tiers (distance from real payment)

| Tier | Evidence | Decision it can support | Cost |
|---|---|---|---|
| A | Real payment, 30-day repurchase, retention/refund rate, repeat procurement | Decide directly: scale, lock supply, commit budget | High, needs real listing + cycle |
| B | Pre-orders, deposits, add-to-cart, small-traffic conversion, inquiry conversion | Small commitment only: pilot, limited run | Medium, 1–3 weeks |
| C | Search index, review sentiment, interviews, expert feedback, competitor data | Generate hypotheses only — never close a decision | Low, days |
| D | Intuition, executive preference, industry-report conclusions, "competitor is hot" | Trigger a hypothesis only — cannot enter the argument chain | Near zero |

Three rules:
1. Higher tier wins. Low-tier evidence cannot overturn a higher-tier finding.
2. Ten C-tier items stacked together are still C-tier. Quantity does not upgrade tier.
3. Cross-validate across tiers and sources; direction must agree. A usable case is
   typically 1× A + 2× B + several C, all pointing the same way.

### The ordering principle: evidence ranks by what the source gave up

This is not an arbitrary scale. It is ordered by **cost paid by the person
producing the signal** — the more they risked, the more predictive the signal:

```
praise / "sounds useful"  <  waitlist / email  <  click / fake door
   <  a real conversation  <  letter of intent  <  deposit / pre-order
      <  second payment / 30-day retention
```

Zero-cost praise has near-zero predictive power. Money and repeated behavior are
the strongest signals available before a product exists.

Supporting evidence (see `scientific-foundations.md` for full citations):
- Schmidt & Bijmolt (2020, JAMS): hypothetical willingness to pay runs 21% above
  real payment on average; specialty goods measured by conjoint ~40% above.
- Miller et al. (2011, JMR): only incentive-compatible mechanisms (BDM, ICBC)
  matched real purchase data.
- Morning Consult (2023): Van Westendorp put a jeans' optimal price at $33 while
  the retailer's real profitable band was $70–130.

**Practical consequence:** a survey WTP figure is an upper bound, not an estimate.
Divide by ~1.21 as a starting anchor (by ~1.40 for specialty goods via conjoint),
then confirm with an experiment that moves money. Do not treat a cost-free
statement as tier B or A.

## Conclusion tiers (what you are allowed to say)

| Tier | Definition | Minimum evidence |
|---|---|---|
| Worth watching | A trend or problem signal exists; no business-case evidence yet | Traceable signal; limitations and uncertainty labeled |
| Worth deeper research | Preliminary evidence of demand, persistence, and insufficient supply | Multiple independent items, not from a single platform or product |
| Opportunity initially validated | Demand plus payment/procurement behavior, and a specific supply gap identified | Behavioral/transaction evidence, user validation, competition analysis, counter-evidence check |

**No tier above "initially validated" exists in this system.** This skill surfaces
where to dig; it does not declare "go build a business". If evidence is insufficient,
output the lower tier and list what to verify next.

## Mapping: evidence tier -> allowed conclusion tier

- Only D/C evidence -> at most "Worth watching".
- C evidence across multiple independent sources + persistence signal -> "Worth deeper research".
- At least B evidence, ideally A, plus supply-gap and counter-evidence -> "Opportunity initially validated".

## Confidence label

Attach to every conclusion: `high` / `medium` / `low`, derived from (a) highest
evidence tier present, (b) number of independent sources, (c) consistency across
sources, (d) whether counter-evidence was found and addressed. Always state what
would raise or lower confidence.

## Acceptance thresholds (fill before running a test)

There is no universal industry threshold. Before any test, write down, in the
opportunity card: target user, sample size, channel, price, time window, minimum
successful result, and stop condition. Record alternative explanations for failure
(weak demand / poor pitch / wrong channel / high friction / wrong users). A single
small-sample test supports only a bounded judgment, never a whole market.

## Metric definition discipline

For every metric record: name, definition, unit, period, source, last-updated time,
version. Never compare figures with different periods or definitions. Do not use
discussion volume as a proxy for severity. Do not treat low solution coverage as
automatically meaning large opportunity.
