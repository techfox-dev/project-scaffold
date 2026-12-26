# Changelog

## Unreleased

- The wizard and adopt now ask for the Jira project and Confluence space URLs when they are missing, and record them in AGENTS.md and README.md.
- Added a Confluence project hub to init and adopt. Agents copy project documents there and record decisions, updates and handoffs.
- Added a checkpoint that runs after each phase and on `/pause` or `/handoff`. It saves in-flight work, merges only when set conditions are met, and leaves a recap.
- Installed skills are now pinned in `skills-lock.json` and restored with `npx skills install` instead of being committed.

## 1.2.0

- Added an agent workflow to init and adopt. Agents log new work in Jira through the Atlassian MCP server, then test and document it before marking the ticket done.
- UI projects now get the impeccable, taste and unslop skills, with an unslop pass and Playwright before and after screenshots for each UI phase.
- ROADMAP.md is now always created when a project has no roadmap, including when adopting with the preserve strategy. IMPLEMENTATION.md no longer counts as a substitute.
- Projects with public copy now get writing and SEO skills, a content audit and a strategy based on the app and its audience, approved before any copy is written.
- Init and adopt now install skills that match the project's stack from wshobson/agents and ECC, chosen from a fixed map.

## 1.1.0

- Added a setup wizard covering apps, repository layout, interface, backend, data, services and hosting.
- Added presets, compatibility rules and create commands.
- Added native SwiftUI and Kotlin guidance.
- Added a Claude Code hook that offers the wizard in empty folders.
- Removed the duplicate project brief and release checklist. The templates are now the only copies.
- Fixed the installation address and the maintainer check for padded tables.

## 1.0.0

- Added seven workflows with automatic selection and approval boundaries.
- Added modular app planning, stack selection, documentation adoption and release checks.
- Included project document templates, optional configuration and maintainer checks.
