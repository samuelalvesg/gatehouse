# Skills by signal

Read this file to choose the narrowest skill for a task. Load one to three skills per pass; add another only when its signal is present.

| Signal in the task | Skills to load | Add when |
|---|---|---|
| Web app, API routes, auth, uploads, client bundle | `web-app-security-audit` | a login or hashing path is involved: also check its G4–G9 items |
| Login, passwords, sessions, client IP | `web-app-security-audit` | a shared proxy or edge sits in front: check G8 |
| Threat model, new trust boundary, new privileged role | `threat-modeling` | a new third-party data flow |
| Writes from several steps, retries, webhooks, money, quotas, cache | `data-consistency-review` | the change touches a cache (C12–C13) |
| Public or cross-team API, event or webhook schema changes | `api-change-review` | the change also touches the release (`release-safety-review`) |
| Migration, feature flag, rollout, rollback, backup | `release-safety-review` | the release changes data (R1–R3) |
| EF Core migration file, or a model change that generates one | `ef-core-migration-safety` | the release as a whole is at risk: `release-safety-review` |
| Dockerfile, Compose, Kubernetes, Terraform, CI pipeline | `infra-config-review` | a secret is passed to the build |
| A feature slice to audit end to end, or a defect that may live between layers | `vertical-slice-review` | the review needs a security pass (`owasp-sanitizer`) or a test audit (`test-mutation-audit`) |
| Any test that sends traffic to a running system | `authorized-testing` | always, with `scripts/security/scope_check.py` first |
| Backlog item creation, status change, done report | `backlog-items`, `backlog-check` | a triage question: `backlog-triage` |
| Tests, flaky behaviour, coverage | `test-strategy`, `test-mutation-audit` | |
| Bug with unknown cause | `root-cause-debug` | |
| Feature or screen before design, or a brand change | `ux-desirability-utility`, `flutter-design-system`, frontend-design (external plugin, not in this template) | a flow handoff: `ui-handoff-spec`, `a11y-audit`; review the built screen with `ui-ux-pillars` |
| Architecture decision | `adr-writer` | |
| Flutter/Dart client: plugin, `dart:io`, `dart:ffi`, web API, entrypoint or bootstrap, or a feature that differs by platform | `platform-compat` | a test plan for the stub and the web build: `test-strategy` |
| A Rust library crate, or a public function of one, called from an app or another language | `rust-ffi-faces` | the code is async, networked or `unsafe`: `rust-async-safety` |
| A Flutter screen that redraws from live data many times a second (meters, waveforms, playheads, live charts), or one that uses too much CPU or memory | `flutter-live-data-rendering` | a budget and a profiler run are needed: `performance-profiling` |
| Keyboard shortcuts in a Flutter app | `flutter-keyboard-shortcuts`, `a11y-audit` | a shortcut collides with a browser or OS key |
| A shared skill to copy or compare in a repository | `shared-skill-sync` | a drift report is needed |
| A plan, design or ADR that other agents will follow, or one to review before they start (Elephant-Goldfish Model; read `.agents/egm/LOCAL.md` first) | `egm-review` for a round's goal or an ADR, `egm-lite` for a small change | the idea is not a plan yet: `egm-brainstorm`, `egm-draft`; findings to settle: `egm-resolve`; a custom set of reviewers: `egm-review-loop` |
| Before changing a plan, or a plan that may be behind the code | `egm-drift-report` | a reusable package needs its contract README: `egm-bootstrap`, only when the owner asks |
| A change to code that other code depends on | `graph-mapping` (the output block goes in the pull request body, see `.claude/rules/dependency-map.md`) | |

Before publishing or merging a change to agent instructions, run `python3 scripts/security/scan_skill_injection.py`. Every line it reports needs a reading, not an automatic removal.
