# Agent workflow

Set this up in init and adopt so that coding agents follow it in every later session. The lasting rules live in the target repository's AGENTS.md, taken from the matching sections of the [template](../templates/AGENTS.md.tpl). Merge them into existing instructions. Leave out the Jira section only if the user declines Jira, and the UI section only if the project has no user interface. For public copy, also follow [copy and content](content.md). Install matching [stack skills](skills.md) at the same time. Set up [Confluence and handoff](handoff.md) after Jira.

List each connection, install and file below in the wizard summary or adoption map. Run them only after approval. The skills are third-party code that runs with the agent's permissions, so name their sources in the summary.

## Project links

AGENTS.md holds the Jira project URL and the Confluence space URL, because every agent reads it first. README.md links to both for people. If the project uses .scaffold.yaml, fill in `jira_url` and `confluence_url` there too. When a URL changes, update every copy and `docs/confluence.json`. Leave out the line for a tool the user declined.

## Jira setup

1. Look for connected Atlassian tools that can read and create Jira issues. If there are none, give the user the command for their agent and wait for them to sign in. Sign-in uses the browser, so never ask for a password or token in chat.

   | Agent | Command |
   | --- | --- |
   | Claude Code | `claude mcp add --transport http atlassian https://mcp.atlassian.com/v2/mcp`, then `/mcp` to sign in |
   | Codex | `codex mcp add atlassian --url https://mcp.atlassian.com/v2/mcp` |
   | Others | Add `https://mcp.atlassian.com/v2/mcp` as an HTTP server using the [Atlassian guide](https://support.atlassian.com/atlassian-ai-gateway/docs/get-started-with-the-atlassian-remote-mcp-server/) |

2. Use the project URL from the wizard, AGENTS.md or README.md, and check that the connection can open it. If there is no URL, ask for it, or list the sites and projects the user can access and ask which to use, even if there is only one. Creating a new Jira project is a separate request.
3. Read the project's issue types and statuses. Do not assume that a status is called Done.
4. Record the project URL, site, project key, issue type and the in-progress and done statuses in AGENTS.md. Approval of this setup allows agents to create, comment on and transition tickets for authorized work in that project only.
5. Create tickets for approved roadmap tasks when work on them starts, unless the user asks for the whole backlog up front. Record each key beside its task in ROADMAP.md.

If the connection cannot be completed, finish the other setup, record Jira as a blocker in ROADMAP.md and tell the user. Do not start implementation without a ticket unless the user agrees to it. Never report a ticket that was not created.

## UI setup

Applies to any project with a user interface. Skip skills that are already installed in the project. Run from its root and replace the agent names with the ones in use.

```sh
npx skills add pbakaus/impeccable --skill impeccable -p -y -a claude-code codex
npx skills add Leonxlnx/taste-skill --skill design-taste-frontend -p -y -a claude-code codex
npx skills add heydamir/unslop --skill unslop -p -y -a claude-code codex
```

Commit `skills-lock.json`, which pins every skill to a commit. Do not commit the installed files, because the taste skill alone is over 130 MB. Add `.agents/skills/*` and `.claude/skills/*` to `.gitignore`, with exceptions for the project's own `pause` and `handoff` skills. Add `npx skills install` to the setup commands in AGENTS.md and README.md. It restores the pinned versions after cloning. The taste skill includes a Claude Code Stop hook and scripts that need Node.js 22 or later. Start a new session if the skills do not appear.

For web, add `playwright` as a development dependency with the project's package manager, then run `npx playwright install chromium`. For native apps, capture the simulator or emulator with the project's existing screenshot tool, or Maestro if there is none. The unslop and taste skills target web interfaces, so use impeccable alone for native screens.

## UI phase loop

1. **Before** — Before the first UI edit in a phase, capture every affected screen. For a new screen, use its first working render.
2. **Build** — Load impeccable and the taste skill together. Impeccable owns the product context, the design system in DESIGN.md and the quality checks. Taste supplies art direction for new or replaced layouts. One agreed direction covers both.
3. **Unslop** — When the phase's UI tasks work and before the phase is marked complete, run unslop on every affected screen. It shows its audit and direction and waits for the user before editing. Generated images can cost money and need their own approval. A result of "no slop" is a valid outcome.
4. **Check** — Run impeccable's audit and the project's tests again, because the unslop pass changes code. Fix regressions in contrast, focus, keyboard use and responsive layout.
5. **After** — Capture the same screens with the same route, data, theme and viewport sizes. Open both images and compare them. Fix what looks generic or broken and capture again.
6. **Record** — Link the before and after images from the phase in ROADMAP.md and add them to the Jira ticket.

When the skills disagree, follow the user's brief and existing brand first, then accessibility, then DESIGN.md, then the skills.

Keep an existing screenshot folder if the project has one. Otherwise save images as `docs/screenshots/<phase>/<screen>-<width>-before.png` and the matching `-after.png`. Cover at least one desktop and one phone width.

```sh
npx playwright screenshot --full-page --viewport-size "1440,900" http://localhost:3000/ docs/screenshots/p2/home-1440-before.png
npx playwright screenshot --full-page --viewport-size "390,844" http://localhost:3000/ docs/screenshots/p2/home-390-before.png
```

For signed-in screens use a test account and `--load-storage` with a git-ignored state file. Use synthetic data so that no personal details or secrets appear in the images.
