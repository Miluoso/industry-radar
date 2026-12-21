# Retrospective validation of the gate with signal detection theory

Load this when someone asks whether the preregistered gate actually works, or
before interpreting a d′ number. The operational tool is
`scripts/sdt_validate.py`.

## Status of this repository

**Not measured.** The repository contains one demo opportunity card and six
pipeline-generated cards. None carries an outcome label (1/0), a decision
date, or an outcome-check date. `scripts/sdt_validate.py` therefore refuses to
emit d′, β or C here. That refusal is the intended result, not a failure to
finish the task. A number produced from these cards would be fabricated.

Capability is present; evidence is not. Collect labelled historical cards
first, then run the tool.

## 1. What d′, β and C measure

d′ separates discrimination from willingness to say "yes". It is the distance
between the signal and noise distributions in standard deviations:

```
d′ = Z(HR) − Z(FAR)        Z = inverse standard normal CDF
β  = exp( (Z(FAR)² − Z(HR)²) / 2 ) = exp(d′ · C)
C  = −0.5 × [Z(HR) + Z(FAR)]
```

- **d′ (sensitivity):** can the gate tell a real opportunity from noise?
  Changing a threshold trades hits against false alarms *along* the ROC; it
  cannot raise d′. Only a better-quality signal does that.
- **β (criterion, likelihood ratio):** where the gate sits. β = 1 is unbiased;
  β > 1 is conservative (says "no" more often); β < 1 is liberal (says "yes"
  more often).
- **C (criterion location):** C > 0 conservative, C < 0 liberal; C = 0 is the
  neutral point.

### Convention warning

A common draft formula writes β the other way round:
`exp((Z(HR)² − Z(FAR)²)/2)`. That is the **reciprocal** of the standard
likelihood ratio. It is reported by the tool as `beta_reciprocal` so drafts can
be reconciled, but it must not be labelled as standard β.

The identity `β = exp(d′ · C)` settles the direction: when C < 0 and d′ > 0,
standard β must be < 1 (liberal). A table that shows C < 0 and β > 1 for the
same row is mixing conventions.

Four worked points (pure arithmetic, **not** a measurement of this system):

| HR / FAR | d′ | β (standard) | C | Reading |
|---|---|---|---|---|
| 0.90 / 0.30 | 1.806 | 0.505 | −0.379 | moderate sensitivity, liberal criterion |
| 0.80 / 0.20 | 1.683 | 1.000 | 0.000 | symmetric, unbiased |
| 0.70 / 0.50 | 0.524 | 0.872 | −0.262 | near chance |
| 0.95 / 0.05 | 3.290 | 1.000 | 0.000 | very high sensitivity |

The reciprocal column for the first row is 1.981; that is where the
"1.981 / strict" reading comes from. Under the standard convention the same
row is liberal.

## 2. Running the validation

1. **Define signal and outcome.** Signal = the frozen gate verdict
   `"opportunity"`. Outcome = retrospective check of whether that opportunity
   actually occurred, written as 1 / 0. A "reject" verdict with outcome 1 is a
   miss; with outcome 0 a correct rejection.
2. **Freeze the rule before running.** Thresholds, decision window and outcome
   window must be fixed in advance and recorded on each card. Changing them
   after seeing results invalidates the run, exactly as in the preregistered
   validation playbook.
3. **Build the confusion matrix.** Four cells: hit, miss, false alarm, correct
   rejection. Report all four, not just hits.
4. **Compute d′ and β.** Rates of 0 or 1 send Z to infinity; the tool adds 0.5
   to every cell before forming rates (`(H+0.5)/(H+M+1)`), so a zero cell
   yields a finite estimate.
5. **Compare with a mechanical baseline.** "Always say opportunity" gives
   HR = 1 and FAR = 1, hence d′ = 0; "always reject" also gives d′ = 0. The
   gate must beat 0 to add information.
6. **State the sample size and interval.** With only a few dozen labelled
   cards the 95% interval is wide. Treat the result as a method demonstration,
   not a stable capability estimate.

## 3. History record schema

One JSON object per line in `data/history/cards.jsonl`:

```json
{"card_id":"PAIN-USAGE-METERING-01","decision":"opportunity","outcome":1,
 "decided_at":"2026-01-10","outcome_at":"2026-06-10",
 "outcome_source":"https://example.com/retrospective-check"}
```

`decision` is the frozen verdict; `outcome_source` must name a URL or a
reference id. The file is not shipped with raw corpus text — only labels and
provenance.

Run:

```bash
python scripts/sdt_validate.py --input data/history/cards.jsonl --json
```

## 4. Hard refusal conditions

The tool exits 2 and prints no metrics when any of these holds:

- history file missing, empty or malformed;
- fewer than 30 labelled cards (configurable via `--min-n`, floor 20);
- either decision class missing, or either outcome class missing;
- `outcome_at` earlier than `decided_at` (label leakage);
- missing `outcome_source`, duplicate `card_id`, or an outcome outside 0/1;
- newest label older than 365 days — refresh the outcomes first.

No fallback, no interpolation, no "demo estimate". Refusal is a valid outcome
of the command.

## 5. Limits of this measurement

- Retrospective outcome labels are themselves judgements; they can be wrong
  or biased toward confirming the original call. Independent reviewers help.
- A fixed d′ estimated over past cards does not guarantee the same d′ on a new
  market or a different evidence source.
- The normal-approximation interval is unreliable for very small cells even
  after smoothing. Report the raw confusion matrix next to d′.
- Selection bias: only cards that were written down get labelled. Cards killed
  informally never enter the sample, which inflates apparent accuracy.
- This measures the *gate*, not the quality of the opportunity cards that
  reached it. A clean separation of poor inputs is not a good detector.

## Sources

- Macmillan, N. A. & Creelman, C. D. (2005). *Detection Theory: A User's Guide*, 2nd ed. Lawrence Erlbaum.
- Stanislaw, H. & Todorov, N. (1999). Calculation of signal detection theory measures. *Behavior Research Methods, Instruments, & Computers*, 31(1), 137–149.
- Snodgrass, J. G. & Corwin, J. (1988). Pragmatics of measuring recognition memory. *JEP: General*, 117(1), 34–50.
- Green, D. M. & Swets, J. A. (1966). *Signal Detection Theory and Psychophysics*. Wiley.
