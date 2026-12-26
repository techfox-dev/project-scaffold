# Project Scaffold

A reusable [Agent Skill](https://agentskills.io/) for planning new apps, adopting existing repositories and checking release readiness. The skill is named **project-scaffold**. It works from Markdown and requires no runtime service, API key or MCP server. An optional hook opens the setup wizard in Claude Code.

## Install

From the root of the application you want to work on, use the [Skills CLI](https://github.com/vercel-labs/skills) with Node.js and npx. Select the coding agents when prompted.

```sh
npx skills add techfox-dev/project-scaffold --skill project-scaffold
```

For a personal installation across projects, add `-g`. Private repositories require Git access. To inspect discovery before installation, run `npx skills add techfox-dev/project-scaffold --list`.

### Manual installation

Download or clone this repository. Copy the **entire** [project-scaffold directory](skills/project-scaffold/) to one appropriate location in your application. Preserve its references and templates. Check for an existing installation first.

| Agent                                    | Project-relative destination       |
| ---------------------------------------- | ---------------------------------- |
| Codex, Grok Build, Antigravity, OpenCode | `.agents/skills/project-scaffold/` |
| Claude Code                              | `.claude/skills/project-scaffold/` |
| VS Code with GitHub Copilot              | `.github/skills/project-scaffold/` |

Avoid duplicate installations in tools that discover multiple paths. Start a fresh session. Ask the agent to describe the available project-scaffold modes without editing files. If the agent cannot discover skills, attach the [entry point](skills/project-scaffold/SKILL.md) with its adjacent resources available. Use natural language across agents. Slash-command support varies.

## Try it

> Use project-scaffold in adopt mode. Review this existing app and propose how to align the documentation. Preserve the current stack, local instructions and history. Show me the file mapping before editing.

> Use project-scaffold in init mode for a customer portal. Use TanStack Start, static delivery, Tailwind CSS with shadcn/ui, Cloudflare D1 and Better Auth. Interview me first and identify where the trusted API runs.

| Mode    | Request                                                                   |
| ------- | ------------------------------------------------------------------------- |
| init    | Open the setup wizard for a new app.                                      |
| adopt   | Map existing documents and propose a safe migration.                      |
| audit   | Return a read-only gap assessment.                                        |
| plan    | Plan a feature against the current architecture.                          |
| resume  | Reconcile the roadmap with the working tree and continue authorized work. |
| review  | Inspect a diff and identify actionable regressions.                       |
| release | Assess readiness and list missing evidence.                               |

Omit the mode for automatic selection. The skill does not grant permission to deploy, merge or publish. A release assessment depends on verifiable project evidence.

## Setup wizard

In init mode the skill asks short multiple-choice rounds, then shows one summary for approval. Choose a preset to skip most questions.

1. Shape: web, mobile, both or backend only
2. Apps: web framework, Expo, React Native, SwiftUI, Kotlin, and monorepo or separate repositories
3. Interface: Tailwind CSS by default, then shadcn/ui, HeroUI or daisyUI
4. Backend: managed platform or own API, hosting, language, framework, runtime, REST or GraphQL, Docker
5. Data: database, host, ORM, cache
6. Services: sign-in, email, files, payments
7. Extras: jobs, realtime, push, AI, monitoring, Jira and Confluence, public copy

The [wizard](skills/project-scaffold/references/wizard.md) lists every option. [Stack rules](skills/project-scaffold/references/stacks.md) hold the presets, compatibility rules and create commands. [Native apps](skills/project-scaffold/references/native.md) covers SwiftUI and Kotlin.

### Agent workflow

Init and adopt also set up rules that coding agents follow in every later session. See [agent workflow](skills/project-scaffold/references/workflow.md).

- **Jira**: agents log a ticket before new work, then test the change and document the ticket before marking it done. This uses the [Atlassian MCP server](https://support.atlassian.com/atlassian-ai-gateway/docs/get-started-with-the-atlassian-remote-mcp-server/). You sign in through the browser.
- **Confluence**: project documents are copied from the repository to a Confluence space, with a hub, decisions, updates and handoff pages. The repository stays the source of truth.
- **Project links**: the wizard asks for the Jira project and Confluence space URLs if the repository does not have them, then records them in AGENTS.md and README.md.
- **Handoff**: each finished phase, `/pause` or `/handoff` runs one checkpoint. It runs the checks, commits, pushes and updates the pull request, Jira and Confluence, then leaves a recap. It merges only when checks pass and no review or production approval is waiting. See [Confluence and handoff](skills/project-scaffold/references/handoff.md).
- **UI projects**: the setup installs [impeccable](https://github.com/pbakaus/impeccable), [taste](https://github.com/Leonxlnx/taste-skill) and [unslop](https://github.com/heydamir/unslop) into the project. Agents run unslop as each UI phase nears completion and save Playwright screenshots before and after.
- **Stack skills**: the setup picks skills that match your stack from [wshobson/agents](https://github.com/wshobson/agents) and [ECC](https://github.com/affaan-m/ECC), and installs only those. See [stack skills](skills/project-scaffold/references/skills.md) for the full map.
- **Copy and content**: the setup installs writing and SEO skills from [marketingskills](https://github.com/coreyhaines31/marketingskills) and [humanizer](https://github.com/blader/humanizer). Agents define the audience, run an audit and get a content strategy approved before writing. See [copy and content](skills/project-scaffold/references/content.md).

### Automatic start in Claude Code

The skill folder is also a Claude Code plugin with one SessionStart hook. When a session starts in a folder with no project files, the hook tells Claude to open the wizard once you describe what you want to build. It writes nothing and stays silent in existing projects. A hook cannot display questions by itself, so the wizard appears after your first message.

The hook needs a POSIX shell. In a project-level installation it runs after you accept the workspace trust prompt. To turn it off, set `"project-scaffold@skills-dir": false` under `enabledPlugins` in your Claude Code settings. Other agents ignore the hook, so ask for the wizard by name.

[Templates](skills/project-scaffold/templates/) are examples for selective adoption. Do not bulk-copy these files. The optional [configuration example](skills/project-scaffold/templates/scaffold.yaml.tpl) can be customized as `.scaffold.yaml` in an application to preset wizard answers. Keep credentials out of it.

## Maintainers

Work is tracked on the [Jira board](https://techfox.atlassian.net/jira/software/projects/PSAS/boards/175) and documented in the [Confluence space](https://techfox.atlassian.net/wiki/spaces/PSAS/overview). Both need access to the site.

Edit the skill under [skills/project-scaffold](skills/project-scaffold/). Run `python3 scripts/check.py` from this repository to check package structure, links and templates. Python 3.9+ is optional for this check. See [behavior checks](tests/scenarios.md) for manual evaluation in your chosen agent. Update the skill metadata, plugin manifest, configuration example and changelog together when releasing a new version.
