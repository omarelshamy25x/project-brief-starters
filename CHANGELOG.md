# Changelog

## 0.1.0

- Five brief templates, one per project type: Python library, web service, CLI tool, monorepo
  package, data pipeline. Each one asks for rules rather than description, and names what is off
  limits.
- `scripts/brief_lint.py` checks a brief for a missing section, an empty rules list, leftover
  placeholders, no test command, too many lines, and anything that looks like a committed
  credential. Exit 1 on an error, `--strict` to fail on warnings, `--json` for machines.
- A plugin with one skill that guides the whole job, from picking the template to running the
  linter.
