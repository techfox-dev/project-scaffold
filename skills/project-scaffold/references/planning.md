# Planning

## 3. Plan and hand off

After scope approval, propose a phased implementation plan in chat. Include the system boundaries, data flow, permission matrix, dependencies, risks, testing and operational costs. Give each requirement a stable ID and link it to a test. Ask for plan approval. Once approved, save the following in the repository, merging with existing conventions. Plan approval authorizes these documents only unless the user also requested implementation.

| File | Required contents |
| --- | --- |
| `PROJECT.md` | Resolved brief, scope, journeys, acceptance criteria, assumptions and outstanding decisions. |
| `plan.md` | Architecture, route and rendering table, schema, indexes, API contracts, access matrix, integration responsibilities, failure handling, environments and rollout. |
| `docs/adr/0001-stack.md` | Decision, date, status, context, alternatives, evidence, consequences and reversal cost. Add numbered records for consequential decisions. Supersede old decisions explicitly. |
| `ROADMAP.md` | Always required. Ordered phases with progress, milestones, dependencies, verification evidence and blockers. Include task IDs, affected surfaces and acceptance tests here unless `IMPLEMENTATION.md` exists and owns them. |
| `CHANGELOG.md` | Unreleased changes by phase, breaking changes, migrations and dated releases. Exclude secrets and personal data. |
| `AGENTS.md` | Concise shared instructions, paths, verified commands, active constraints and handoff rules. Keep the full interview in this playbook. |
| `README.md` and `docs/runbook.md` | Setup, environment variable names, local services, test accounts, deployment, alerts, recovery and troubleshooting. Complete commands as they are verified. |

If the project has public copy, also follow [copy and content](content.md) and map its pages and topics to roadmap tasks.

Example roadmap entry for a private project workspace, only if in scope.

> - [ ] P2.1 · R04 · Depends on P1.2. A member can read their workspace. An outsider using the same resource ID gets no data. A removed member loses live access. Record the integration test path, environment and result before checking this off.

For a feature, map each requirement to existing code and a regression test. Identify backward compatibility for mobile clients and cached static assets. Plan migrations, flags and rollback where applicable. Preserve existing task IDs. Add decisions only for material trade-offs. Reuse existing ADR numbering and record unknown rationale explicitly.

When using this skill, keep discovery instructions in the installed skill. Project files should remain understandable to developers without it.
