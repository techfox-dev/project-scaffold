# Review and handoff

## 6. Review and resume

**Review prompt**

> Compare the diff against the approved requirements and the base branch. Prioritize incorrect permissions, data loss, broken builds and missing tests. Give each finding a location, impact, reproduction and suggested regression test. Verify external comments against current code. Fix confirmed issues within scope and explain skipped findings. Rerun affected checks.

**Pull request prompt, when authorized**

> Confirm the intended remote, branch and base. Keep unrelated work intact. Push only the requested feature branch and open or update its pull request. Include scope, screenshots where useful, test evidence, migration order, rollback and unresolved risks. Return the actual PR link. Leave merging and deployment to separate instructions.

**Handoff prompt**

To save work for later, run the Checkpoint in the project's AGENTS.md. To pick it up again, use this prompt and start with HANDOFF.md.

> Read the shared instructions and current roadmap. If ROADMAP.md is missing, propose creating it from existing records. Check the working tree against the last handoff. Report the completed task IDs, changed files, decisions, checks run and skipped, known failures, required configuration names and next safe step. Resume only the authorized scope. Do not restart the interview for settled decisions.
