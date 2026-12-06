#!/usr/bin/env python3
"""Check a project brief before you hand it to an agent.

A brief that is too long, still full of angle brackets, or missing the rule that matters costs
more than no brief: the agent follows it confidently and gets the project wrong. This linter
checks the things that can be checked mechanically, and says what it cannot check.

    python scripts/brief_lint.py CLAUDE.md
    python scripts/brief_lint.py CLAUDE.md --json
    python scripts/brief_lint.py templates/python-library.md --allow-placeholders

Exit codes: 0 clean or warnings only, 1 at least one error, 2 the file could not be read.
"""

from __future__ import annotations

import argparse
import json
import re
import sys

#: A brief longer than this is usually a wiki page that should be a skill instead.
LONG_LINES = 200

#: The sections every brief needs, matched loosely against a heading.
REQUIRED = (
    ("what-this-is", re.compile(r"^#{1,3}\s+(what this is|overview|purpose)\b", re.IGNORECASE)),
    ("rules", re.compile(r"^#{1,3}\s+(the rules|rules of this codebase|conventions|guidelines)\b", re.IGNORECASE)),
)

#: A command that runs the tests, in any of the usual shapes.
TEST_COMMAND = re.compile(r"\b(pytest|npm test|yarn test|pnpm test|go test|cargo test|make test|tox|nox|jest|vitest)\b")

#: Strings that look like a committed secret. This is a shape test, not a scanner.
SECRET_SHAPES = (
    re.compile(r"\bsk-[A-Za-z0-9]{16,}"),
    re.compile(r"\bghp_[A-Za-z0-9]{20,}"),
    re.compile(r"\bAKIA[0-9A-Z]{12,}"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}"),
)

PLACEHOLDER = re.compile(r"<[^<>\n]{1,60}>")


def lint(text: str, allow_placeholders: bool = False) -> list:
    """Return the findings for ``text``, each a dict with level, code and message."""
    findings = []
    lines = text.splitlines()

    for code, pattern in REQUIRED:
        if not any(pattern.match(line.strip()) for line in lines):
            findings.append(
                {"level": "error", "code": "missing-" + code, "message": "no section for %s" % code.replace("-", " ")}
            )

    if not TEST_COMMAND.search(text):
        findings.append({"level": "warning", "code": "no-test-command", "message": "no test command is named"})

    if not allow_placeholders:
        placeholders = PLACEHOLDER.findall(text)
        if placeholders:
            findings.append(
                {
                    "level": "error",
                    "code": "placeholder",
                    "message": "%d angle-bracket placeholder(s) left, starting with %s"
                    % (len(placeholders), placeholders[0]),
                }
            )

    if len(lines) > LONG_LINES:
        findings.append(
            {
                "level": "warning",
                "code": "too-long",
                "message": "%d lines; a brief over %d is usually a wiki page" % (len(lines), LONG_LINES),
            }
        )

    for number, line in enumerate(lines, 1):
        for shape in SECRET_SHAPES:
            if shape.search(line):
                findings.append(
                    {"level": "error", "code": "secret", "message": "line %d looks like a committed credential" % number}
                )
                break

    rules_section = _section_lines(lines, REQUIRED[1][1])
    if rules_section is not None:
        bullets = [line for line in rules_section if line.strip().startswith(("-", "*"))]
        if not bullets:
            findings.append({"level": "error", "code": "empty-rules", "message": "the rules section has no rules in it"})
    return findings


def _section_lines(lines, heading):
    """The lines under a heading, up to the next heading of the same or a higher level."""
    start = None
    level = 0
    for index, line in enumerate(lines):
        if heading.match(line.strip()):
            start = index + 1
            level = len(line) - len(line.lstrip("#"))
            break
    if start is None:
        return None
    out = []
    for line in lines[start:]:
        if line.strip().startswith("#") and (len(line) - len(line.lstrip("#"))) <= level:
            break
        out.append(line)
    return out


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="brief_lint", description="Check a project brief.")
    parser.add_argument("path", help="the brief to check, such as CLAUDE.md")
    parser.add_argument("--json", action="store_true", help="print the findings as JSON")
    parser.add_argument("--allow-placeholders", action="store_true", help="do not report angle brackets")
    parser.add_argument("--strict", action="store_true", help="treat warnings as errors too")
    args = parser.parse_args(argv)

    try:
        with open(args.path, encoding="utf-8") as handle:
            text = handle.read()
    except OSError as error:
        sys.stderr.write("error: %s\n" % error)
        return 2

    findings = lint(text, allow_placeholders=args.allow_placeholders)
    if args.json:
        sys.stdout.write(json.dumps(findings, ensure_ascii=False, indent=2) + "\n")
    elif not findings:
        sys.stdout.write("%s: clean\n" % args.path)
    else:
        for finding in findings:
            sys.stdout.write("%s: %s: %s\n" % (finding["level"], finding["code"], finding["message"]))

    errors = [finding for finding in findings if finding["level"] == "error"]
    if args.strict:
        errors = findings
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
