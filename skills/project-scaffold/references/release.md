# Release assessment

## 5. Production release checklist

For each applicable item, record **Pass**, **Fail**, **Blocked** or **N/A with reason**, plus environment, build identifier, evidence and owner. A scaffold is complete when its agreed phase passes. A production release requires evidence for all applicable gates. Leave unverified gates open.

### Security and privacy

- [ ] Document trusted boundaries, sensitive data and abuse cases. Deny by default. Check actor, tenant, resource and action on every protected read, write, export, subscription and file request. Test direct requests, guessed IDs, stale sessions and unauthorized field changes.
- [ ] Validate input shape, length and content at the boundary. Parameterize queries, encode output, sanitize rich content and restrict outbound fetch destinations. Limit request sizes, costly work and abusive traffic. Return safe errors with correlation IDs.
- [ ] Use TLS, secure session handling, strict callback allowlists and appropriate CSRF protections for cookie-authenticated mutations. Restrict cross-origin access. Set and test security headers including a suitable content security policy. Use supported OAuth flows with PKCE where appropriate. Protect privileged accounts with MFA.
- [ ] Separate development, staging and production credentials and data. Apply least privilege, rotate secrets and scan source, history in scope, artifacts and logs. Never log credentials, session tokens, personal message content or sensitive request bodies.
- [ ] Minimize collection. Define retention, deletion, export, consent and backup expiry. Review actual privacy notices, analytics, age restrictions and regional obligations before processing sensitive data.

### Data and reliability

- [ ] Enforce constraints, indexes, bounded pagination and concurrency behavior. Test migrations from empty and previous schemas. Use compatible staged changes for live clients. Document rollback or forward repair for irreversible changes.
- [ ] Set timeouts, bounded retries with backoff and idempotency for retried writes. Test partial failure, duplicate submissions and dependency outages. Monitor failed jobs and provide a safe replay procedure.
- [ ] For uploads, validate size and content, restrict access and scan risky files. For webhooks, verify signatures on the required payload, reject replays and reconcile duplicate or out-of-order events. For billing, enforce entitlements server-side and test cancellation, refunds and delayed events.
- [ ] Back up persistent data, files and essential configuration. Restore to an isolated target, verify record counts, permissions and file access, and compare measured recovery time and data loss with agreed targets.

### Quality, deployment and operations

- [ ] CI uses a clean locked install, linting, type checks, unit tests, integration tests against real policies or suitable emulators, end-to-end critical journeys and production builds. Review dependency, licence, secret and security scan results. Keep production credentials out of untrusted builds.
- [ ] Verify supported browsers and devices, accessibility, slow connections, error paths and performance under expected load. Measure agreed latency, throughput, bundle or startup budgets. Confirm static or SSR behavior using the delivery tests above.
- [ ] Configure structured redacted logs, error reporting, audit events for privileged changes, availability checks and alerts for failures, latency, quotas and cost. Trigger a test alert and verify the responsible person can follow the runbook.
- [ ] Record deployment order, environment settings, domain and TLS checks, migrations, smoke tests, rollback triggers and previous working artifact. Rehearse deployment and recovery in staging. For mobile, verify signing, store disclosures, older client compatibility and a staged rollout.
- [ ] Identify release owner, residual risks and go/no-go decision. After an authorized deployment, verify the main journey, inspect errors and metrics and roll back or repair if thresholds are breached. Record post-release results separately.

Use the gate numbers in the release template when available. For each area distinguish a failed control from absent evidence. Any applicable failure, blocker or unknown prevents a go recommendation. State what evidence would resolve each gap. Do not trigger alerts, run load tests, restore data or contact external services without specific authorization.
