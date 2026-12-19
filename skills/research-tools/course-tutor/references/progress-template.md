# Progress file template

Save as `COURSE_PROGRESS.md` at the agreed location. Keep it short: link files, do not copy them. Never put credentials or WRDS-derived values in it; it may end up in git.

```markdown
# Course progress: Claude Code for Accounting Research

Project: <path>
Started: <YYYY-MM-DD> · Last updated: <YYYY-MM-DD>
Course stage: <not started | through Module N | applying to own work>
Modules assessed: <list> · Assessed at commit: <short hash>
Course pages read this session: <list, or "map only: site unreachable">

## Next step
<one line: the practice and the stage to resume at>

## Active lesson
Practice: <id and name> · Page: <URL>
- [x] Explain
- [x] Demonstrate
- [ ] Student does it
- [ ] Apply
- [ ] Inspect
Outputs so far: <paths>

## Status by practice
| ID | Practice | Project status | Student practised | Student's check | Evidence | Checked |
|----|----------|----------------|-------------------|-----------------|----------|---------|
| 1.2 | CLAUDE.md that loads | working | yes | — | `CLAUDE.md`; student confirmed in a fresh session | 2026-12-19 |
| 2.6 | Two sanity checks | partial | no | pending | checks listed in `notes/checks.md`, no sources yet | 2026-12-19 |
| 5.4 | Credential audit | not verified | no | pending | committed-file check empty; secret search not yet run | 2026-12-19 |

Project status: working · partial · not started · not verified · not applicable · declined · unresolved
Student's check: pending · passed · failed (as the student reports it) · — (none needed)

## Risks found ahead of your modules
- <practice id: what was found, with the file or commit>

## Lab checks
- <date> Module N lab: <x> of <y> pass; <failing boxes>; student's checks outstanding: <boxes>

## Lessons completed
- <date> <practice>: made <paths>; student practised <stages>; still to practise <stages>

## Open questions
- <anything unresolved that matters for the next step>
```
