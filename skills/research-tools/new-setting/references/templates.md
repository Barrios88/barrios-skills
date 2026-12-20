# File templates

Each template is a `## <path>` heading followed directly by one markdown block; the site's build script turns these into the starter folder, so keep that shape. Create only files that do not exist; when a file exists, add missing sections and keep what is there. Dates are ISO (YYYY-MM-DD).

**Output formats** (no starter file; the agent creates these)

- `checks/feasibility.md`: one section per unresolved fact (U1, U2, …): what changes, smallest next check, blocks descriptive / causal / neither, evidence inspected.
- `checks/claim_audit.md`: one row per claim with ID, revision, source ID, version, period, passage and locator, status, provenance, data check; then a "Conflicts" list (K1, K2, …).
- `checks/applicability.md`: entity category × fiscal year matrix with sources, then the dated timeline.
- `checks/record_trace.md`: one section per traced record; then the required checks; then anomalies A1, A2, … with query, input, count, denominator, examples, explanations.
- `checks/reconciliation.md`: comparability table, then gaps (demonstrated / hypothesis / unresolved).
- `checks/expert_questions.md`: question, related ID, and blank columns for role, date, period known first-hand, answer.
- `checks/teach_back.md`: question, the researcher's answer in their words, source shown, gaps, retest planned.

## research_question.md

```markdown
# Research question
Your words. Anything not yet answered says "(to fill)".

## Question
(to fill)

## The new dataset or setting, and what is unfamiliar
(to fill)

## Where the raw data and documentation live
(to fill)

## Design in one paragraph (treatment, comparison, outcome, timing)
(to fill)

## Data handling
- May the model read the data and documents? (to fill)
- May copies of documents be stored in sources/? (to fill)
- Will this project be pushed anywhere public? (to fill)
- May record-level examples go in checks/, or only checks/private/? (to fill)
```

## claims.md

```markdown
# Design-critical claims
One testable claim per row. Lifecycle: assumption -> audited -> reviewed (reviewed is set in REVIEWS.md, by you).

| ID | Claim | Area | Decision it affects | Lifecycle |
|----|-------|------|---------------------|-----------|
| C1 | (to fill) | production / timing / entities / rule / measure | (to fill) | assumption |
```

## FACT_SHEET.md

```markdown
# Fact sheet
Filled by the agent from checks/claim_audit.md. Your reviews go in REVIEWS.md,
matched by ID and revision. A changed claim gets a new revision and needs a new review.

| ID | Rev | Claim | Source ID and locator | Applies to period | Decision it affects | What changes if wrong | Status | Provenance | Data check |
|----|-----|-------|-----------------------|-------------------|---------------------|-----------------------|--------|------------|------------|
```

## REVIEWS.md

```markdown
# Reviews (yours only)
The agent never writes this file. A review covers one claim at one revision.

| ID | Rev | Reviewed on | Passage checked and applies to my period? | Note |
|----|-----|-------------|--------------------------------------------|------|
```

## DATA_PROFILE.md

```markdown
# Data profile

## How a record is produced
Economic activity -> obligation or incentive to report -> submitted record ->
provider collection and transformation -> extract -> analytical sample.
Who can drop out at each step, and why:

## Dates on each record
| Date | Field | Meaning | Source ID |
|------|-------|---------|-----------|
| Economic period | | | |
| Filed or published | | | |
| Ingested by provider | | | |
| Revised | | | |
| Extract vintage | | | |

## Entities and identifiers
Unit of observation; identifiers; how mergers, renamings and delistings are handled.

## Known quirks
| Quirk | Evidence (source ID or checks/ file) | Consequence for the design |
|-------|--------------------------------------|----------------------------|
```

## DECISIONS.md

```markdown
# Decisions (yours)
One entry per decision about the data or the sample. Applied later, outside the new-setting workflow.

| Date | Decision | Why | Evidence (claim, anomaly or source ID) | Records affected |
|------|----------|-----|-----------------------------------------|------------------|
```

## sources/SOURCES.md

```markdown
# Sources

## Opened
| ID | Path or file | Issuer | Title | Version or date | Jurisdiction | Language | Type | Locator type | URL | Retrieved | Licence note |
|----|--------------|--------|-------|-----------------|--------------|----------|------|--------------|-----|-----------|--------------|

## Search leads (not opened)
| Lead | Where found | Why it might matter |
|------|-------------|---------------------|
```

## checks/STATUS.md

```markdown
# Status
States: not started -> draft written -> awaiting review -> reviewed. Only you set "reviewed".

| Step | Files | Date | State | Reviewed (your date) |
|------|-------|------|-------|----------------------|
| Start | research_question.md and planning files | | not started | n/a |
| 1 Feasibility | checks/feasibility.md, claims.md | | not started | |
| 2 Source audit | checks/claim_audit.md, checks/applicability.md, FACT_SHEET.md | | not started | |
| 3 Record trace | checks/record_trace.md, checks/learning_sample.csv | | not started | |
| 4 Reconciliation | checks/reconciliation.md, checks/expert_questions.md | | not started | |
| Teach-back | checks/teach_back.md | | not started | |
| Decision | checks/decision.md | | not started | |
```

## checks/decision.md

```markdown
# Decision on scaling up
Date:

## Blocks further descriptive work
| Item (claim, anomaly or gap ID) | Consequence | Next check | Resolved when |
|---------------------------------|-------------|------------|---------------|

## Blocks causal interpretation only
| Item | Consequence | Next check | Resolved when |
|------|-------------|------------|---------------|

## Decision
```
