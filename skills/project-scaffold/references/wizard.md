# Setup wizard

Pick the stack in a few short rounds, then get one approval. Write no files until the summary is approved.

## How to ask

- **Claude Code**: use the AskUserQuestion tool, one call per round. It takes at most 4 questions with 2–4 options each and adds "Other" itself. Name the entries under "Also" in the question text so the user can type one.
- **Other agents**: post each round as a numbered list with lettered options. Accept replies such as `1a 2bc`.
- Put the recommended option first and mark it. Give each option a one-line trade-off.
- Skip anything already answered by the request, the repository, .scaffold.yaml or an earlier round. Skip rows whose condition is false. Drop options that [stack rules](stacks.md) exclude.
- "You choose" or no preference means take the recommended option and label it as an assumption.

## Round 1 · Shape

| Question | Options | Also |
| --- | --- | --- |
| What are you building? | Web app · Mobile app · Web and mobile · Backend or API only | CLI, browser extension, desktop |
| How should we choose the stack? | Preset (fastest) · Walk through each choice | |

With **Preset**, offer the presets in [stack rules](stacks.md), ask rounds 2 and 7 only for what the preset leaves open, then go to the summary.

## Round 2 · Apps

| Question | Ask when | Options | Also |
| --- | --- | --- | --- |
| Web framework | Web | TanStack Start · Next.js · Astro (content sites) · React + Vite (SPA) | React Router, SvelteKit, Nuxt |
| Web rendering | Framework supports both | SSR · Static | Static with SPA shell |
| Mobile, select all that apply | Mobile | Expo · Bare React Native · Native iOS (SwiftUI) · Native Android (Kotlin, Compose) | Flutter, Kotlin Multiplatform |
| Repository | More than one app or service | Monorepo · Separate repositories | |

Recommend a monorepo when one team ships the apps together. Recommend separate repositories when teams, access or release cycles differ.

## Round 3 · Interface

| Question | Ask when | Options | Also |
| --- | --- | --- | --- |
| Styling | Web, Expo or React Native | Tailwind CSS (default) · CSS Modules · Plain CSS | Panda CSS, vanilla-extract, StyleSheet |
| Web components | Web | shadcn/ui · HeroUI · daisyUI · None | Base UI, Mantine, MUI |
| Mobile components | Expo or React Native | HeroUI Native · React Native Reusables · None | Tamagui |

Native iOS uses SwiftUI components and native Android uses Material 3. Do not ask.

## Round 4 · Backend

| Question | Ask when | Options | Also |
| --- | --- | --- | --- |
| Backend | Always | Own API and database · Supabase · Convex · Firebase | Appwrite, AWS Amplify, none |
| Hosting | Always | Cloudflare · AWS · Google Cloud · Azure | Vercel, DigitalOcean, Vultr, Hetzner, Fly.io, Railway |
| Language | Own API | TypeScript · Go · Rust · Java | Python, C# (.NET), Kotlin, C or C++, PHP, Ruby |
| API style | Own API | REST with OpenAPI · GraphQL · tRPC (TypeScript clients only) · gRPC (between services) | WebSocket |

Then ask, for an own API only:

| Question | Options | Also |
| --- | --- | --- |
| API framework, TypeScript | Web framework's own server · Hono · Fastify · NestJS | Elysia, Express |
| API framework, Go | chi · Gin · Echo · net/http | Fiber |
| API framework, Rust | Axum · Actix Web | Rocket, workers-rs |
| API framework, Java | Spring Boot · Quarkus | Micronaut |
| API framework, C or C++ | Drogon (C++) · libmicrohttpd (C) | Confirm that C is a real requirement |
| Runtime, TypeScript | Host default · Node.js · Bun · Cloudflare Workers | Deno |
| Docker | Production and local · Local services only · No | |

## Round 5 · Data

Skip for Convex, Firebase, Appwrite and Amplify. For Supabase ask only the ORM question.

| Question | Options | Also |
| --- | --- | --- |
| Database | PostgreSQL · MySQL or MariaDB · Cloudflare D1 · SQLite | MongoDB, Turso, SQL Server |
| Database host | Neon · Provider's managed database · PlanetScale · Self-hosted | Supabase as plain Postgres |
| ORM or query layer, TypeScript | Drizzle · Prisma · TypeORM · Kysely | Raw SQL |
| Cache or queue store | None yet · Redis or Valkey · Cloudflare KV and Queues | Upstash |

Other languages: Go uses sqlc or GORM, Rust uses SQLx or SeaORM, Java uses JPA (Hibernate) or jOOQ, Python uses SQLAlchemy, C# uses EF Core. Recommend the first and mention the second.

## Round 6 · Services

| Question | Options | Also |
| --- | --- | --- |
| Sign-in | Better Auth · Clerk · Backend platform's auth · None | Auth0, WorkOS, Cognito, Keycloak |
| Email | Resend · Cloudflare Email Service · Amazon SES · SMTP | Postmark, SendGrid, none |
| File storage | None · Cloudflare R2 · Amazon S3 · Backend platform's storage | GCS, Azure Blob |
| Payments | None · Stripe · Polar · RevenueCat (mobile subscriptions) | Paddle, Lemon Squeezy |

## Round 7 · Extras

| Question | Options | Also |
| --- | --- | --- |
| Which extras, select all that apply | Background jobs · Realtime updates · Push notifications (mobile) · AI features | Search, multiple languages, multi-tenant organizations, admin panel, feature flags |
| Track work in Jira and document it in Confluence? | Both, using an existing project and space (recommended) · Jira only · Confluence only · Neither | |
| What public copy does it need, select all that apply | Marketing or landing pages · Blog or articles · Store or product listings · None | Public documentation |
| Monitoring, select all that apply | Error tracking (Sentry) · Product analytics (PostHog) · Host's own logs · None yet | OpenTelemetry |

### Jira and Confluence URLs

For each tool chosen, look for its URL in the request, AGENTS.md, README.md, .scaffold.yaml and `docs/confluence.json`. If it is missing, ask for it before the summary, including with a preset or when the user says "set it up now". Never guess a URL.

| Question | Ask when | Options | Also |
| --- | --- | --- | --- |
| What is the Jira project URL? | Jira chosen, no URL found | Find it in my Atlassian account · Add it later | Paste a URL, such as `https://example.atlassian.net/jira/software/projects/KEY/boards/1` |
| What is the Confluence space URL? | Confluence chosen, no URL found | Find it in my Atlassian account · Add it later | Paste a URL, such as `https://example.atlassian.net/wiki/spaces/KEY/overview` |

Say in the question text that the user can paste the URL. Accept only `https://` URLs without credentials or tokens. Read the site and key from the URL and confirm them through the connection when it is available. "Find it" lists the projects or spaces the user can access and asks which to use. "Add it later" records `not set` and a blocker in ROADMAP.md. Save the answers as described in [project links](workflow.md#project-links).

### Follow-up

Always ask the Jira and Confluence question and the public copy question, including with a preset. For any public copy, follow [copy and content](content.md). If Jira is chosen, follow the Jira setup in [agent workflow](workflow.md). If Confluence is chosen, follow [Confluence and handoff](handoff.md). Read-only steps, such as checking the connection and listing projects, can happen before the summary.

## Defaults to state, not ask

For any project with a user interface, the impeccable, taste and unslop skills with Playwright before and after screenshots, as described in [agent workflow](workflow.md).

The checkpoint, `/pause` and `/handoff` rules and the merge policy in [Confluence and handoff](handoff.md), with or without Confluence.

The [stack skills](skills.md) that match the answers. Choose them without asking and list them in the summary, where the user can remove any.

Strict types, one lockfile, pnpm for JavaScript, Biome, Vitest, Playwright for web and Maestro for mobile, GitHub Actions, `.env.example` with runtime validation, and separate development, staging and production environments. For other languages use the standard toolchain, such as `go test` with golangci-lint or `cargo test` with clippy.

## Summary and approval

1. Check every answer against [stack rules](stacks.md). For each conflict, name it, propose the smallest swap and explain why in one line.
2. Show one table with Area, Choice, and Chosen or Assumed. Add the repository layout, paid services, the Jira project URL and key, the Confluence space URL, the merge policy, the design, stack and content skills with their sources, and the create and install commands to be run.
3. Ask: Approve · Change something · Start over.
4. After approval, complete the [agent workflow](workflow.md), [stack skills](skills.md) and any [content](content.md#setup) setup before the first implementation task. The create commands may need an empty folder, so run them before installing skills.
5. Then fill product gaps with [discovery](discovery.md) and record the result in PROJECT.md and ADR 0001. Never ask a settled question again. If the project has public copy, run the [content audit and strategy](content.md#audit-and-strategy) next, before planning its pages.
