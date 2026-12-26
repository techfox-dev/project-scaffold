"""Run with Python 3.9+ from any working directory."""
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
skill = root / "skills" / "project-scaffold"
entry = (skill / "SKILL.md").read_text(encoding="utf-8")
assert entry.startswith("---\nname: project-scaffold\ndescription: ")
assert len(list(root.glob("skills/*/SKILL.md"))) == 1
for mode in "init adopt audit plan resume review release".split():
    assert f"| {mode} |" in entry, mode
for path in root.rglob("*.md"):
    content = path.read_text(encoding="utf-8")
    assert content.count("```") % 2 == 0, path
    for link in re.findall(r"\]\(([^)]+)\)", content):
        if link.startswith(("https://", "http://", "#")):
            continue
        target = (path.parent / link.split("#")[0]).resolve()
        assert target.is_relative_to(root) and target.exists(), (path, link)
mapping = (skill / "references/templates.md").read_text(encoding="utf-8")
templates = list((skill / "templates").rglob("*.tpl"))
assert len(templates) >= 16
for path in templates:
    assert path.name in mapping and path.stat().st_size, path
release = (skill / "templates/docs/release.md.tpl").read_text(encoding="utf-8")
assert len(re.findall(r"^- \[ \] G\d+", release, re.M)) == 14
print("PASS: seven modes, local links, Markdown fences, templates and 14 release gates")
