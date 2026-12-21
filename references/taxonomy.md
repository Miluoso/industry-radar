# Taxonomy

Load at workflow step 6. A taxonomy is shared infrastructure: version it, and
re-evaluate any model change against a fixed test set.

## Industry / segment / scenario

Use a three-level tree: `industry -> segment -> scenario`. For v0.1 the three pilot
industries are:
- Agent (autonomous agents, agent frameworks, tool use)
- AI Coding (code generation, review, debugging, IDE agents)
- Enterprise knowledge / RAG (retrieval, knowledge management, document QA)

Everything else goes to a watchlist — do not collect deeply until the taxonomy,
collection quality, and analysis model are validated on the pilots.

## Pain-point types (unified, stable codes)

| Code | Type |
|---|---|
| REPEAT | Repetitive manual labor / re-entry |
| FRAGMENT | Information scattered across tools |
| INTERRUPT | Complex task broken across steps |
| COST | High content/production cost |
| REVIEW | High manual review/approval cost |
| INTEGRATE | Tool stitching / copy-paste relays |
| TRACK | Hard to track status/accountability |
| ACCESS | Hard to access or retrieve knowledge |

Assign exactly one primary code and optionally secondary codes. Keep representative
quotes and note differences between phrasings.

## User intent codes

`complaint` / `help-request` / `workaround` / `procurement` / `payment` / `churn` /
`evaluation`. Intent is a separate field from pain type.

## Solution / evidence status

- Solution status: `unsolved` / `partially-solved` / `solved` / `unknown`.
- Evidence type: `discussion` / `review` / `behavior` / `transaction` / `official`.

## Severity vs frequency (separate fields)

Never merge these into one score. Estimate each independently using a defined rubric,
and record the estimation method and uncertainty. Do not use discussion volume as a
proxy for severity.

## Quality evaluation (versioned)

- Human-sample classification checks: Precision, Recall, false-positive rate,
  false-negative rate.
- Cross-industry migration performance; low-confidence sample review.
- On any model or taxonomy upgrade, re-run against a fixed test set and record the
  delta. Never compare results across taxonomy versions without a mapping.

## Sample-selection discipline

Keep a log of why each source/repository was selected. Avoid survivorship bias from
picking only popular repos. A single repo's issues represent only that repo's users —
never extrapolate to a whole industry without independent cross-source confirmation.
