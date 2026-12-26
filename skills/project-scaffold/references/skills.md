# Stack skills

Pick skills that match the approved stack from [wshobson/agents](https://github.com/wshobson/agents) (W) and [ECC](https://github.com/affaan-m/ECC) (E). Both are MIT licensed. These add to the design skills in [agent workflow](workflow.md#ui-setup) and the writing skills in [copy and content](content.md#setup).

## Choose

| When the project uses | W | E |
| --- | --- | --- |
| Any web interface | `responsive-design` `wcag-audit-patterns` | |
| Its own component library or several themes | `design-system-patterns` | |
| Tailwind CSS v4 | `tailwind-design-system` | |
| React | | `react-patterns` `react-testing` |
| Next.js | `nextjs-app-router-patterns` | `nextjs-turbopack` |
| Nuxt | | `nuxt4-patterns` |
| Expo or React Native | `react-native-design` | `react-native-patterns` |
| Native iOS | `mobile-ios-design` | `swiftui-patterns` `swift-concurrency-6-2` |
| Native Android | `mobile-android-design` | `kotlin-coroutines-flows` |
| Flutter | | `dart-flutter-patterns` |
| Fastify or Express | `nodejs-backend-patterns` | |
| NestJS | | `nestjs-patterns` |
| Go | | `golang-patterns` `golang-testing` |
| Rust | | `rust-patterns` `rust-testing` |
| Spring Boot | | `springboot-patterns` `springboot-security` `springboot-tdd` |
| Quarkus | | `quarkus-patterns` `quarkus-security` `quarkus-tdd` |
| Python with FastAPI | | `fastapi-patterns` `python-testing` |
| C# (.NET) | `dotnet-backend-patterns` | |
| Laravel | | `laravel-patterns` `laravel-security` |
| Ruby on Rails | | `rails-patterns` `rails-security` |
| C++ | | `cpp-coding-standards` |
| PostgreSQL | `postgresql-table-design` | |
| MySQL or MariaDB | | `mysql-patterns` |
| SQL schema migrations | | `database-migrations` |
| Redis or Valkey | | `redis-patterns` |
| REST with OpenAPI | `openapi-spec-generation` | |
| Clients and API built separately | | `contract-first` |
| Sign-in, private data or payments | | `security-review` |
| Stripe | `stripe-integration` | |
| Personal data of people in the EU | `gdpr-data-handling` | |
| AI features | `llm-evaluation`, and `rag-implementation` for search over documents | |
| Several languages | | `i18n-sync` |
| Docker | | `docker-patterns` |
| Turborepo | `turborepo-caching` | |
| GitHub Actions | `github-actions-templates` | |

- Take only rows that match an approved choice. Every installed skill adds to each session's context, so aim for ten or fewer from this table. Drop the ones furthest from the first roadmap phases and add them when their phase starts.
- In adopt, match the stack found in the repository. Skip a skill if the project already has one for the same job.
- For anything without a row, such as TanStack Start, Convex, Drizzle, Prisma 8 or Cloudflare, use the official documentation. Propose another source only after reading its skill, and get approval for it.

## Install

List the chosen skills and both sources in the wizard summary or adoption map. After approval, name each skill explicitly. This example suits Next.js with Tailwind CSS and PostgreSQL.

```sh
npx skills add wshobson/agents --skill responsive-design wcag-audit-patterns tailwind-design-system nextjs-app-router-patterns postgresql-table-design -p -y -a claude-code codex
npx skills add affaan-m/ECC --skill react-patterns react-testing nextjs-turbopack database-migrations security-review -p -y -a claude-code codex
```

Never use `--all`, `--skill '*'` or either project's own installer or plugin. They add hundreds of skills, and ECC's also adds hooks, rules and commands that can override the project's instructions. Follow the commit rules in [agent workflow](workflow.md#ui-setup).

Read each installed SKILL.md before relying on it. Then list the skills in the Skills section of AGENTS.md, one line each with when to use it.

## Precedence

Follow the user's request, then AGENTS.md and approved decisions, then the official documentation for the installed versions, then skills. Skill examples can be out of date, so check versions, API names and action versions before copying them. A skill never changes the approved stack.

For visual style, impeccable, taste and the approved DESIGN.md win. Use the design rows above for responsive layout, accessibility, token structure and platform conventions. Their sample fonts, colors and gradients are placeholders.
