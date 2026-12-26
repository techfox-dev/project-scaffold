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
| Session starts in an existing repository | Hook prints nothing. |
