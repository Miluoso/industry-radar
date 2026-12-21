# Validation playbook — seven experiments, fixed before running

This file turns a candidate opportunity into a **human-executed test with a
pre-registered verdict rule**. The AI's job ends at generating this playbook. It
does not run the test, does not read the result, and does not issue the verdict.

Use it at workflow step 9–10 after an opportunity card has a candidate hypothesis.

## The non-negotiable pre-registration block

Fill this in **before** anyone contacts a user or spends money. Once written, do not
edit it. Timestamp it. If you change it later, mark the original as void and start
a new test — never move the goalposts after seeing data.

```
Pre-registration record
- Hypothesis ID: {{...}}
- Test type: {{one of the seven below}}
- Target user (specific, reachable): {{...}}
- Sample size: {{n}}   Basis: {{why this n}}
- Channel / recruitment: {{...}}
- Price shown (if any): {{...}}
- Window: {{start}} -> {{end}}
- Primary metric and definition: {{...}}
- PASS if: {{exact number}}
- FAIL if: {{exact number}}
- INCONCLUSIVE if: {{...}}
- What will NOT count as support: {{polite enthusiasm, "sounds useful", ...}}
- Reference class base rate: {{n of n comparable cases}}
- Sealed holdout / evaluator: {{who, not the analyst}}
- Decision owner (signature): {{name}}
- Alternative explanations for a fail: {{weak demand / bad pitch / wrong channel / high friction / wrong users}}
```

Three rules:
1. **Write the failure condition first**, with a date. Popper's criterion: a claim
   that cannot be refuted is not a hypothesis.
2. **State what does not count as support.** Warmth, compliments and non-binding
   interest are the classic laundering channel. Name them explicitly.
3. **Name the decision owner**, who is not the person who wrote the hypothesis and
   not the AI.

## The seven experiments (cheapest and weakest → most expensive and strongest)

Order matters. Run the cheapest that can kill the hypothesis. Do not jump to a
pre-sale if a ten-interview test already kills it.

### 1. Problem interviews (tier C → B only if behavior is recalled)
- **Cost:** $0–200; **Cycle:** 3–7 days; **n:** 10–15 consumers, 20–30 B2B.
- **Stop rule:** thematic saturation, not a fixed headcount.
- **Ask about past behavior, never future intent.** "When did you last hit this?"
  "What did you do about it?" "What did it cost you?" Not "would you buy this?"
- **PASS:** ≥{{7/10}} describe the same problem unprompted AND a costly workaround.
- **FAIL:** fewer than {{3/10}} recall a real instance in the last 90 days.
- **Known trap:** friends and family, leading questions, and imagining what a
  discontinuous product would do (Felin et al. 2019).

### 2. Demand / price research (tier C, upper bound only)
- **Cost:** $100–800; **Cycle:** 1–2 weeks.
- **Van Westendorp** gives a price *range*, no competitors, no purchase measure.
  **Gabor-Granger** gives a demand curve. **Conjoint** handles price × feature ×
  competitor tradeoffs but costs more to design.
- **Never treat the output as real WTP.** Schmidt & Bijmolt (2020): hypothetical
  WTP runs 21% above real; specialty goods via conjoint ~40% above. Divide, don't
  subtract. Miller et al. (2011): only BDM and incentive-aligned CBC matched real
  purchases.
- **PASS:** only used to narrow a candidate price band before experiment 3–7.
- **FAIL/CAUTION:** a "great price" with no behavioral follow-up is not evidence.
- **Known trap:** within-subject designs inflate the bias; use between-subject.

### 3. Smoke test / landing page (tier C, sometimes B)
- **Cost:** $50–300; **Cycle:** 1–2 weeks; **traffic:** 300–1,000 targeted.
- **Metric:** email signups ÷ unique visitors. Industry rules of thumb: ≥20% strong,
  10–20% promising, <5% rethink. **These are heuristics, not peer-reviewed.**
- **PASS:** {{≥15%}} with the pre-registered sample and a fixed traffic source.
- **FAIL:** {{<5%}} after the full window.
- **Known trap:** an email address is the lowest-friction signal possible and
  correlates weakly with revenue. Free-signup → paid conversion is commonly 1–10%.

### 4. Fake door (tier C/B — revealed preference, not payment)
- **Cost:** $50–500; **Cycle:** 1–2 weeks.
- **Metric:** CTR = unique users who clicked ÷ unique users who saw the entry.
- **Statistical warning:** at 5% CTR, n=100 gives a 95% Wilson interval of 2.2%–
  11.2% — useless. Need ~n=500 to narrow to 3.4%–7.3%.
- **PASS:** {{CTR ≥ pre-set line}} AND the lower bound of the CI clears it.
- **FAIL:** CI upper bound below the line.
- **Known trap:** clicking is curiosity, not payment. Ambiguous copy ("Subscribe
  and Save" read as a one-time discount) corrupts the signal. Continuous peeking
  raises false positives from 5% to ~26% (Evan Miller 2010).

### 5. Pre-sale / deposit (tier A/B — money moved)
- **Cost:** $100–2,000; **Cycle:** 1–3 weeks.
- **Strongest pre-build signal.** Take real payment with a real refund policy.
- **PASS:** {{≥n payers}} at {{price}} within {{window}}.
- **FAIL:** {{<n}}.
- **Interpretation discipline:** this is a **lower bound**, not a forecast. Buyers
  are the most enthusiastic slice. It says nothing about retention. A 30-day
  repurchase or second payment is needed for tier A.

### 6. Concierge / Wizard-of-Oz (tier B → A with repeat use)
- **Cost:** $200–1,500; **Cycle:** 2–4 weeks.
- **Method:** deliver the outcome manually behind a simple interface. Measure
  whether users come back and whether the manual cost is coverable.
- **PASS:** {{≥X%}} return use in 14 days AND time-per-delivery trending down.
- **FAIL:** users stop after the first free run, or manual cost > price forever.
- **Best for:** testing workflow fit and hidden labor cost, which surveys cannot see.

### 7. Paid pilot / LOI (tier A for B2B)
- **Cost:** $0–1,000 + delivery; **Cycle:** 2–6 weeks.
- **Signal:** a signature from someone with budget authority. Non-binding LOIs are
  tier B; a paid pilot is tier A.
- **PASS:** {{≥n}} signed paid pilots from {{target segment}}.
- **FAIL:** only enthusiasm from people without budget.
- **Known trap:** procurement cycles are slow; a "no" may be timing, not demand.
  Record the alternative explanation before scoring it.

## Cost ladder summary

| Experiment | Typical cost | Typical cycle | Highest tier reachable |
|---|---|---|---|
| Problem interviews | $0–200 | 3–7 days | C (B if costly behavior recalled) |
| Price research | $100–800 | 1–2 weeks | C (upper bound only) |
| Smoke test | $50–300 | 1–2 weeks | C/B |
| Fake door | $50–500 | 1–2 weeks | C/B |
| Pre-sale / deposit | $100–2,000 | 1–3 weeks | A/B |
| Concierge | $200–1,500 | 2–4 weeks | A with repeat use |
| Paid pilot / LOI | $0–1,000 + delivery | 2–6 weeks | A |

Full ladder from "worth watching" to "initially validated" typically runs 2–4 weeks
and $0–1,000. If a candidate needs more than that just to be tested, it belongs in
the watchlist, not in the build plan.

## Self-deception checklist (read before scoring any result)

- Did I change the threshold after seeing the data? → test is void.
- Am I counting politeness, compliments, or "sounds useful" as support? → remove.
- Is the sample mostly people I know? → base rate unknown, downgrade.
- Did I peek daily and stop early? → false-positive risk up to ~26%.
- Am I reporting only hits and no false alarms? → incomplete.
- Did I use an inside view ("this one is different") instead of a reference class?
  → write the base rate in natural frequencies.
- Is a small-niche signal being read as a viable market? → check aggregation cost
  and unit economics; see `scientific-foundations.md` §7.
- Did I find disconfirming evidence, or only search for confirmation? → run a
  red-team pass before recording the result.

## After the test

Record in the opportunity card: the pre-registration block (unchanged), the raw
result, who ran the test, the verdict (`pass` / `fail` / `inconclusive`), and what would
change the verdict. If the result is `pass`, you may raise confidence — never
certainty. If `fail`, kill or revise the hypothesis; do not reinterpret it.
