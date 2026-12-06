# Contributing

Thanks for looking. This repository holds five brief templates, a linter and one plugin skill.

## Setting up

```
git clone https://github.com/omarelshamy25x/project-brief-starters.git
cd project-brief-starters
python -m pip install pytest
pytest -q
```

Nothing to build. If you have the Claude Code CLI, `claude plugin validate .` is the
authoritative check on the plugin; `pytest` covers the same ground without it.

## What makes a good change

1. **One template or one lint rule per pull request.**
2. **A rule in a template must be checkable.** "Write clean code" is not a rule. "A bug fix
   comes with the test that would have caught it" is.
3. **A new lint rule needs a test that shows it firing and a test that shows it staying quiet**
   on a good brief.
4. **Say what you did not run.**

## What will not be merged

- Copied template text from another project, whatever its licence. Write it yourself.
- A lint rule that fails on a correct brief, or that needs the network.
- Anything that implies Anthropic made, reviewed or endorsed this.

## After you open a pull request

It gets reviewed the same day. The owner merges working pull requests with a merge commit, so
your commit stays under your name.

Prepared with AI assistance.
