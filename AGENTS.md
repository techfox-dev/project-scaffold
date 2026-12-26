# Project instructions

This repository distributes the project-scaffold Agent Skill. The skill is in `skills/project-scaffold/`, manual behavior checks are in `tests/scenarios.md`, and `ROADMAP.md` tracks progress.

- Run `python3 scripts/check.py` after every change.
- Files under `skills/project-scaffold/templates/` are output for other projects, not instructions for this one.
- For a release, update the version in the skill metadata, plugin manifest, configuration example and changelog together.

## Jira

Project URL: https://techfox.atlassian.net/jira/software/projects/PSAS/boards/175. Site: techfox.atlassian.net. Project: PSAS. Issue type: Task, or Bug for defects. In progress: In Progress. Done: Done. Use the Atlassian MCP server.

- Before starting a feature, fix or change, find its ticket or create one with the goal and acceptance criteria. Move it to In Progress and record its key in ROADMAP.md.
- Before marking a ticket done, run the checks and document what changed, the commit or pull request, the test results and anything left open.
- If Jira is unavailable, stop and tell the user. Never claim that a ticket was created or updated when it was not.
- Keep secrets and personal data out of tickets.

## Confluence

Space URL: https://techfox.atlassian.net/wiki/spaces/PSAS/overview. The repository is the source of truth.

- Page IDs are in `docs/confluence.json`. After a merge, update the page of every listed file that changed, the hub and the Updates page.
- The skill's own files under `skills/` are not copied. The Repository documents page links to them.
- Follow the copying rules in [Confluence and handoff](skills/project-scaffold/references/handoff.md).

## Working style

- **i-have-adhd**: lead with the answer or next action, number the steps, and end open work with one small next action.
- **caveman**: keep chat replies terse without dropping facts.
- **ponytail**: make the smallest complete change and fix root causes.
- **humanizer**: write documents, commits and pull requests in normal, complete sentences.

## Skills to use by default

Use these without waiting for a slash command. If your skill tool does not list one, read `~/.agents/skills/<name>/SKILL.md` and follow it.

| Skill | When |
|---|---|
| `i-have-adhd`, `caveman` | Every reply. The rules above are enough; no need to load the files. |
| `ponytail` | Every coding task. The rules above are enough; load the file for large changes. |
| `humanizer` | Longer prose for other people. |
| `investigate-first` | A bug or failure with an unknown cause, before editing. |
| `verify-and-stop` | Before calling multi-step work done. |
| `grilling` (same as `grill-me`) | I ask to be grilled or to stress-test a plan. For large or vague work, offer it first. |
| `handoff` | I ask for a handoff, or I am moving the work to another agent. |
| `find-skills` | I ask for a skill, or whether one exists. |
