"""Run with Python 3.9+ from any working directory."""
from pathlib import Path
import json
import re
import subprocess
import tempfile

root = Path(__file__).resolve().parents[1]
skill = root / "skills" / "project-scaffold"
entry = (skill / "SKILL.md").read_text(encoding="utf-8")
assert entry.startswith("---\nname: project-scaffold\ndescription: ")
assert len(list(root.glob("skills/*/SKILL.md"))) == 1
for mode in "init adopt audit plan resume review release".split():
    assert re.search(rf"^\| {mode} +\|", entry, re.M), mode
for path in root.rglob("*.md"):
    content = path.read_text(encoding="utf-8")
    assert content.count("```") % 2 == 0, path
    for link in re.findall(r"\]\(([^)]+)\)", content):
        if link.startswith(("https://", "http://", "#")):
            continue
        target = (path.parent / link.split("#")[0]).resolve()
        assert target.is_relative_to(root) and target.exists(), (path, link)
for name in ("SKILL.md", "templates/AGENTS.md.tpl"):
    assert "Never substitute IMPLEMENTATION.md" in (skill / name).read_text(encoding="utf-8"), name
assert "A missing ROADMAP.md is the exception" in (skill / "references/adoption.md").read_text(encoding="utf-8")
agents = (skill / "templates/AGENTS.md.tpl").read_text(encoding="utf-8")
for rule in ("## Jira", "## UI work", "unslop", "impeccable", "design-taste-frontend", "Playwright", "## Content", "copywriting", "humanizer", "## Skills", "## Confluence", "## Checkpoint", "/pause"):
    assert rule in agents, rule
for name in ("SKILL.md", "references/wizard.md", "references/adoption.md", "references/delivery.md"):
    text = (skill / name).read_text(encoding="utf-8")
    assert all(ref in text for ref in ("workflow.md", "content.md", "skills.md", "handoff.md")), name
for name in ("templates/AGENTS.md.tpl", "templates/README.md.tpl"):
    text = (skill / name).read_text(encoding="utf-8")
    assert all(field in text for field in ("[Jira project URL or not set]", "[Confluence space URL or not set]")), name
wizard = (skill / "references/wizard.md").read_text(encoding="utf-8")
assert all(ask in wizard for ask in ("What is the Jira project URL?", "What is the Confluence space URL?"))
mapping = (skill / "references/templates.md").read_text(encoding="utf-8")
templates = list((skill / "templates").rglob("*.tpl"))
assert len(templates) >= 16
for path in templates:
    assert path.relative_to(skill / "templates").as_posix() in mapping and path.stat().st_size, path
release = (skill / "templates/docs/release.md.tpl").read_text(encoding="utf-8")
assert len(re.findall(r"^- \[ \] G\d+", release, re.M)) == 14
manifest = json.loads((skill / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
version = manifest["version"]
assert f'version: "{version}"' in entry and f"workflow version {version}" in entry
assert f'version: "{version}"' in (skill / "templates/scaffold.yaml.tpl").read_text(encoding="utf-8")
assert f"## {version}\n" in (root / "CHANGELOG.md").read_text(encoding="utf-8")
hooks = json.loads((skill / "hooks/hooks.json").read_text(encoding="utf-8"))
assert "new-project.sh" in hooks["hooks"]["SessionStart"][0]["hooks"][0]["command"]


def run_hook(folder):
    return subprocess.run(
        ["sh", str(skill / "hooks/new-project.sh")],
        env={"PATH": "/usr/bin:/bin", "CLAUDE_PROJECT_DIR": folder},
        capture_output=True, text=True, check=True,
    ).stdout


with tempfile.TemporaryDirectory() as folder:
    (Path(folder) / "README.md").touch()
    output = json.loads(run_hook(folder))["hookSpecificOutput"]
    assert output["hookEventName"] == "SessionStart" and output["additionalContext"]
    (Path(folder) / "package.json").touch()
    assert run_hook(folder) == ""
print("PASS: modes, links, fences, templates, 14 release gates, versions and hook")
