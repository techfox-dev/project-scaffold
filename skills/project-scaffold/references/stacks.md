# Stack selection

## 2. Choose the stack

Pick one applicable value per decision. Do not install every alternative. Respect explicit choices. Check official documentation against the actual locked versions and target runtime. Record compatibility evidence and unresolved gaps. If a pairing fails, explain the smallest viable change and obtain a decision before switching.

### Web delivery

| Framework | Static export | Server-rendered (SSR) |
| --- | --- | --- |
| Next.js | Use App Router with `output: 'export'` and publish the generated `out/` directory by default. Enumerate dynamic paths with `generateStaticParams`. Use export-compatible image handling. Avoid request cookies on the server, Server Actions, ISR and request-dependent route handlers. | Deploy the server build to a compatible Node.js host or verified adapter. Identify routes needing request-time rendering and read sessions there. Authorize every action and handler independently. Test the actual hosting runtime. |
| TanStack Start (React) | Enable static prerendering for known URLs. Specify any routes the crawler misses. For client-only navigation choose SPA mode and configure a host fallback to its generated shell. Publish the verified client output only. Runtime server functions need a deployed server. | Use a supported server build and host adapter. Keep request-only data in server code, validate server function inputs and check authorization on every operation. Verify hydration and direct requests. |

- **Static** means the frontend works on a file host without a framework server. Public build-time data ships to everyone. Fetch private data after authentication through a protected API or supported client SDK with enforced access rules. Keep Better Auth handlers, secret-bearing calls, signed uploads, jobs and webhooks on a trusted service. Never package them into browser code. Configure callback URLs, cookie scope and allowed origins for the actual deployment.
- **Choose by URL needs.** Prerender public pages that need indexable HTML. A shell suits an authenticated dashboard. A Next.js export cannot generate arbitrary new detail paths on demand. Use an exported page with a query parameter, rebuild for known paths, or choose SSR. Exclude API routes and assets from SPA rewrites.
- **SSR** may still include public static pages. Document each route's rendering, cache key, lifetime and invalidation. Keep personalized responses out of shared caches. Avoid leaking server data through serialized props, loader output or error pages.
- **Proof** — Serve the production artifact, bypass the dev server and test direct links, reloads, unknown paths, assets, sign-in callbacks and sign-out. Inspect generated HTML, scripts and network calls for private data. For SSR, compare anonymous and two independent signed-in requests through the deployed cache. For static, confirm no request depends on an absent framework endpoint.

### UI and mobile

Select **Tailwind CSS + daisyUI** for themed component classes or **Tailwind CSS + shadcn/ui** for source components maintained in the project. Use the selected framework's installation guide. Verify CSS scanning, theme tokens, contrast, keyboard handling and production output. Keep HeroUI or another named option available under `custom`. Verify the exact package, platform support and licence before adopting a referenced kit such as BoardUI. Avoid mixing kits by default.

For iOS or Android, choose a native-compatible system. Share tokens, schemas and domain logic where practical. Web components require a separate native implementation. With Expo, use a development build when native dependencies require it. Test deep links, secure credential storage, denied permissions, backgrounding, push token changes and signed release builds on target devices. Keep haptics optional and respect reduced motion.

Use supplied references to establish visual direction. Create original assets or use licensed ones. Ask before paid generation or global tool installation. Optional design aids from the original workflow include Impeccable, UI UX Pro Max, No AI Design Slop and Animate Expo. Verify source, permissions and compatibility before enabling any. The project must build without agent-specific skills.

### Backend and identity profiles

Choose one row. The pairing is a starting point. For an override, verify SDK support, issuer and subject mapping, session renewal, revocation, client runtime and policy enforcement. Prove the integration before building screens around it.

| Profile ID | Data and identity | Implementation and first proof |
| --- | --- | --- |
| `convex-clerk` | Convex + Clerk | Configure the trusted issuer and token integration per environment. Check authenticated identity and membership in every public function accessing private data. Test live queries after logout and membership removal. |
| `firebase` | Cloud Firestore + Firebase Authentication | Version Firestore and Storage Rules and indexes. Test allowed and denied queries in emulators. Server SDKs bypass Firestore Rules, so restrict IAM and enforce authorization in server code. |
| `supabase` | Supabase Postgres + Supabase Auth | Version migrations and grants. Enable RLS on exposed tables. Test read and write policies, storage access and any Realtime channels with distinct users. Keep privileged keys server-only. |
| `postgres-better-auth` | PostgreSQL + Better Auth | Mount auth endpoints in a trusted runtime. Generate and review auth schema changes with the selected adapter. Use a restricted runtime role, parameterized queries and tenant checks. Test a clean migration and an upgrade. |
| `d1-better-auth` | Cloudflare D1 + Better Auth on Workers | Bind D1 separately per environment. Verify a supported SQLite adapter such as Drizzle with the pinned versions. Apply D1 migrations and test actual Worker compatibility, session writes and atomic operations. Do not assume PostgreSQL transaction behavior. |
| `amplify` | AWS Amplify Gen 2 + Cognito + Amplify Data | Define resources as code. Scope model, field, function and storage access. Test owner, group, guest and subscription behavior. Isolate sandbox and production permissions. |
| `appwrite` | Appwrite TablesDB + Account | Define table and row permissions, team membership and file permissions. Enable row security where needed. Broad table grants can expose rows. Test with ordinary client sessions, keeping API keys in trusted code. |
| `neon` | Neon Postgres + Better Auth by default | Choose self-hosted Better Auth or explicitly select managed Neon Auth after checking client support. Verify driver, pooling, migration connection and runtime. Restrict preview branches to sanitized data and isolate identity configuration. |

For each selected profile, name the service responsible for **files, live updates, jobs, email, backups and monitoring** where required. Identify unsupported capabilities and cost before adding services. For SQL backends choose polling, SSE, WebSockets or a managed channel only if needed. Define reconnect and missed-event recovery. Use TanStack Query when it adds value. Avoid two independent caches for the same live records.

Keep business rules independent of vendor-specific session and storage objects. Map verified provider identities to stable internal IDs. Use narrow functions for the operations the app actually needs. A later provider change requires a migration plan covering identity linking, data and file export, permission parity, session cutover, reconciliation and rollback. Never promise a live provider swap by changing one variable.

## Official references

Check these against the selected versions at project start.

- [Codex](https://developers.openai.com/codex/guides/agents-md/) · [Claude Code](https://code.claude.com/docs/en/memory) · [Grok Build](https://docs.grok.com/build/agents-window/rules) · [Antigravity](https://antigravity.google/docs/rules/) · [VS Code](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference) · [OpenCode](https://opencode.ai/docs/rules/)
- [Next.js export](https://nextjs.org/docs/app/guides/static-exports) · [TanStack Start prerendering](https://tanstack.com/start/latest/docs/framework/react/guide/static-prerendering) · [SPA mode](https://tanstack.com/start/latest/docs/framework/react/guide/spa-mode) · [daisyUI](https://daisyui.com/docs/install/) · [shadcn/ui](https://ui.shadcn.com/docs/installation)
- [Convex and Clerk](https://docs.convex.dev/auth/clerk) · [Firestore Rules](https://firebase.google.com/docs/firestore/security/rules-structure) · [Supabase RLS](https://supabase.com/docs/guides/database/postgres/row-level-security) · [Better Auth PostgreSQL](https://better-auth.com/docs/adapters/postgresql) · [D1](https://developers.cloudflare.com/d1/worker-api/d1-database/) · [Amplify Gen 2](https://docs.amplify.aws/react/build-a-backend/data/customize-authz/) · [Appwrite](https://appwrite.io/docs/products/databases/permissions) · [Neon Auth](https://neon.com/auth)
- [OWASP ASVS](https://asvs.owasp.org/) · [WCAG 2.2](https://www.w3.org/TR/WCAG22/)
