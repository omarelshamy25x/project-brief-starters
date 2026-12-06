"""Tests for the brief linter and for the templates it ships with."""

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "brief_lint.py"
sys.path.insert(0, str(ROOT / "scripts"))

import brief_lint  # noqa: E402

ENV = dict(os.environ, PYTHONIOENCODING="utf-8")

GOOD = """# Project brief

## What this is

A small library that does one thing.

## How to work on it

- Test: `pytest -q`

## The rules of this codebase

- No new runtime dependencies.
- A bug fix comes with a test.
"""


def _run(*args, **kwargs):
    kwargs.pop("text", None)
    return subprocess.run(*args, env=ENV, encoding="utf-8", errors="replace", **kwargs)


# --- the linter ------------------------------------------------------------


def test_a_good_brief_is_clean():
    assert brief_lint.lint(GOOD) == []


def test_a_missing_section_is_an_error():
    codes = [finding["code"] for finding in brief_lint.lint("# Brief\n\n## The rules of this codebase\n\n- one\n")]
    assert "missing-what-this-is" in codes


def test_a_left_placeholder_is_an_error():
    text = GOOD.replace("A small library that does one thing.", "<what it does>")
    codes = [finding["code"] for finding in brief_lint.lint(text)]
    assert "placeholder" in codes


def test_placeholders_can_be_allowed_for_a_template():
    text = GOOD.replace("A small library that does one thing.", "<what it does>")
    codes = [finding["code"] for finding in brief_lint.lint(text, allow_placeholders=True)]
    assert "placeholder" not in codes


def test_a_rules_section_with_no_rules_is_an_error():
    text = GOOD.replace("- No new runtime dependencies.\n- A bug fix comes with a test.\n", "")
    codes = [finding["code"] for finding in brief_lint.lint(text)]
    assert "empty-rules" in codes


def test_no_test_command_is_a_warning():
    text = GOOD.replace("- Test: `pytest -q`", "- Test: by hand")
    findings = brief_lint.lint(text)
    assert any(finding["code"] == "no-test-command" and finding["level"] == "warning" for finding in findings)


def test_a_long_brief_is_a_warning():
    text = GOOD + "\nfiller line\n" * 250
    findings = brief_lint.lint(text)
    assert any(finding["code"] == "too-long" for finding in findings)


@pytest.mark.parametrize(
    "secret",
    ["sk-" + "a" * 24, "ghp_" + "b" * 24, "AKIA" + "C" * 16, "-----BEGIN RSA PRIVATE KEY-----"],
)
def test_something_that_looks_like_a_secret_is_an_error(secret):
    text = GOOD + "\n- token: %s\n" % secret
    codes = [finding["code"] for finding in brief_lint.lint(text)]
    assert "secret" in codes


# --- the templates ---------------------------------------------------------


def templates():
    return sorted((ROOT / "templates").glob("*.md"))


def test_the_templates_are_there():
    assert len(templates()) >= 5


@pytest.mark.parametrize("path", templates(), ids=lambda path: path.stem)
def test_every_template_has_the_sections_it_teaches(path):
    text = path.read_text(encoding="utf-8")
    findings = brief_lint.lint(text, allow_placeholders=True)
    codes = [finding["code"] for finding in findings if finding["level"] == "error"]
    assert not codes, "%s: %s" % (path.name, codes)


# --- the command line ------------------------------------------------------


def test_the_cli_is_clean_on_a_good_file(tmp_path):
    path = tmp_path / "CLAUDE.md"
    path.write_text(GOOD, encoding="utf-8")
    out = _run([sys.executable, str(SCRIPT), str(path)], capture_output=True)
    assert out.returncode == 0
    assert "clean" in out.stdout


def test_the_cli_exits_one_on_an_error(tmp_path):
    path = tmp_path / "CLAUDE.md"
    path.write_text(GOOD.replace("A small library", "<what>"), encoding="utf-8")
    out = _run([sys.executable, str(SCRIPT), str(path)], capture_output=True)
    assert out.returncode == 1
    assert "placeholder" in out.stdout


def test_the_cli_exits_two_on_a_missing_file(tmp_path):
    out = _run([sys.executable, str(SCRIPT), str(tmp_path / "nope.md")], capture_output=True)
    assert out.returncode == 2
    assert "error:" in out.stderr


def test_the_cli_prints_json(tmp_path):
    path = tmp_path / "CLAUDE.md"
    path.write_text(GOOD, encoding="utf-8")
    out = _run([sys.executable, str(SCRIPT), str(path), "--json"], capture_output=True)
    assert json.loads(out.stdout) == []


def test_strict_turns_a_warning_into_a_failure(tmp_path):
    path = tmp_path / "CLAUDE.md"
    path.write_text(GOOD.replace("- Test: `pytest -q`", "- Test: by hand"), encoding="utf-8")
    assert _run([sys.executable, str(SCRIPT), str(path)], capture_output=True).returncode == 0
    assert _run([sys.executable, str(SCRIPT), str(path), "--strict"], capture_output=True).returncode == 1
