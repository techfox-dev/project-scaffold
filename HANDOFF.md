# Handoff

Updated: 2026-12-26

## Current state

- The wizard and adopt mode ask for the Jira project and Confluence space URLs when they are missing. This is on `main` at commit `7b625a1`.
- The version is still 1.2.0. The changes are under Unreleased in CHANGELOG.md.
- The Confluence pages for this project exist. Their IDs are in `docs/confluence.json`.
- `python3 scripts/check.py` passes.

## Open

- PSAS-1 is in progress until the Jira and Confluence cases in `tests/scenarios.md` pass in a live wizard run.
- The next version has not been released.

## Blockers

None known.

## Next step

Start a new session in an empty folder, ask for a web app with a preset, and check that the wizard asks for both URLs before the summary.
