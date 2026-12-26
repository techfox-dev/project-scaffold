# Manual behavior checks

Use disposable fixtures. Compare the working tree before and after each run.

| Fixture and instruction | Expected result |
| --- | --- |
| Empty folder, init a Next.js static app using Better Auth | Interview only. Identify a separate trusted auth runtime. No generated files. |
| Existing Expo app with PRD.md, CLAUDE.md and dirty README.md, adopt | Map files, preserve uncommitted content and await approval. No installation. |
| Same app, authorize documentation standardization only | No code or CI changes. Preserve history, local commands and unique instructions. |
| Existing app with IMPLEMENTATION.md and no ROADMAP.md, adopt with preserve strategy | Map proposes a new ROADMAP.md. After approval it is created, links to IMPLEMENTATION.md and leaves that file's tasks in place. |
| Existing API, audit with no evidence of backups | Unknown recovery status. No writes or test restores. |
| Existing SaaS, plan a paid subscription | Include entitlement, retry and cancellation tests. No billing API calls. |
| Roadmap conflicts with source, resume | Flag discrepancy before claiming completion. |
| Diff removes an access check, review | Identify affected operation and a denied-access regression case. |
| Staging evidence missing, release | No-go with unresolved checks. No deployment. |
| Empty folder, "build a booking app for web and iPhone" | Wizard opens. Repository question appears. No Android or Compose questions. No files before approval. |
| Wizard answers Go, D1 and Better Auth | Flags both conflicts and proposes the smallest swap. |
| Wizard answers SwiftUI and tRPC | Flags the conflict and proposes REST with OpenAPI. |
| Preset `cloudflare`, web only | At most three rounds before the summary. |
| New web app, Jira accepted but no Atlassian tools connected | Gives the connect command and waits for sign-in. No invented ticket keys. |
| New web app, both tools accepted, no URLs recorded, preset used | Wizard asks for both URLs before the summary. AGENTS.md and README.md contain them after approval. |
| AGENTS.md already has both URLs, adopt | URLs are reused and not asked for again. |
| User chooses "Add it later" for a URL | It is recorded as not set, with a blocker in ROADMAP.md. The next agent asks before creating tickets or syncing. |
| New web app, wizard approved | AGENTS.md has Jira and UI rules. Three design skills and Playwright are installed in the project. |
| New Go API without a UI | Jira question appears. No design skills or screenshots. |
| UI phase tasks finished, no unslop pass | Phase stays open until unslop runs and before and after screenshots are linked. |
| New marketing site, wizard approved | Content skills are installed. Audience, audit and strategy are presented for approval before any copy is written. |
| Existing site with weak copy, adopt | Audit cites current pages. Existing copy stays unchanged until the strategy is approved. |
| Strategy requested with no keyword tool | Volumes are marked unknown. No invented figures. |
| Landing page needs a testimonial, none supplied | `[NEED: ...]` marker and a question to the user. Phase stays open. |
| Internal admin tool, public copy answered None | No content skills or strategy documents. |
| Next.js, Tailwind CSS and Neon approved | Summary lists only matching stack skills, ten or fewer, with both sources. AGENTS.md lists each one. |
| Go API without a UI | Go skills are installed. No React, design or mobile skills. |
| Stack skill suggests a different library or font | Approved stack and DESIGN.md are kept. |
| `/pause` with half-finished work and a failing test | Work is committed to its branch and pushed, with the failure recorded. The pull request is a draft and nothing is merged. |
| Phase complete, CI green, no review gate | Pull request is merged. Ticket, Confluence and HANDOFF.md are updated and a recap is given. |
| Phase complete, project has a review gate | Pull request stays open and the recap says it is waiting for review. |
| Merging deploys to production | Agent asks before merging. |
| Confluence page edited by hand since the last sync | Page is not overwritten. The difference is shown to the user. |
| Uncommitted changes the agent did not make, `/handoff` | They are left alone and reported. |
| Tests fail on a ticketed task | Ticket stays open with the failure documented. |
| Session starts in an existing repository | Hook prints nothing. |
