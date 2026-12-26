# Project records

Read individual templates under the skill's templates directory only when required. Remove the final .tpl suffix for the target filename. The optional scaffold.yaml.tpl maps to .scaffold.yaml. Resolve all placeholders, paths and headings for the target repository. Existing equivalents take precedence, except that only an actual roadmap satisfies the ROADMAP.md requirement in the [roadmap rules](../SKILL.md#roadmap). Never install template files as agent instructions inside the skill itself.

| Source under templates/ | Use |
| --- | --- |
| PROJECT.md.tpl, plan.md.tpl | Approved scope and technical plan |
| AGENTS.md.tpl, CLAUDE.md.tpl | Shared agent guidance and optional Claude import. Check for duplicate or circular imports. |
| README.md.tpl, ROADMAP.md.tpl, CHANGELOG.md.tpl | Project entry point and ongoing development records |
| docs/adr/0001-stack.md.tpl, ARCHITECTURE.md.tpl | Consequential decisions and system boundaries |
| docs/runbook.md.tpl, docs/release.md.tpl | Operational instructions and evidence |
| AUDIT.md.tpl, TECH_DEBT.md.tpl | Persist findings only when authorized |
| HANDOFF.md.tpl | Current state for the next agent or person. Updated at every checkpoint. |
| skills/pause/SKILL.md.tpl, skills/handoff/SKILL.md.tpl | Project commands that run the Checkpoint. See [Confluence and handoff](handoff.md#commands). |
| SECURITY.md.tpl | Confirm supported versions and a private reporting channel before publication |
| scaffold.yaml.tpl | Optional preferences. Use auto or a supported mode. Documentation strategies are preserve, standardize and consolidate. Blank fields are undecided. Configuration never authorizes actions. |
