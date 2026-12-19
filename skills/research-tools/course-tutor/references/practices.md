# Practice map

Each practice below comes from a module of *Claude Code for Accounting Research*. For each one: what it is, the evidence that shows it in use, what does not count, and the section of the module page that teaches it. The module pages are the source of truth. If this map and a page disagree, follow the page and tell the student the map is out of date.

Map written December 2026 against the course site as of that month.

## Where the course lives

- Site: `https://johnmbarrios.com/claude-code-accounting/`
- Module pages: `modules/01-foundations.html`, `modules/02-empirical-loop.html`, `modules/03-edgar-text.html`, `modules/04-wrds-mcp-scale.html`, `modules/05-writing-verify.html`, `modules/06-ai-knowledge-market.html`
- Lab pages: `labs/day1.html` through `labs/day5.html` (Module N lab is `dayN`)
- Protocol card: `verification.html`. Prompts: `prompts.html`. Setup: `setup.html`, `setup-wrds.html`.
- If a page will not load, read its source instead: `https://raw.githubusercontent.com/Barrios88/claude-code-accounting/main/<same path with .qmd>` (for example `modules/05-writing-verify.qmd`). If both fail, use a local copy of the course if the student has one. Otherwise say so and work from this map, noting that the current page was not read. Lab checks need the page itself; see the skill's lab-check mode.

## Module 1: Foundations

**1.1 A working Claude Code setup in a project folder.** Evidence: the session runs in a project folder, not the home directory; the student can open a new session there. Page: Setup; Module 1, "Claude Code as a terminal-resident RA".

**1.2 A CLAUDE.md that loads.** Evidence: a project `CLAUDE.md` naming data sources, conventions and verification rules. Does not count: a file that exists but was never checked; ask whether they confirmed it loads in a fresh session (asking the new session what it says is the check). Page: Module 1, "CLAUDE.md: instructions that persist".

**1.3 Four-component prompts.** Prompts name file, operation, aggregation and output. Evidence: `prompts_tried.md` or similar notes; otherwise ask for a recent prompt and check it against the four components. Page: Module 1, "Goal-first prompting: four components"; Prompts page, Module 1.

**1.4 Numbers come from named scripts.** Evidence: outputs in the project trace to scripts (`*.py`, `*.do`, `*.R`). Does not count: numbers that exist only in chat or notes with no script. Page: Module 1 lab, Part C.

**1.5 One number, one independent source.** **Student's check.** Evidence: a note saying which number was checked, against what, and where. Page: Verification, Module 1; Module 1, "Verify this: one number, one independent source".

**1.6 Plan Mode, redirecting and permission modes.** Ask: do they use Plan Mode for multi-step work, interrupt rather than argue, and know when they leave Manual mode? Page: Module 1, "Plan Mode: a first look", "Redirect, don't argue", "Permission modes".

## Module 2: The empirical loop

**2.1 The pipeline reruns from the README in a fresh clone.** Evidence: a README with run steps that match the scripts. Only a real fresh-clone rerun proves it; offer to do one as a lesson. Page: Module 2, "Reproducibility as code, not chat lore".

**2.2 DATA_PROFILE.md before the first figure.** Evidence: what one row is, a uniqueness test with both counts, coverage by period, and rules for duplicates and amendments. It must exist before the first figure was produced, not merely before the figure script was written. Git dates, a `LOG.md` entry or the student's report can establish the order; if none does, mark the timing not verified. Page: Module 2, "Profile the data before you plot it".

**2.3 DECISIONS.md and an attrition table.** Evidence: entries that say what was decided and why; a table where every change in sample size is explained. Partial: decisions with no attrition table, or a template with no real entries. Page: Module 2 lab, checklist.

**2.4 Join counts recorded.** Evidence: row counts before and after each join, and unmatched keys, in `LOG.md`, `DECISIONS.md` or script output saved to a file. Page: Module 2, "SEC FSDS anatomy".

**2.5 Raw series plotted before aggregation.** Evidence: a firm-level plot (before and after winsorizing, if they winsorize) from a script. Page: Verification, Module 2.

**2.6 Two sanity checks named in advance.** **Student's check.** One benchmark comparison and one plausibility check, each written down with a source *before the figure rendered*. Checks chosen after seeing the figure do not count. Accept a dated note or the student's report of when they were written, and record which it was. Page: Module 2, "Sanity checks: two, minimum, before you sign off"; Verification, Module 2.

## Module 3: EDGAR text and skills

**3.1 A polite, cached EDGAR pipeline.** Evidence: a User-Agent set in code, a rate limit at or under 10 requests per second, and a cache so reruns fetch nothing already fetched. Show the code lines. Page: Module 3, "EDGAR mechanics" and "Pipeline robustness".

**3.2 Reading the quality report on failures.** Evidence: a quality report with an extraction rate and a one-line diagnosis per failure. Does not count: a headline success rate alone. Page: Module 3, "Common failure: treating the quality-report number as the deliverable".

**3.3 An audit-sample protocol for a text measure.** The protocol is checkable; the coding itself is a **student's check**. Acceptance conditions, from the Verification page: about fifty filings, stratified across high, middle and low values of the measure and across firm size and industry; a coding rubric decided before coding starts; an inter-rater agreement statistic if more than one person codes, or a plain statement that one person did. Does not count: a convenience sample, or a claim that the measure is valid. Page: Module 3, "Measurement validity"; Verification, Module 3.

**3.4 A skill the student built.** Evidence: a `SKILL.md` in the project or `~/.claude/skills/` that the student wrote or adapted, with a description written as a trigger condition, not a title. Ask whether it fires in a fresh session. Does not count: skills installed from the course catalog. Page: Module 3, "SKILL.md anatomy" and "The five-step workflow".

**3.5 A paper-reading skill that cites table and column.** Evidence: notes produced by it that cite a table and column for each number. Page: Module 3, "A second skill: reading a paper".

## Module 4: WRDS MCP and scale

Students without WRDS access take the public FSDS fallback track in the Module 4 lab. Assess them on the fallback evidence noted under each entry; mark 4.4 and 4.10 not applicable. Students with no Module 4 work at all: mark the module not started, not skipped.

**4.1 Credentials outside the project.** Evidence: no `.env` or `.mcp.json` with secrets in the project, or `git check-ignore` confirms them ignored. The password search is the student's to run (Module 4 lab checklist command). Never open the env file. Page: Module 4, "The architecture, one hop at a time" and "Ritual and hygiene".

**4.2 Iron-law filters in every Compustat query.** Evidence: `indfmt = 'INDL'`, `datafmt = 'STD'`, `popsrc = 'D'`, `consol = 'C'` in every `funda`/`fundq` query in the scripts or `PULLS.md`; CRSP share-type and exchange filters written explicitly. Fallback track: a written list of the XBRL tags behind each variable and why each was chosen. Page: Module 4, "The iron laws"; Module 4 lab, Fallback track step 3.

**4.3 Four inspection checks after every pull.** Evidence: written row count against a prior expectation, a look at sample rows, null shares, date range; awareness that a pull of exactly 100,000 rows has hit the tool's default cap. Page: Module 4, "Inspect before you trust".

**4.4 Link counts and multiple-match rules.** Evidence: for CIK-to-`gvkey` or `gvkey`-to-`permno` joins, rows before, rows after, unmatched rows and keys matched more than once, plus a `DECISIONS.md` rule for multiple matches. Fallback track: not applicable (the fallback panel has no crosswalk). Page: Module 4, "Check the link before you trust the N".

**4.5 A pull record.** Evidence: `PULLS.md` with date, exact SQL, row count and file hash per extract. Fallback track: the build command, quarter, row count and file hash for `fallback_panel.parquet`. Page: Module 4 lab checklist.

**4.6 Scale discipline and metadata.** Evidence: explicit column lists (no `SELECT *` against WRDS tables or raw extracts), Parquet and DuckDB for large extracts, a metadata table documenting variables with units. Page: Module 4, "Scale discipline" and "Metadata as context engineering".

**4.7 Feasibility assessment before a nontrivial pull.** Ask whether they ask the agent for a feasibility assessment before building a linkage or a large pull. Applies on the fallback track too (the lab adapts the prompt to the fallback panel). Page: Module 4, "Feasibility-assessment prompting"; Prompts page.

**4.8 Python–Stata replication of a reported regression.** Optional extension. Evidence: both versions in the project, with the second written independently. The lab gives the second session only a written description of the model, never the `.do` file. Coefficients agree to six decimals, and any standard-error gap is explained by a named default. Does not count: a translated script, even if the numbers match. Fallback track: the lab's `roa` on `log(at)` model. Page: Module 4, "Two languages, one answer"; Module 4 lab, Stata bridge extension.

**4.9 Sub-agents, with their summaries checked.** Ask whether they split work across sub-agents and how they check what comes back. Page: Module 4, "Sub-agents".

**4.10 Tunnel torn down.** Student's report. Page: Module 4, "Ritual and hygiene".

## Module 5: Writing, safety and verification

**5.1 Git with checkpoint commits.** Evidence: `git log --oneline` shows commits at real checkpoints (download, clean, measure, figure or table) with messages that say why. Does not count: one large commit. Page: Module 5, "Git as the operating system".

**5.2 The paper trail checked against commits.** **Student's check** for the verdict. Evidence: a note recording which `DECISIONS.md` claim was checked against which commit, and whether the diff supports it. Page: Module 5, "Paper trails".

**5.3 No hand-typed numbers.** Evidence: empirical quantities in the manuscript (coefficients, means, sample sizes, percentages) come in through `\input{}` or macros from script-generated files. Search the `.tex` prose for every literal empirical quantity, whether or not it matches a current output, since a stale or invented number matches nothing. Trace each to its generated file and the script that writes it. Ignore years, section and table numbers, and other literals that are not results. Page: Module 5, "No hand-typed numbers".

**5.4 The two-check credential audit.** You may run the first check (committed credential files). The second, the secret search, is the student's. Give them one block to run in their own terminal, not as separate `!` lines (each `!` line is a separate shell, so `read` and the search would not share the variable):

```bash
read -s SECRET
: "${SECRET:?nothing entered}"
git log --all --oneline -S"$SECRET"
git grep -l -F --untracked -e "$SECRET"
unset SECRET
```

For a WRDS project, the Module 5 page's version (`source ~/.wrds-mcp.env` with the `WRDS_PASSWORD` guard) does the same for the WRDS password. Repeat for each other secret the project uses. A project that uses no secrets runs the first check only. Record one of three outcomes per search: matches found, ran with no matches, or did not complete (an error, or the guard stopped it). Only "ran with no matches" passes. If a credential file is in git history, deleting it now does not remove it from old commits: the secret must be changed first, then removed from history. Page: Module 5, "Credential hygiene: the two-check audit".

**5.5 Licensed data kept out of git.** Evidence: `.gitignore` excludes credentials, raw data and WRDS-derived files, and `git log --all --full-history --oneline -- <data paths>` is empty. You may run this. Page: Module 5 lab, Hygiene.

**5.6 Permission rules.** Evidence: `.claude/settings.json` deny rules for credential files and licensed-data paths. Applies as soon as a project holds credentials or licensed data. Page: Module 5, "Permission rules: writing the boundary down".

**5.6b A blocking hook.** Evidence: a hook in `.claude/settings.json` for a check that must run every time. The course adds hooks when a check repeats across projects, so a missing hook is not a gap in a single new project. Assess it only when a recurring check calls for one or the student asks. Page: Module 5, "Permission rules" and "What to set up after this course".

**5.7 Clean-room referee and separate reviews.** Evidence: a referee report written to disk by a session that saw only the draft; for a consequential design choice, separate reviews summarized with every objection kept. Page: Module 5, "The clean-room referee".

**5.8 A delegation line and editor-not-rewriter.** Ask for their banal/meaningful rule; check whether feedback prompts ask for comments rather than rewrites. Page: Module 5, "The banal/meaningful line" and "Editor, not rewriter".

**5.9 Citations resolved.** **Student's check.** Each agent-supplied citation opened at its DOI or journal page, with the page or table the sentence relies on recorded. Page: Module 5, "No unread citations".

**5.10 AI_USE.md.** Evidence: one line per task (date, tool, what it did, what was checked). Page: Module 5, "Paper trails" and the learning objectives.

**5.11 A sandbox (stretch).** Evidence: pasted output showing an access outside the project folder blocked. Page: Module 5, "Environment first"; Module 5 lab, Environment stretch.

## Module 6: Seminar

**6.1 The position memo.** The memo is the student's own writing. Check only the Module 6 page's requirements: one page, specific components of research production the student claims stay human, at least one assigned reading and at least one concrete experience from the build modules. You may discuss the readings, ask questions and argue the other side. Do not draft, outline, rewrite or grade the argument. Page: Module 6, "The position memo".

## After the course

Module 5, "What to set up after this course", gives the order: every project gets a CLAUDE.md, a progress log and git from day one; a correction given three times becomes a skill; permission rules arrive as soon as a project holds credentials or licensed data; sub-agents, hooks and global skills come when a pattern repeats across projects. Use it to judge whether a student is overbuilding as well as underbuilding.
