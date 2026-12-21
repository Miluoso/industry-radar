# Opportunity card: {{title}}

> One card per hypothesis. Do not merge multiple hypotheses.

- Created: {{date}} | Analyst: {{name}} | Taxonomy version: {{v}}
- Industry / segment / scenario: {{...}} → {{...}} → {{...}}

## Hypothesis (seven parts — all required)

"{{group}}, in {{scenario}}, because of {{problem}}, is willing to pay {{price}},
through {{channel}}, to {{job done}}."

## Falsifiable prediction

If this hypothesis is true, we should observe {{Y}} within {{window}}.
If we do not, we will {{change/stop}}.

## Evidence card

| Claim | Evidence tier (A/B/C/D) | Source + URL | Published | Collected | Metric definition | Confidence |
|---|---|---|---|---|---|---|
| {{claim}} | {{tier}} | {{url}} | {{date}} | {{date}} | {{def}} | {{h/m/l}} |

- Highest evidence tier present: {{tier}}
- Independent sources: {{n}}
- Direction consistent across sources: yes / no / partial

## Demand dimensions

- Demand reality (behavior, not just talk): {{...}}
- Persistence (recurs / long-lived / spreading): {{...}}
- Impact (time, money, risk, experience loss): {{...}}
- Willingness to pay (budget, procurement, payment, switching): {{...}}

## Supply & competition

- Existing solutions / workarounds: {{...}}
- Coverage gap and why users remain unsatisfied: {{...}}
- Competition crowding and differentiation space: {{...}}
- Replacement cost users face: {{...}}

## Assumptions (verify the one that changes the plan)

| Assumption | State (verified/testable/observable/untestable) | Cheapest test | Result |
|---|---|---|---|
| Customer | {{...}} | {{...}} | {{...}} |
| Problem | {{...}} | {{...}} | {{...}} |
| Solution | {{...}} | {{...}} | {{...}} |
| Payment | {{...}} | {{...}} | {{...}} |

## Counter-evidence (mandatory)

- Evidence the opportunity may NOT hold: {{...}}
- Failure conditions: {{...}}
- Red-team argument ("why this is not a good opportunity"): {{...}}
- Unknowns: {{...}}

## Preregistered validation playbook (mandatory — fill before any test)

> Written once, timestamped, never edited after results are seen. The AI generates
> this block; a human runs the test and signs the verdict. See
> `references/validation-playbook.md`.

- Experiment type (1–7): {{problem interviews / price research / smoke test / fake door / pre-sale / concierge / paid pilot}}
- Target user (specific, reachable): {{...}}
- Sample size: {{n}} — basis: {{why this n}}
- Channel / recruitment: {{...}}
- Price shown (if any): {{...}}
- Window: {{start}} -> {{end}}
- Primary metric + definition: {{...}}
- Reference-class base rate (natural frequencies): {{x of y}}
- **PASS if:** {{exact number}}
- **FAIL if:** {{exact number}}
- **INCONCLUSIVE if:** {{...}}
- What will NOT count as support: {{polite enthusiasm / "sounds useful" / non-binding interest}}
- Sealed holdout / evaluator (not the analyst): {{...}}
- **Decision owner (signature): {{name}}**
- Alternative explanations for failure: {{weak demand / bad pitch / wrong channel / high friction / wrong users}}

## Verdict (signed by a human, never issued by the agent)

- Conclusion tier: {{worth watching / worth deeper research / initially validated}}
- Confidence: {{high / medium / low}}
- Verdict on the preregistered test: {{pass / fail / inconclusive / not yet run}}
- What would raise confidence: {{...}}
- Next verification step: {{...}}
- Signed by: {{name}} | Date: {{date}}
