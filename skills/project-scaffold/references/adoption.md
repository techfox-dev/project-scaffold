# Existing projects

## Read-only baseline

Inventory tracked and locally changed files without overwriting work. Identify the app boundaries, framework and runtime versions, package manager, database migrations, auth and authorization, deployment, test suites, environment variable names, CI and maintenance scripts. Inspect relevant history where available. Avoid generated, vendored and secret files. Do not run application scripts in the initial audit.

Trace a critical journey from entry point to durable state. Compare docs, implementation and test evidence. Check the [release gates](release.md) against available evidence. Use these findings columns.

| Area | Observed behavior and path | Status | Risk | Recommendation | Verification |
| --- | --- | --- | --- | --- | --- |

Use implemented, partial, missing, unknown or N/A with a reason. Qualify static inspection separately from a passed runtime check. Prioritize data loss, access control, broken builds and expensive migration risks. For audit, stop here and return findings in chat.

## Adoption proposal

Map existing records before creating files. For every affected document give its current path, authoritative destination, proposed action, content to retain and any unresolved conflict.

- Preserve mode keeps filenames and headings, filling critical gaps in place. A missing ROADMAP.md is the exception and is always created.
- Standardize mode aligns headings and terminology while keeping historical entries, task IDs, local instructions, commands and cross-links.
- Consolidate mode proposes a single owner per topic. Explicitly list moves, redirects and deletions for approval. Keep originals unless their removal was authorized.

For example, keep a maintained PRD as the product brief. Reference it from instructions. Preserve an existing CLAUDE.md and its tool-specific directives. Merge genuinely shared rules only after comparing their scope. Preserve case-sensitive filenames and nested instructions. Never backdate decisions or infer historical reasoning.

Every map includes ROADMAP.md under the [roadmap rules](../SKILL.md#roadmap), whichever strategy applies. Fill a new roadmap from existing records and observed evidence, and mark unverified progress as unknown.

Every map also includes the [agent workflow](workflow.md). Ask whether to track work in Jira. Include [Confluence and handoff](handoff.md) with the merge policy. Ask for the [Jira and Confluence URLs](wizard.md#jira-and-confluence-urls) if the repository does not already record them, and list AGENTS.md and README.md in the map as the files that will hold them. Keep existing review gates. If the app has a user interface, list the design skills and Playwright. List the [stack skills](skills.md) that match the existing stack. If it has public copy or content, list the [content setup](content.md), its audit and its strategy documents. Changing existing copy is separate work that follows strategy approval. Reuse an existing issue tracker rule, design system or screenshot setup, and raise any conflict as a decision.

Present findings, proposed map, conflicts requiring a decision and a prioritized roadmap. Ask only about material gaps. Wait for documentation approval.

## Documentation pass

Recheck the working tree. Apply only approved edits. Keep code, dependencies, runtime config, CI and infrastructure unchanged. The approved agent workflow, stack skills and content setup is the only exception, limited to its skill files, lockfile, ignore rules, Playwright development dependency, MCP connection and Confluence pages. Treat .scaffold.yaml as a separate opt-in. Check links and compare the final diff against the approved paths. Record outstanding work without changing implementation status. Report preserved files, new files, changes, unresolved conflicts and verification gaps. Schedule implementation separately.
