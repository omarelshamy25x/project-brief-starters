"""Validate the marketplace, the plugin manifest and the skill, without the CLI."""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MARKETPLACE = ROOT / ".claude-plugin" / "marketplace.json"
PLUGIN = ROOT / "plugins" / "project-brief-starters"
MANIFEST = PLUGIN / ".claude-plugin" / "plugin.json"
SKILL = PLUGIN / "skills" / "project-brief" / "SKILL.md"

NAME_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")


def load(path):
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def test_the_marketplace_points_at_a_real_plugin():
    data = load(MARKETPLACE)
    assert NAME_RE.match(data["name"])
    assert data["owner"]["name"]
    for entry in data["plugins"]:
        assert NAME_RE.match(entry["name"])
        assert (ROOT / entry["source"]).is_dir()
        assert (ROOT / entry["source"] / ".claude-plugin" / "plugin.json").is_file()


def test_the_manifest_matches_its_entry():
    manifest = load(MANIFEST)
    entry = load(MARKETPLACE)["plugins"][0]
    assert manifest["name"] == entry["name"]
    assert re.match(r"^\d+\.\d+\.\d+$", manifest["version"])
    assert manifest["author"]["name"]


def test_the_marketplace_name_borrows_no_brand():
    name = load(MARKETPLACE)["name"].lower()
    for borrowed in ("claude", "anthropic"):
        assert borrowed not in name


def test_the_skill_has_frontmatter_that_says_when_it_applies():
    text = SKILL.read_text(encoding="utf-8")
    assert text.startswith("---\n")
    front = text[4 : text.index("\n---\n", 3)]
    assert "description:" in front
    description = front.split("description:", 1)[1].strip().lower()
    assert "use when" in description
    assert len(text) > 500


def test_the_skill_names_every_template():
    text = SKILL.read_text(encoding="utf-8")
    for path in (ROOT / "templates").glob("*.md"):
        assert path.name in text, "%s is not offered by the skill" % path.name
