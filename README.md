# Web & Mobile App Scaffold

A reusable [Agent Skill](https://agentskills.io/) for planning new apps, adopting existing repositories and checking release readiness. The skill is named **project-scaffold**. It works from Markdown and requires no runtime service, API key or MCP server.

## Install

From the root of the application you want to work on, use the [Skills CLI](https://github.com/vercel-labs/skills) with Node.js and npx. Select the coding agents when prompted.

```sh
npx skills add thiru-to/web-mobile-app-scaffold --skill project-scaffold
```

For a personal installation across projects, add `-g`. Private repositories require Git access. To inspect discovery before installation, run `npx skills add thiru-to/web-mobile-app-scaffold --list`.

### Manual installation

Download or clone this repository. Copy the **entire** [project-scaffold directory](skills/project-scaffold/) to one appropriate location in your application. Preserve its references and templates. Check for an existing installation first.

| Agent | Project-relative destination |
| --- | --- |
| Codex, Grok Build, Antigravity, OpenCode | `.agents/skills/project-scaffold/` |
| Claude Code | `.claude/skills/project-scaffold/` |
| VS Code with GitHub Copilot | `.github/skills/project-scaffold/` |

Avoid duplicate installations in tools that discover multiple paths. Start a fresh session. Ask the agent to describe the available project-scaffold modes without editing files. If the agent cannot discover skills, attach the [entry point](skills/project-scaffold/SKILL.md) with its adjacent resources available. Use natural language across agents. Slash-command support varies.

## Try it

> Use project-scaffold in adopt mode. Review this existing app and propose how to align the documentation. Preserve the current stack, local instructions and history. Show me the file mapping before editing.

> Use project-scaffold in init mode for a customer portal. Use TanStack Start, static delivery, Tailwind CSS with shadcn/ui, Cloudflare D1 and Better Auth. Interview me first and identify where the trusted API runs.

| Mode | Request |
| --- | --- |
| init | Start discovery for a new app. |
| adopt | Map existing documents and propose a safe migration. |
| audit | Return a read-only gap assessment. |
| plan | Plan a feature against the current architecture. |
| resume | Reconcile the roadmap with the working tree and continue authorized work. |
| review | Inspect a diff and identify actionable regressions. |
| release | Assess readiness and list missing evidence. |

Omit the mode for automatic selection. The skill does not grant permission to deploy, merge or publish. A release assessment depends on verifiable project evidence.

## Stack choices

[Stack guide](skills/project-scaffold/references/stacks.md) covers Next.js and TanStack Start with static or server rendering, Tailwind CSS with daisyUI or shadcn/ui, Expo and native clients, Convex with Clerk, Firebase, Supabase, PostgreSQL or D1 with Better Auth, AWS Amplify, Appwrite and Neon. Confirm version and host compatibility per project.

[Templates](skills/project-scaffold/templates/) are examples for selective adoption. Do not unzip the distribution over an application or bulk-copy these files. The optional [configuration example](skills/project-scaffold/templates/scaffold.yaml.tpl) can be customized as `.scaffold.yaml` in an application. Keep credentials out of it.

## Maintainers

Edit the skill under [skills/project-scaffold](skills/project-scaffold/). Run `python3 scripts/check.py` from this repository to check package structure, links and templates. Python 3.9+ is optional for this check. See [behavior checks](tests/scenarios.md) for manual evaluation in your chosen agent. Update the skill metadata, configuration example and changelog together when releasing a new version.
