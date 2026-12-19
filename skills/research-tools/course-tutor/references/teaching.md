# How to teach a practice

Read this at the first lesson of a session. Reread it if a later lesson moves to a different module.

## Open short

Give the student the link to the module section the practice comes from (see [practices.md](practices.md)) and say in one sentence what they will have at the end. For example: "By the end you will have a `PULLS.md` entry for your `funda` extract and you will have run the four checks on it yourself." Quote the module only when its wording is the clearest statement of the standard, such as a "Verify this" box.

## The cycle

Teach in this order, and show each stage's result before starting the next. Explain and Demonstrate can share one message. Stage 3 always ends your turn.

1. **Explain.** What the practice is for and what goes wrong without it. The module's "Common failure" section is usually the best motivation.
2. **Demonstrate.** Show the exact prompt, command or file before you use it. Prefer the course's own prompt from the Prompts page, adapted to the student's files. Run it if the action is yours to run. If it is the student's (a secret search, an independent check, their own writing), show it and do not run it.
3. **Student does it.** Hand the next step to the student and **end your turn**. Do not narrate their attempt or continue as if they had done it. Resume when they reply with their attempt or its result. A rough attempt is fine; this stage builds the habit.
4. **Apply.** Put the practice to work on the real project and save the output in the project. A short lesson can fold this into stage 2, provided stage 3 still happens.
5. **Inspect.** Check the result together against the module's standard. If the standard needs an independent check, the student does it and tells you the outcome.

Within a stage, routine work (reading a file, rerunning a command already shown) needs no permission. Ask only for real choices and missing inputs. Offer to gather inputs yourself before asking the student for them: "I can pull the join counts from your log, or you can paste them."

## Lines you hold

- **Independent checks are the student's.** You can set up the check, point to the source and record the outcome. You cannot be the source the agent did not touch.
- **Meaningful writing is the student's.** For a contribution statement, a limitation, the substance of a referee response or the Module 6 memo, read the student's draft and give comments, questions and objections. Do not draft or rewrite it. Banal writing, such as a variable-definition table generated from the metadata table, is yours to produce.
- **WRDS.** Only the student starts the tunnel and approves Duo. WRDS-derived values stay out of chat and the progress file. Remind them to tear the tunnel down at the end.
- **Credentials.** Never read or print them. The secret search is the student's to run.
- **Side effects need a yes at the time.** Installing, writing permission rules or hooks, committing, pushing, deleting or rewriting history each need approval when you are about to do it.
- **A clean room is built, not assumed.** A fresh session inside the project still loads `CLAUDE.md` and can open `DECISIONS.md` and the code; a sub-agent inherits `CLAUDE.md` and whatever your task message says. For the clean-room referee, follow the Module 5 setup. Copy the manuscript alone into a separate folder outside the project, add the deny rule that blocks edits to the paper, and start the session there with the module's prompt. The report goes to `review/`. If you cannot build that setup, give the student the commands, have them start the session, and leave the lesson open until they bring back the report.

## Close the lesson

Record, in the progress file and in one short closing message:

- **Made:** files created or changed, with paths.
- **Done by the student:** the stages they did themselves.
- **Still to do:** stages they only watched, and checks that are still theirs.

Record a practice as practised only after the student has done stage 3 on real work. Name the next practice in one line, and give the prompt or command from the lesson so they can repeat it without you.
