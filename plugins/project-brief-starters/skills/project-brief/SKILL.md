---
name: project-brief
description: Writes or reviews the brief an agent reads before working in a codebase, the file that becomes CLAUDE.md or AGENTS.md. Use when the user asks to create, review, shorten or fix a CLAUDE.md, an AGENTS.md, a repo brief, or asks why an agent keeps getting their project wrong.
---

# The project brief

A brief is read at the start of every session by an agent that has never seen the repository. It
has one job: stop the agent from doing the thing this project does not do. Everything else
belongs in a skill, a README or the code.

## 1. Decide what kind of project this is

Pick the closest template from this plugin's `templates/` directory:

| Template | Use when |
| --- | --- |
| `python-library.md` | a package people import |
| `web-service.md` | a server with endpoints and a database |
| `cli-tool.md` | a command people run |
| `monorepo-package.md` | one package inside a larger repository |
| `data-pipeline.md` | jobs that move data from one place to another |

Copy it, then fill it in. Do not invent a sixth shape unless none of them fits.

## 2. Fill it with rules, not description

The test for a line: **would an agent that read the code get this wrong?** If the code already
says it, cut the line. If the code cannot say it, keep it.

Good rules name a specific action and a specific alternative:

- "Handlers do not talk to the database; they call a repository function."
- "A bug fix comes with the test that would have caught it."
- "The flags in `--compat` are load-bearing for scripts; do not rename them."

Bad rules are adjectives: "write clean code", "be careful with migrations", "follow best
practices". They cost tokens and change nothing.

## 3. Say what is off limits

Name the generated files, the vendored directories and the files another team owns. An agent
that edits a generated file has wasted a session and produced a change nobody can merge.

## 4. Keep it short

Under about 200 lines. If it is longer, the extra is either a skill (a procedure with steps) or a
README (an explanation for a person). The linter warns above 200 lines for that reason.

## 5. Run the linter

```
python scripts/brief_lint.py CLAUDE.md
```

It reports: a missing "what this is" section, a rules section with no rules, leftover
angle-bracket placeholders, no test command, a brief that is too long, and anything that looks
like a committed credential. Exit 1 means fix it before you hand it over.

## What this skill must not do

- Never write a brief from imagination. Read the repository: the test command, the layout and the
  conventions are facts to look up, not to assume.
- Never copy a brief between projects and change only the name. The rules are the value, and they
  differ.
- Never put a secret, a token or a real internal hostname in a brief. It is committed.
