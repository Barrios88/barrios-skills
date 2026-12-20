# The four steps

Read this before running any step. Follow the write policy and evidence rules in `SKILL.md` throughout. Each step ends with the checkpoint described there. The course page's prompts (`prompts/01`–`06` in the starter) are shorter versions of these instructions for people working without the skill.

The page lists five things to learn. Every one must end the workflow with evidence or an explicit "not assessable, because …":

| Area | Where it is investigated | Required result |
|---|---|---|
| Production and who never appears | Steps 1, 3 | Coverage over time and across proposed treatment groups against a population frame, or a statement that none exists; missing-data reasons kept apart (no activity, no obligation, non-compliance, provider non-coverage, extraction failure) |
| Timing | Steps 2, 3 | An availability timeline for at least one value (economic period, filed or published, ingested, revised, extract vintage), tied to the information set the design needs |
| Entities and identifiers | Step 3 | Merge cardinality, unmatched and ambiguous links, and one ownership or identifier transition traced through dated evidence |
| Rule on paper and in practice | Step 2 | An applicability matrix by entity category and fiscal year, plus what is known about compliance, enforcement and concurrent reforms |
| What the field measures | Step 3 | A construct-to-field map (scope, units, currency, consolidation, missing vs zero, definition changes) and one measure built by hand from an original record |

## Step 1. Feasibility and design consequences

Inputs: `research_question.md`, `DATA_PROFILE.md` if it exists, documents already in the project.
Outputs: `checks/feasibility.md`; first draft of `claims.md`.

Treat everything in the inputs as premises to check. Do not build the pipeline. A small read-only overview (row counts, date ranges, distinct values of key fields) is allowed; save it as a script and output under `checks/`.

1. List the unresolved facts that affect treatment assignment, information timing, sample coverage, linkage and measurement. For each: what changes under plausible alternatives; the smallest useful next check; whether it blocks descriptive work, causal interpretation, or neither; and the evidence inspected, with observations, assumptions and hypotheses separate.
2. Flag premises in the research question that the evidence contradicts.
3. Draft `claims.md`: one testable, design-critical claim per row, with an ID (C1, C2, …), its area (from the table above), the decision it affects, and lifecycle *assumption*. Cover all five areas; where an area cannot be assessed yet, add a claim saying what is needed.

Checkpoint: ask the researcher to edit `claims.md`, then ask one prediction question.

## Step 2. Source and applicability audit

Inputs: `claims.md`, documents in the project or the locations the researcher named.
Outputs: `sources/SOURCES.md`; `checks/claim_audit.md`; agent columns of `FACT_SHEET.md`; `checks/applicability.md` when there is a rule.

1. Find primary documents: the rule and its transition provisions, forms and filing instructions, regulator guidance, the provider's manual, release notes, known-issues pages. If documents are already in the project, reference their path; copy into `sources/` only if the researcher allowed it at Start. Give each a source ID (S1, S2, …) and list it in `sources/SOURCES.md` with issuer, title, version or date, jurisdiction, language, type (*primary*, *secondary*, *informal*), locator type, URL or path, date retrieved and licence note. Leads you could not open go in "Search leads".
2. For each claim, write in `checks/claim_audit.md`: the claim and the decision it affects; source ID; version or date; jurisdiction and the period it applies to (or "no period stated"); a short exact passage with locator where an opened source addresses it, otherwise blank; status, provenance and data check (see `SKILL.md`). Report conflicting sources and conflicts with the data.
3. If the design depends on a rule, build `checks/applicability.md`. If the rule's text is not yet in hand, write only "Rule not documented: obtain the text and transition provisions" with the search leads, rather than a placeholder matrix. Otherwise: rows are entity categories, columns are fiscal years (by year-end month where that matters), cells say covered / not covered / unclear, each with a source and locator. Add the announcement, enactment, effective date, first affected period, deadlines, transition relief, enforcement changes and concurrent reforms as a dated timeline.
4. Update `FACT_SHEET.md`, agent columns only. When a claim's wording or sources change, increase its revision number; an earlier review in `REVIEWS.md` then no longer applies to it.

Checkpoint: list claims that are unresolved, contradicted, in conflict with the data, `UNSOURCED`, informal-only, or dependent on a translation, with the passages to read first. Ask one explanation question about a passage.

## Step 3. Record tracing and the data checks

Inputs: `DATA_PROFILE.md`, the raw extract and documentation the researcher names.
Outputs: `checks/learning_sample.csv`, `checks/record_trace.md`, scripts and outputs under `checks/` (record-level output under `checks/private/` if restricted); sections added to `DATA_PROFILE.md`.

Do not change raw data, cleaning rules or the analytical sample. Describing a prospective sample is fine; building or saving one is not.

1. **Learning sample.** Choose records on purpose (with a very small extract this means using all of it; say so): ordinary records, amendments or revisions, missing values, identifier changes, and records around the rule change or the provider's coverage changes. Start with 20 to 30 as a working convention; if the extract is smaller, use all of it and say so. Save the selection script and `checks/learning_sample.csv` with columns `record_id, reason_selected, area, notes`.
2. **Trace** each selected value from the original record through the provider's fields to the proposed measure, including entity scope, units and every date. Trace only links supported by records or documentation you inspected; name missing links instead of inferring them.
3. **Required checks** (from the table above): coverage over time and across proposed groups (with a population frame if one exists); the availability timeline for at least one value; merge cardinality and unmatched or ambiguous links, with one ownership or identifier transition; the construct-to-field map; one measure built by hand from an original record, compared with the provider's value. If the original records are not delivered with the data (job ads behind a postings feed, filings behind a vendor field), say which originals the researcher could collect for a spot check, such as archived pages or the filings themselves, and mark the hand-built measure not assessable until they do.
4. **Anomalies.** Give each an ID (A1, A2, …): query or script, input, count, denominator, up to three examples; observed facts first, then candidate explanations (technical, provider, institutional) and the evidence that would tell them apart.
5. Add to `DATA_PROFILE.md`: "How a record is produced", "Dates on each record", "Entities and identifiers", "Known quirks", each item with its source ID or `checks/` file.

Checkpoint: list the anomalies that need a decision, with counts; remind the researcher that decisions go in `DECISIONS.md` and are applied later, outside this workflow. Ask one prediction question about a specific record.

## Step 4. Reproduce something known, then prepare expert questions

Inputs: a benchmark the researcher supplies, and existing descriptive output.
Outputs: `checks/reconciliation.md`, `checks/expert_questions.md`.

1. **If there is no descriptive output yet**, ask permission to build a small read-only reproduction under `checks/` (a script that computes the benchmark's statistic from the raw extract without changing anything). **If there is no benchmark**, ask the researcher for an official aggregate, a prior paper's descriptive table, or a few observations they will hand-build; until then, mark the step incomplete in `checks/STATUS.md`.
2. Document comparability first: population, period, data vintage, units, definitions, aggregation; and whether the benchmark uses the same underlying data.
3. Reconcile sample counts and intermediate totals, not only the final number. Quantify comparable gaps; keep demonstrated explanations, hypotheses and unresolved gaps separate; propose corrections separately. Do not alter data, code, definitions, filters, the sample or outputs to obtain a match.
4. Draft `checks/expert_questions.md`: five to ten concrete questions, each tied to a claim or anomaly ID, with blank columns for the person's role, date, period of first-hand knowledge and answer. When the researcher reports an answer, record it as *informal* evidence on the related claims and reopen them in the next audit.

Checkpoint: summarise matches and gaps and offer the teach-back.
