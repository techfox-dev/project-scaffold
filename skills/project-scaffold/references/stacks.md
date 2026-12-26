# Stack rules

Respect explicit choices. Check official documentation for the versions being installed. If a pairing fails, name the smallest change and get a decision before switching.

## Presets

| Preset | Stack | Best for |
| --- | --- | --- |
| `cloudflare` (default) | TanStack Start, Tailwind CSS, shadcn/ui, Drizzle, D1, Better Auth, R2, Cloudflare Email Service, Workers | Most web apps at low running cost |
| `postgres-saas` | Next.js, Tailwind CSS, shadcn/ui, Drizzle, Neon Postgres, Better Auth, R2, Resend, Stripe, Vercel | SaaS with relational data |
| `realtime` | TanStack Start, Tailwind CSS, HeroUI, Convex, Clerk, Resend, Vercel | Chat, collaboration, live dashboards |
| `container` | React + Vite, Tailwind CSS, shadcn/ui, Go with chi, REST and OpenAPI, sqlc, PostgreSQL, Redis, Clerk, Docker | Portable hosting on AWS, Google Cloud, Azure, DigitalOcean or Vultr |

For mobile, add Expo with HeroUI Native to any preset. For SwiftUI or Kotlin, swap Better Auth for Clerk and follow [native apps](native.md). For a mobile-only or backend-only project, drop the web rows.

## Compatibility

| Choice | Rule |
| --- | --- |
| Cloudflare D1 | Use from Workers through a binding. On any other host choose Turso, SQLite or PostgreSQL. |
| PostgreSQL, MySQL or MariaDB from Workers | Connect through Hyperdrive. |
| SQLite file | Needs one server with a persistent disk. Use D1 or Turso on serverless hosts. |
| Workers languages | TypeScript, JavaScript, Python and Rust. Run Go, Java, C# or C in Cloudflare Containers, which needs the Workers Paid plan, or on another host. |
| Bun | A runtime for containers and servers. Workers has its own runtime, so there Bun is only the package manager. |
| Next.js on Cloudflare | Cloudflare recommends vinext, which is in beta. Run `npx vinext check` first. Prefer TanStack Start for a new Cloudflare app. |
| shadcn/ui, HeroUI | React only. In Astro they need the React integration. HeroUI needs React 19 and Tailwind CSS v4. |
| daisyUI | CSS classes, works with any web framework, not with native apps. |
| Tailwind on React Native | Uniwind supports Tailwind CSS v4 and ships with HeroUI Native. Stable NativeWind uses Tailwind CSS v3. |
| Drizzle, Kysely | TypeScript only. Both work with D1. Drizzle has no MariaDB dialect of its own, so test its MySQL dialect against MariaDB. |
| Prisma 8 | Generally available for PostgreSQL. MySQL, MariaDB, SQLite and MongoDB are Early Access. |
| TypeORM | Use on Node.js servers. Avoid on Workers and D1. |
| Better Auth | Needs a TypeScript server. With a Go, Rust or Java API, use Clerk or another OIDC provider and verify JWTs, or run Better Auth as its own service. |
| tRPC | TypeScript clients only. Use REST or GraphQL with Swift, Kotlin or public consumers. |
| GraphQL | Use GraphQL Yoga with Pothos, gqlgen for Go, async-graphql for Rust, Spring for GraphQL for Java. Limit query depth and cost. Prefer REST unless clients need flexible queries. |
| Cloudflare Email Service | Sending is in beta. Reaching unverified recipients needs the Workers Paid plan. Works outside Workers through REST or SMTP. |
| SMTP from Workers | Port 25 is blocked. |
| Amazon SES | New accounts start in a sandbox. Request production access early. |
| Convex, Firebase | They replace the database, ORM and most of the API. Do not add a second database by default. |
| Docker | Skip for Workers and Vercel. Otherwise use a multi-stage build, non-root user, health check and pinned base image. Use Compose for local Postgres and Redis. |

## Hosting

| Provider | App | Database | Files |
| --- | --- | --- | --- |
| Cloudflare | Workers, Containers | D1, or external through Hyperdrive | R2 |
| AWS | ECS Fargate, Lambda | RDS, Aurora | S3 |
| Google Cloud | Cloud Run | Cloud SQL | Cloud Storage |
| Azure | Container Apps | Azure Database for PostgreSQL or MySQL | Blob Storage |
| DigitalOcean | App Platform, Droplets | Managed Databases | Spaces |
| Vultr | Compute, Kubernetes Engine | Managed Databases | Object Storage |
| Vercel | Functions | Neon or other marketplace database | Blob |

## Repository layout

**Monorepo**: pnpm workspaces with Turborepo for JavaScript apps. Create only the folders in use.

```text
apps/web  apps/mobile  apps/ios  apps/android
services/api
packages/contracts  packages/ui  packages/config
infra
```

Swift, Gradle, Go, Rust and Java projects keep their own build tools and lockfiles in the same repository. `packages/contracts` holds the OpenAPI or GraphQL schema that generates every client. Filter CI by path.

**Separate repositories**: the API repository owns the schema and publishes versioned releases. Client repositories pin a version. Each repository gets its own AGENTS.md, README and CI.

## Create commands

Run only after approval, in the approved directory. Check current flags with `--help`.

| Stack | Command |
| --- | --- |
| TanStack Start | `npx @tanstack/cli@latest create` |
| Next.js | `npx create-next-app@latest`, or `npx create-vinext-app@latest` for Cloudflare |
| Astro | `npm create astro@latest` |
| React + Vite | `npm create vite@latest` |
| App with shadcn/ui included | `npx shadcn@latest init -t next`, or `vite`, `start`, `react-router`, `astro` |
| Expo | `npx create-expo-app@latest`, or `npx create-heroui-native-app@latest` with HeroUI Native |
| Worker API | `cf init`. Use `cf` for new Cloudflare projects and keep Wrangler where a project already uses it. |
| Go, Rust | `go mod init`, `cargo new` |
| Java | Spring Initializr or `quarkus create app` |
| iOS, Android | See [native apps](native.md) |

## Web delivery

| Framework | Static export | Server-rendered (SSR) |
| --- | --- | --- |
| Next.js | Use App Router with `output: 'export'` and publish the generated `out/` directory by default. Enumerate dynamic paths with `generateStaticParams`. Use export-compatible image handling. Avoid request cookies on the server, Server Actions, ISR and request-dependent route handlers. | Deploy the server build to a compatible Node.js host or verified adapter. Identify routes needing request-time rendering and read sessions there. Authorize every action and handler independently. Test the actual hosting runtime. |
| TanStack Start (React) | Enable static prerendering for known URLs. Specify any routes the crawler misses. For client-only navigation choose SPA mode and configure a host fallback to its generated shell. Publish the verified client output only. Runtime server functions need a deployed server. | Use a supported server build and host adapter. Keep request-only data in server code, validate server function inputs and check authorization on every operation. Verify hydration and direct requests. |

- **Static** means the frontend works on a file host without a framework server. Public build-time data ships to everyone. Fetch private data after authentication through a protected API or supported client SDK with enforced access rules. Keep Better Auth handlers, secret-bearing calls, signed uploads, jobs and webhooks on a trusted service. Never package them into browser code. Configure callback URLs, cookie scope and allowed origins for the actual deployment.
- **Choose by URL needs.** Prerender public pages that need indexable HTML. A shell suits an authenticated dashboard. A Next.js export cannot generate arbitrary new detail paths on demand. Use an exported page with a query parameter, rebuild for known paths, or choose SSR. Exclude API routes and assets from SPA rewrites.
- **SSR** may still include public static pages. Document each route's rendering, cache key, lifetime and invalidation. Keep personalized responses out of shared caches. Avoid leaking server data through serialized props, loader output or error pages.
- **Proof** — Serve the production artifact, bypass the dev server and test direct links, reloads, unknown paths, assets, sign-in callbacks and sign-out. Inspect generated HTML, scripts and network calls for private data. For SSR, compare anonymous and two independent signed-in requests through the deployed cache. For static, confirm no request depends on an absent framework endpoint.

## Interface

Verify CSS scanning, theme tokens, contrast, keyboard handling and production output. Avoid mixing component kits. Check the licence of any referenced kit.

Share tokens, schemas and domain logic between web and mobile, not web components. With Expo, use a development build when native dependencies require it. Test deep links, secure credential storage, denied permissions, backgrounding, push token changes and signed release builds on target devices. Respect reduced motion.

Create original assets or use licensed ones. Ask before paid generation or global tool installation. The project must build without agent-specific skills.

## Backend and identity profiles

Use the row matching the wizard answers. The pairing is a starting point. For an override, verify SDK support, issuer and subject mapping, session renewal, revocation, client runtime and policy enforcement. Prove the integration before building screens around it.

| Profile ID | Data and identity | Implementation and first proof |
| --- | --- | --- |
| `convex-clerk` | Convex + Clerk | Configure the trusted issuer and token integration per environment. Check authenticated identity and membership in every public function accessing private data. Test live queries after logout and membership removal. |
| `firebase` | Cloud Firestore + Firebase Authentication | Version Firestore and Storage Rules and indexes. Test allowed and denied queries in emulators. Server SDKs bypass Firestore Rules, so restrict IAM and enforce authorization in server code. |
| `supabase` | Supabase Postgres + Supabase Auth | Version migrations and grants. Enable RLS on exposed tables. Test read and write policies, storage access and any Realtime channels with distinct users. Keep privileged keys server-only. |
| `postgres-better-auth` | PostgreSQL + Better Auth | Mount auth endpoints in a trusted runtime. Generate and review auth schema changes with the selected adapter. Use a restricted runtime role, parameterized queries and tenant checks. Test a clean migration and an upgrade. |
| `d1-better-auth` | Cloudflare D1 + Better Auth on Workers | Bind D1 separately per environment. Use Drizzle or the built-in Kysely adapter. Apply D1 migrations and test actual Worker compatibility, session writes and atomic operations. Do not assume PostgreSQL transaction behavior. |
| `amplify` | AWS Amplify Gen 2 + Cognito + Amplify Data | Define resources as code. Scope model, field, function and storage access. Test owner, group, guest and subscription behavior. Isolate sandbox and production permissions. |
| `appwrite` | Appwrite TablesDB + Account | Define table and row permissions, team membership and file permissions. Enable row security where needed. Broad table grants can expose rows. Test with ordinary client sessions, keeping API keys in trusted code. |
| `own-api` | Go, Rust, Java or other API + OIDC provider | Verify token signature, issuer, audience and expiry in middleware. Map the subject to an internal user ID. Test expired, wrong-audience and other-tenant tokens. |
| `neon` | Neon Postgres + Better Auth by default | Choose self-hosted Better Auth or explicitly select managed Neon Auth after checking client support. Verify driver, pooling, migration connection and runtime. Restrict preview branches to sanitized data and isolate identity configuration. |

For each selected profile, name the service responsible for **files, live updates, jobs, email, backups and monitoring** where required. Identify unsupported capabilities and cost before adding services. For SQL backends choose polling, SSE, WebSockets or a managed channel only if needed. Define reconnect and missed-event recovery. Use TanStack Query when it adds value. Avoid two independent caches for the same live records.

Keep business rules independent of vendor-specific session and storage objects. Map verified provider identities to stable internal IDs. Use narrow functions for the operations the app actually needs. A later provider change requires a migration plan covering identity linking, data and file export, permission parity, session cutover, reconciliation and rollback. Never promise a live provider swap by changing one variable.

## Official references

Check these against the selected versions at project start.

- [Codex](https://developers.openai.com/codex/guides/agents-md/) · [Claude Code](https://code.claude.com/docs/en/memory) · [Grok Build](https://docs.grok.com/build/agents-window/rules) · [Antigravity](https://antigravity.google/docs/rules/) · [VS Code](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference) · [OpenCode](https://opencode.ai/docs/rules/)
- [Wrangler to cf](https://developers.cloudflare.com/cf/wrangler/) · [Next.js on Workers](https://developers.cloudflare.com/workers/framework-guides/web-apps/nextjs/) · [Hyperdrive](https://developers.cloudflare.com/hyperdrive/) · [Containers](https://developers.cloudflare.com/containers/) · [Email Service](https://developers.cloudflare.com/email-service/)
- [HeroUI](https://heroui.com/docs/react/getting-started) · [HeroUI Native](https://heroui.com/docs/native/getting-started) · [Uniwind](https://docs.uniwind.dev/) · [Drizzle](https://orm.drizzle.team/docs/overview) · [Prisma databases](https://www.prisma.io/docs/orm/reference/supported-databases) · [Expo](https://docs.expo.dev/get-started/create-a-project/)
- [Next.js export](https://nextjs.org/docs/app/guides/static-exports) · [TanStack Start prerendering](https://tanstack.com/start/latest/docs/framework/react/guide/static-prerendering) · [SPA mode](https://tanstack.com/start/latest/docs/framework/react/guide/spa-mode) · [daisyUI](https://daisyui.com/docs/install/) · [shadcn/ui](https://ui.shadcn.com/docs/installation)
- [Convex and Clerk](https://docs.convex.dev/auth/clerk) · [Firestore Rules](https://firebase.google.com/docs/firestore/security/rules-structure) · [Supabase RLS](https://supabase.com/docs/guides/database/postgres/row-level-security) · [Better Auth PostgreSQL](https://better-auth.com/docs/adapters/postgresql) · [D1](https://developers.cloudflare.com/d1/worker-api/d1-database/) · [Amplify Gen 2](https://docs.amplify.aws/react/build-a-backend/data/customize-authz/) · [Appwrite](https://appwrite.io/docs/products/databases/permissions) · [Neon Auth](https://neon.com/auth)
- [OWASP ASVS](https://asvs.owasp.org/) · [WCAG 2.2](https://www.w3.org/TR/WCAG22/)
