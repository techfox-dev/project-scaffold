# Implementation

## 4. Implement in verifiable phases

Use this prompt after authorizing implementation.

> Implement the approved roadmap task I specify. Read the repository instructions and summarize its acceptance criteria. Make the smallest complete change, run relevant checks, update the project records and show the evidence. If a dependency is blocked, continue independent work and identify the precise remaining blocker. Do not claim unrun checks passed.

Load the [stack skills](skills.md) and others listed in AGENTS.md that apply to the task. For each task, follow the Jira rules in the project's AGENTS.md: ticket first, then implementation, tests, ticket documentation and only then the done status. For each phase with UI work, run the [UI phase loop](workflow.md#ui-phase-loop) before marking it complete. Finish every phase with the Checkpoint in AGENTS.md, described in [Confluence and handoff](handoff.md). For copy or content, use the [content phase loop](content.md#content-phase-loop).

1. **Foundation** — Inspect the workspace and Git status. Pin compatible runtimes and dependencies, commit one lockfile per package ecosystem, enable strict type checking where available, formatting, linting and tests. Add ignored local secrets, a placeholder-only environment example and runtime configuration validation. Use the approved create commands from [stack rules](stacks.md). Build a minimal screen or service endpoint per app and run a clean production build in CI.
2. **First complete workflow** — Implement one real path through UI or API, authorization, persistence and readback. Include schema migrations or provider rules, synthetic fixtures, validation, errors and a denied operation. For a public site, verify publication and a working public journey without adding unnecessary accounts.
3. **Identity and onboarding, if needed** — Test signup, verification, sign-in, cancellation, recovery, expiry, revocation, logout and account deletion. Support only approved methods. Resume interrupted onboarding safely. A role picker records intent. Grant elevated privileges only through trusted provisioning, verified invitations or authorized approval. Scope invitations to tenant and role, expire them and prevent replay. Test every role independently.
4. **Remaining features** — Implement one journey at a time. Include loading, empty, partial, error, retry and success states. Preserve form input, associate errors with fields and focus the first invalid field or summary. Use toasts for noncritical feedback. Test responsive layouts, keyboard, screen reader announcements, contrast, zoom and reduced motion. Aim for WCAG 2.2 AA on web.
5. **Release rehearsal** — Complete the [release checklist](release.md) on a production-like build with isolated data. Record outstanding work honestly. Review the diff and hand off to the release owner.

### Optional example · two-device collaboration test

For a messaging or scheduling app, use separate sessions for an administrator and a member plus an outsider account. Seed two organizations. Define the sync target before testing.

- The administrator posts an announcement with media, creates an event and shares a progress update. The member sees only linked profiles and permitted content without refreshing. Measure latency against the target.
- Exchange direct and group messages. Distinguish local pending, server acceptance, recipient delivery and read receipts. Disconnect, retry, reconnect and verify ordering, deduplication and missed updates. Check event times across time zones and daylight saving changes.
- Submit a report and restrict it to the approved reviewers. Test blocking, reporting, attachment access and revoked membership. The outsider must receive no private rows, files, notifications or live events. Repeat through the API independently of the UI.
