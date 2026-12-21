# Scientific foundations — why this method is defensible

This file explains **why** the rules in this Skill are the way they are. Load it when
you need to justify a decision to a skeptical reader, or when deciding how much
confidence a claim deserves. It is not decoration: every rule here maps to a
documented failure mode of naive market research.

## 1. The core problem: exploration and confirmation are different activities

The single most important idea in this Skill is that **finding a signal and
validating a signal are different jobs with different rules**. Blurring them is the
main source of false "opportunities".

- **Popper, *The Logic of Scientific Discovery* (1959); *Conjectures and Refutations*
  (1963)** — a claim is scientific only if some observable result could refute it.
  A hypothesis that fits every outcome predicts nothing. This is why every
  opportunity card must state a failure condition *before* evidence is gathered.
- **Wagenmakers et al. (2012); Center for Open Science preregistration standards** —
  exploratory research generates hypotheses; confirmatory research tests them.
  Presenting exploratory findings as if preplanned distorts the evidence. This is
  why this Skill labels everything `hypothesis` until a preregistered test passes.
- **Nosek & Errington (2020), "precommitment"** — strong hypotheses make risky
  predictions and state in advance what would count against them. Teams that
  precommit to kill conditions prune bad theories before replication.

**Rule derived:** exploration output stays at `hypothesis` until a preregistered
test is executed outside the agent. The limit is epistemic: public signals
cannot establish payment intent, so a stronger claim would outrun its evidence.

## 2. Why preregistration works — the empirical case

The "gate" in this Skill is not procedural fussiness. It is the cheapest known
defense against a well-measured bias.

- **Simmons, Nelson & Simonsohn (2011), "False-Positive Psychology", *Psychological
  Science* 22(11)** — undisclosed flexibility in analysis (which outliers to drop,
  which measures to report) makes false findings reach statistical significance
  far above the nominal 5% rate. Fixing the rule in advance removes that flexibility.
- **Huntington-Klein et al. (2022), many-analysts exercise** — one question, one
  dataset, many independent teams, no preregistration: point estimates ranged from
  about −0.05 to +0.27 and confidence intervals often did not overlap. Analytic
  choices alone produced the spread.
- **BITSS 2020 audit (Berkeley Initiative for Transparency in the Social Sciences)** —
  preregistered economics studies reported effect sizes 30–40% smaller than matched
  non-registered ones. Registration did not make interventions weaker; it changed
  what was allowed to count as a finding.
- **Registered Reports (Journal of Development Economics and others)** — methodology
  is reviewed and provisionally accepted *before* results are known; the paper is
  published regardless of outcome. This removes publication bias by construction.
- **Evan Miller (2010)** — continuously watching a test and stopping when it looks
  good raises the false-positive rate from 5% to about 26%. Hence: write the
  threshold once, before running, and do not peek.

**Important limits (do not overclaim preregistration):** it does not fix the
file-drawer problem, does not stop p-hacking via many registered outcomes, does not
provide external validity, and does not audit fabricated data. It disciplines the
analysis pipeline, not the data or the design. A preregistered weak study is still
weak.

## 3. Why stated willingness to pay is nearly useless

This is the direct justification for the evidence ladder in
`evidence-standards.md` and for putting real payment at tier A.

- **Schmidt & Bijmolt (2020), *Journal of the Academy of Marketing Science* 48:499–518**
  — meta-analysis of 77 studies, 115 effect sizes, 24,347 hypothetical vs 20,656
  real observations. Hypothetical WTP overstates real WTP by **21% on average**.
  Contrary to conventional wisdom, **indirect methods (conjoint) overstate more
  than direct questions**; specialty goods measured by conjoint overstate by about
  40%, direct questions by about 28%. Correction is a division, not a subtraction:
  a stated $50 implies roughly $41; a specialty good at $50 via conjoint roughly
  $36. These are starting anchors, not per-product coefficients.
- **Miller, Hofstetter, Krohmer & Zhang (2011), *JMR* 48(1):172–184** — compared
  open-ended questions, CBC, BDM and incentive-aligned CBC against **real purchase
  data**. Only BDM and ICBC passed statistical and decision tests. Respondents were
  more price-sensitive when their answers had consequences.
- **Morning Consult (2023), 2,000-person randomized experiment** — Van Westendorp
  put the optimal price of a jeans pair at $33 and acceptable range at $30–42, while
  the retailer's real profitable range was $70–130. Stated preference detached from
  real constraints.
- **Felin et al. (2019), *Long Range Planning*** — systematic critique of treating
  customer feedback as scientific validation. Customers' imagination is bounded by
  the status quo, so feedback is weak evidence for discontinuous innovations.

**Rule derived:** "I would buy this" is tier C at best. A deposit, a pre-order, a
paid pilot, or a second payment is tier A/B. Never let a survey result close a
decision.

## 4. Evidence as a noisy detector — signal detection theory

Borrowed from radar decision theory (1950s), now the basis of ROC/AUC.

| | Truth: demand exists | Truth: no demand |
|---|---|---|
| Say "yes" | Hit | **False alarm** (build something nobody buys) |
| Say "no" | **Miss** (kill a real niche too early) | Correct rejection |

Two independent parameters:
- **d′ (sensitivity)** = Z(hit rate) − Z(false-alarm rate). A questionnaire, a
  click, and a deposit have *different* d′. Raising a threshold trades hits for
  false alarms along the ROC curve; it cannot improve d′. Only a better-quality
  signal (one that costs the respondent something) does that.
- **c / β (criterion)** must be set from base rates and the relative cost of the two
  error types — not from optimism.

**Rule derived:** report false alarms, not just hits. A method has a fixed d′;
switching thresholds cannot "prove" demand. To reduce both error types, make the
evidence cost something.

The standard criterion measures are `β = exp((Z(FAR)² − Z(HR)²)/2) = exp(d′·C)`
and `C = −0.5[Z(HR)+Z(FAR)]`: β > 1 and C > 0 mean conservative, β < 1 and C < 0
mean liberal. The reciprocal form `exp((Z(HR)² − Z(FAR)²)/2)` appears in some
drafts; it is not standard β.

**Status in this repository:** d′ is a design principle, not a measured
capability. No card carries a retrospective outcome label, so no d′ has been
computed. The guarded measurement procedure and its refusal conditions are in
`references/sdt-validation.md`.

## 5. Base rates and the outside view

- **Tversky & Kahneman (1973/1974); Kahneman & Tversky (1979)** — the inside view
  substitutes case specifics for distributional information, systematically
  underestimating cost, delay and risk.
- **Casscells, Schoenberger & Grayboys (1978), *NEJM*** — 60 Harvard Medical School
  staff: disease prevalence 1/1000, false-positive rate 5%, correct answer ≈2%;
  the average answer was 56%, nearly half said 95%. Domain training did not cure
  base-rate neglect.
- **Gigerenzer & Hoffrage (1995)** — presenting the same problem in natural
  frequencies (instead of percentages) substantially improves Bayesian reasoning
  without training. Prefer counts over percentages in reports.
- **Lovallo & Kahneman (2003), "Delusions of Success", *HBR*; Flyvbjerg (2006+)** —
  reference class forecasting: find 20–30 comparable past projects, build the
  outcome distribution, then place the current case inside it. Simple RCF beat
  more elaborate internal methods in a 71-study North Sea oil forecast comparison.
  Main failure mode: choosing the wrong reference class or believing "this one is
  different".

**Rule derived:** every opportunity card must name its reference class and state
the base rate in natural frequencies before claiming an edge.

## 6. How often the core failure actually happens

- **CB Insights, "Top 20 Reasons Startups Fail"** — 101 post-mortems: **no market
  need 42%**, the single largest cause.
- **CB Insights, 2023–2026 update** — 431 VC-backed shutdowns since 2023, 385
  classifiable: **poor product-market fit 43%**; "ran out of cash" 70% is explicitly
  the final symptom, not the root cause. Median time from last raise to death: 22
  months. Caveat: these are retrospective post-mortems, self-attributed, with no
  control group of successes — they describe the composition of recorded failures,
  not the probability of failure.

**Rule derived:** the thing this system is built to catch (no real need) is the
most common recorded cause of failure. That is why the gate exists.

## 7. Long-tail claims — evidence and counter-evidence

The product promises to find small, unglamorous niches. That promise needs honesty
about what long-tail evidence actually shows.

- **Anderson (2004, *Wired*; 2006 book)** — digital distribution removes shelf
  constraints; aggregate tail demand can rival the head.
- **Brynjolfsson, Hu & Smith (2003, 2010)** — books unavailable offline made up a
  large share of Amazon sales; "niche" books were 36.7% of Amazon sales in 2008.
- **Elberse (2008, *HBR*)** — online video and music data show head concentration
  did not weaken; consumers behave much as in physical channels.
- **Tan & Netessine, Netflix Prize data (100M ratings, 17,770 films, 480k users)** —
  under a dynamic relative measure the long tail disappears; top-20% share rose
  from 86% (2000) to 90% (2005). About 80% of digital songs sold zero copies.
- **Taneja (2019, *JAR*)** — "double jeopardy": small media outlets have fewer users
  *and* less loyal ones; the "small but loyal niche" is a myth in that data.

**Rule derived:** a small niche signal is a candidate, never proof of a viable
market. Aggregation, discovery cost and unit economics must be validated
separately. Report the counter-evidence alongside the tail signal.

## 8. Citation map — which rule comes from where

| Skill rule | Foundation |
|---|---|
| Failure condition written before evidence | Popper; Nosek & Errington; Simmons et al. |
| Public signals cannot establish payment intent | Exploration vs confirmation (Wagenmakers; COS); hypothetical bias (Schmidt & Bijmolt) |
| Payment outranks opinion | Schmidt & Bijmolt; Miller et al.; Morning Consult |
| Threshold frozen in advance | Evan Miller; registered reports |
| Report false alarms and misses | Signal detection theory |
| Name the base rate and reference class | Kahneman; Casscells; Flyvbjerg; Gigerenzer |
| Treat small niches as candidates with counter-evidence | Anderson vs Elberse / Tan & Netessine / Taneja |
| Falsification is mandatory, not a disclaimer | Popper; CB Insights failure data |

## Reading list (primary sources)

1. Popper, K. *The Logic of Scientific Discovery* (1959); *Conjectures and Refutations* (1963).
2. Simmons, J., Nelson, L. & Simonsohn, U. (2011). False-Positive Psychology. *Psychological Science*, 22(11).
3. Schmidt, J. & Bijmolt, T. (2020). Accurately measuring WTP: a meta-analysis of the hypothetical bias. *JAMS*, 48, 499–518.
4. Miller, K., Hofstetter, R., Krohmer, H. & Zhang, Z. (2011). How should consumers' WTP be measured? *JMR*, 48(1), 172–184.
5. Wagenmakers, E.-J. et al. (2012). A practical solution to the pervasive problems of p values.
6. Nosek, B. & Errington, T. (2020). The preregistration revolution; precommitment.
7. Lovallo, D. & Kahneman, D. (2003). Delusions of Success. *HBR*.
8. Flyvbjerg, B. (2006–). Reference class forecasting.
9. Anderson, C. (2006). *The Long Tail*; Elberse, A. (2008). Should You Invest in the Long Tail? *HBR*.
10. Heuer, R. (1999). *Psychology of Intelligence Analysis* (Analysis of Competing Hypotheses).
