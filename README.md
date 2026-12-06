# project-brief-starters

Templates and a linter for the brief an agent reads before working in a codebase.

Every session with an agent starts with the same file: the project brief, usually `CLAUDE.md` or
`AGENTS.md`. It has one job, which is to stop the agent doing the thing this project does not do.
A brief that is too long, still full of angle brackets, or missing the rule that matters costs
more than no brief, because the agent follows it confidently and gets the project wrong.

This repository is two things: five templates, one per kind of project, and a linter that catches
the mistakes you can check mechanically.

## Install the plugin

```
/plugin marketplace add omarelshamy25x/project-brief-starters
/plugin install project-brief-starters@project-brief-starters
```

Then ask for the brief work in plain words, or run `/project-brief-starters:project-brief`.

## Use the templates without the plugin

Copy the one that matches your project and fill it in:

| Template | For |
| --- | --- |
| `templates/python-library.md` | a package people import |
| `templates/web-service.md` | a server with endpoints and a database |
| `templates/cli-tool.md` | a command people run |
| `templates/monorepo-package.md` | one package inside a larger repository |
| `templates/data-pipeline.md` | jobs that move data |

## Check the brief you wrote

```
python scripts/brief_lint.py CLAUDE.md
```

```
error: placeholder: 6 angle-bracket placeholder(s) left, starting with <what it does>
warning: no-test-command: no test command is named
```

It reports a missing "what this is" section, a rules section with no rules, leftover
angle-bracket placeholders, no test command, a brief over 200 lines, and anything that looks like
a committed credential. Exit 1 means there is an error; `--strict` makes warnings fail too, which
is what you want in CI. `--json` prints the findings as JSON.

## What this does not do

- **It does not know your project.** The linter checks shape, not truth: a brief full of
  confident wrong rules passes it. Only a person who knows the codebase can fill these in.
- **It does not scan for secrets properly.** The credential check is a shape test on a few common
  prefixes. It is a backstop, not a secret scanner; use a real one in CI.
- **It does not decide what belongs in a skill.** A procedure with steps is better as a skill
  than as a line in the brief; the 200-line warning is the only hint it gives.
- **It is not official.** Independent plugin, not made or endorsed by Anthropic, and it uses no
  Anthropic name or logo.

## Contributing

Good first issues are labelled in the tracker. Tests need nothing but pytest:

```
python -m pip install pytest
pytest -q
```

## License

MIT.
