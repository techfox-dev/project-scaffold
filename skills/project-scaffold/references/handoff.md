# Confluence and handoff

Set this up in init and adopt so that a new agent or team member can start without a briefing. The lasting rules go into the target repository's AGENTS.md from the Confluence and Checkpoint sections of the [template](../templates/AGENTS.md.tpl).

## Confluence setup

1. Use the Atlassian connection from [agent workflow](workflow.md#jira-setup). Use the space URL from the wizard, AGENTS.md or README.md, and check that the connection can open it. If there is no URL, ask for it or list the spaces the user can access. Ask which home page to use if the space has more than one candidate. Record the URL as described in [project links](workflow.md#project-links). Creating a space is a separate request.
2. Check who can view the space and tell the user. Documents from a private repository become visible to everyone with access to it.
3. After approval, create the pages below under the home page. If the home page is still the default template, replace its placeholder text with the hub and keep its other content.
4. Record each page ID in `docs/confluence.json` so that later sessions update the same pages.

| Page | Contents |
| --- | --- |
| Hub (home page) | What the product is, current phase and status, how to get started, architecture summary, links to the repository, Jira board and the pages below |
| Decisions | Date, decision, reason, alternatives, status and a link to the ADR if there is one. Newest first. Mark replaced decisions instead of deleting them. |
| Updates | One dated entry per checkpoint: what changed, tickets, pull request, checks and open problems. Newest first. |
| Handoff | A copy of HANDOFF.md |
| Repository documents | One child page for each Markdown file, titled with its path in the repository |

```json
{
  "site": "example.atlassian.net",
  "space": "KEY",
  "pages": { "hub": "123", "decisions": "124", "updates": "125", "documents": "126" },
  "files": { "HANDOFF.md": "127", "README.md": "128", "ROADMAP.md": "129" }
}
```

## Copying documents

- Copy every Markdown file that people or agents write for the project. Skip installed skills, dependencies, generated files and files that only import another file.
- The repository is the source of truth. Copy in one direction, from the default branch to Confluence. Before a branch is merged, only the Handoff and Updates pages may describe its work, and they name the branch.
- Start each copy with a line that gives the source path and commit, and says to edit the file in the repository. Copy the text exactly. Never shorten it.
- Update only pages whose file changed since the commit on the page. Set the version message to `Synced from <commit>`.
- Before updating, check the page's last version message. If someone edited the page by hand, do not overwrite it. Show the user the difference and move wanted changes into the repository first.
- Never copy secrets, personal data or customer data.
- If Confluence is unavailable, finish the rest of the checkpoint, list the unsynced files in HANDOFF.md and tell the user.

## Commands

Claude Code rejects a slash command that no skill provides. Create `.agents/skills/pause/SKILL.md` and `.agents/skills/handoff/SKILL.md` from the [pause](../templates/skills/pause/SKILL.md.tpl) and [handoff](../templates/skills/handoff/SKILL.md.tpl) templates, link both into `.claude/skills/` and commit them. A personal skill with the same name takes priority over the project's in Claude Code, so the rule in AGENTS.md also applies when a personal `/handoff` runs.

## Merge policy

Show this policy in the wizard summary or adoption map. Approval of the setup authorizes agents to commit, push and open pull requests for authorized work, and to merge when every merge condition in the Checkpoint section is true.

Ask whether merging to the default branch deploys to production. If it does, merging needs approval each time unless the user explicitly allows it. If the project has review gates, keep them. A finished phase then waits at its pull request until the user approves it.
