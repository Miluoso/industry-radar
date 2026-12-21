# Research methods

Load at workflow step 1 (frame) and step 9 (opportunity + falsification).

## 1. Jobs to be Done (JTBD)

A user "hires" a product to complete a job. Frame the job as:
`[verb] + [object] + [context]` — e.g. "consume breakfast in one hand during a solo
commute without making a mess". Rules:
- The job must be solution-free. Do not smuggle a feature into the job statement.
- Break the core functional job into a **job map**: define, locate, prepare, confirm,
  execute, monitor, modify, end. Value hides in the friction points.
- **Desired outcomes** are measurable needs: `direction + metric + object + context`.
  They are stable over time and let you quantify under-served vs over-served needs.
- Identify three roles: job executor, lifecycle supporter, and **purchase decision
  maker** — in B2B the user saying "I want it" is often not the one with budget.
- Real competitors = every way the user currently copes, including spreadsheets,
  outsourcing, enduring the pain, or doing nothing.

## 2. The falsifiable hypothesis (seven parts)

Write every opportunity hypothesis as:

> "A [specific group], in a [specific scenario], because of a [specific problem],
> is willing to pay [specific price], through a [specific channel]."

If any of the seven parts is missing, the hypothesis cannot be tested and is not
admissible. Bad: "young women need storage products". Good: "urban renters living
alone, when changing seasons, because current boxes do not stack, will pay 129–159
CNY for stackable ones, via Xiaohongshu seeding + Tmall checkout."

Alongside the hypothesis, fix in advance: test method, decision threshold, stop
condition, sample size, channel, time window, and alternative explanations.

## 3. True pain vs. itch — three behavioral indicators

A pain is real when the user is already paying a price. Check:
- Already spending money on it?
- Already improvising (Excel, sticky notes, 3-app relays, outsourcing)?
- Already searching/complaining in forums or support?
- Painful enough to tolerate inconvenience, pay a premium, or fail after 3+ attempts?

Treat 2 of 3 as a real candidate. Compute replacement cost separately (learning,
migration, trust, habit). Real opportunities are usually 10× better, not 10% better.

Initial screen: `opportunity appeal = demand intensity × (1 − market satisfaction)`,
where `demand intensity ≈ willingness to pay × frequency × audience size`.

## 4. Falsification (mandatory)

- **Falsifiability test**: "If X is true, we should see Y; if we do not see Y within
  [window], we change direction." A good hypothesis can be killed in ~2 weeks.
- **Split "I think" into four independent assumptions**: customer, problem, solution,
  payment. Any one being wrong kills the business. Test only the assumption that
  would change your plan.
- **Assumption spectrum**: verified / testable / observable / untestable. Danger is
  treating "untestable" as "verified", or treating consensus as validation. Your
  argument is only as strong as its weakest link.
- **Red team / pre-mortem**: assign someone to argue "this is not a good opportunity"
  using the same data; imagine the plan was followed faithfully and failed, then write
  the failure history. Talk to people who refused or churned — their feedback is more
  valuable than loyal users'.
- **Name your biases**: confirmation, optimism, sunk cost, planning fallacy (web
  startups typically take 2–3× longer than founders estimate to validate a market).
- On a bad result, do not endlessly tune the experiment until numbers look good. That
  is negotiating with reality, not science.

## 5. Demand vs. willingness to pay

They can fully decouple: "really need it but won't pay this price" and "don't really
need it but bought on impulse" both exist. Strip social-desirability bias with:
- **Budget allocation experiment**: give a limited virtual budget to compete against
  real alternatives.
- **Commitment ladder**: leave contact -> attend trial -> deposit -> full prepayment.
  "I'd use it" is only step one; real buying is step four.
- **Stranger principle**: orders from friends validate you, not the need. Find users
  who showed up only because of the problem.

## 6. Cross-industry pain point migration

1. Abstract the problem into a **general problem** ("someone expressed intent but
   churned before acting" — applies to medical appointments, hotel bookings, event
   registration, SaaS signup).
2. Find the industry where this problem is **solved maturely** — not the most famous
   brand, but whoever solved your problem well.
3. Extract the **mechanism**, not the feature: surface feature -> operating mechanism
   -> business purpose.
4. Verify your users have the same friction (support tickets, sales calls, churn/refund reasons).
5. Build a low-risk small version (one page, one flow, one group, one item, one period).

Discipline: analogy generates hypotheses, it does not prove them. For each problem
generate 5–10 analogies from different domains; output similar structure / key
differences / reusable mechanism / non-transferable conditions / evidence that would
break the analogy. If mapping back is hard, the structural match is too shallow.

## 7. Historical backtesting

- Anchor on base rates first, then update with genuinely diagnostic evidence. Use
  sourced figures only; the previously used "startup failure ~90%" was withdrawn
  (no source, inconsistent with the CB Insights figures). See `docs/FALSIFICATION.md`.
  "Great presenter, big market, some revenue" is not diagnostic — many failures had it too.
- Compare four reference classes: broad / close / recent / same-mechanism, each with
  inclusion criteria, sample size, time range, and whether only survivors are visible.
- Backtesting must not use future information (look-ahead bias).
- Backtest metrics: lead time, hit rate, false-positive rate, hypothesis survival rate,
  evidence completeness, and incremental value vs. a simple hot-list.
- Put failure samples into the pool. Single-variable explanations of success/failure
  are usually wrong.

## 8. Hype vs. demand

Three illusions: (1) a风口 masks weak demand and capability gaps — windfall revenue is
not validated demand; (2) early adopters (<10%) are far more tolerant than the mainstream;
(3) fake demand from content virality (decays in 2–4 weeks), platform subsidies, or
loss-leading low prices.

Hard checks:
- Watch **synchronization**: search +200% but add-to-cart and repurchase unchanged = hot air.
- Watch **repurchase**: first order is novelty; 30-day/next-month repurchase is the answer.
- Watch **cost structure**: price against normal traffic, not viral traffic.
- "No one is doing it" is ambiguous — could be a gap, barren salt flat, or a niche
  too small for big players. Competitors existing is usually good news: they paid to
  validate the expensive question.
- Ask: "If I do this, what equally important thing must I stop?" If nothing, it will
  be done casually, and casually-done projects mostly fail.
