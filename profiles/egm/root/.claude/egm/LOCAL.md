<!-- check-doc-paths: ignore-file -->
# EGM in gatehouse repositories: local rules

Every EGM skill, reviewer persona and Claude adapter in this repository points here first. Where this file and an EGM file disagree, this file wins. It changes how EGM is used, never what a reviewer may do: reviewers stay read-only, and the session's own permission rules and the repository's `AGENTS.md` still apply.

Owner decision: "trazer o modelo inteiro, mas customizar para tratar as divergencias dos nossos" (2026-12-31, Symmetris D-38). Upstream and every mechanical change: [PROVENANCE.md](PROVENANCE.md).

## 1. Decisions delegated to the implementing agent

The implementation-readiness standard says a plan leaves zero design choices to the implementer. In these repositories local agents decide pending questions themselves, from standards and literature, and a hard question becomes technical debt (owner rule, 2026-12-24). Both hold with this rule:

- A plan may have a section named `Delegated decisions`. Each entry has: the question; the allowed options or bounds; the sources to consult (standard, ADR, literature, existing code); the tie-break rule; and the fallback (the default to ship, recorded as technical debt in the backlog with the reason).
- A decision listed there with all five fields passes the zero-decision rule. A design choice left to the implementer that is not listed, or is listed without the five fields, is a finding, as the standard says.
- Never delegated: a public contract (API, proto, file format, schema), a security boundary, licences, money, user data that cannot be migrated back, and anything the owner reserved. These stay owner questions in the plan.
- `egm-implementation-readiness` and `egm-codebase-details` check this section like any other part of the plan.

## 2. Which skill, and what it costs

A run costs subagent tokens; having EGM installed costs nothing. Measured on 2026-12-31: one drift reviewer over two or three planning documents read 217k to 243k tokens in 6 to 8 minutes.

| Situation | Use | Notes |
|---|---|---|
| Bug fix, refactor, spec edit, change of up to two production files | `egm-lite` | default for small work |
| Plan that local agents will follow (a round's goal), ADR, cross-repository contract | `egm-review`, preset 0 or 1 | the only default use of the full review |
| Before changing a plan or writing a round's goal | `egm-drift-report` on the plan's folder | see section 4 |
| Idea not yet a plan | `egm-brainstorm`, then `egm-draft` | run in the session, no reviewer subagents |
| Review findings to settle | `egm-resolve` | in the session |
| Contract README of a package | `egm-bootstrap` | only for packages designed for reuse (reuse level generic or domain, Symmetris D-35), one package at a time, when the owner asks; never the whole repository |

- In `egm-review` Stage 7 and Stage 9, run `egm-style` only when the document will be read outside the team (a release note, a customer page). Run `egm-structural` only for a document that follows a template. Run `egm-inventive-catalyst` only when the owner asks or the plan names a contradiction it cannot resolve.
- `egm-lite` step 3 (Test Verification & Self-Repair) runs no tests here: the affected tests go to `VERIFY` as `NOT RUN: gate runs at L2` (rule `gate-cadence`).
- One re-audit per stage, as upstream. Residual findings become accepted trade-offs in the review report.
- Structure comes from the dependency map, not from READMEs: where the repository has the generated graph report (skill `graph-mapping`), give each Goldfish reviewer the report sections for the packages the document touches as review context, instead of asking it to read the code in full. Reviewers still confirm each claim in the code.
- A round's goal passes `egm-review` Stage 9 (implementation readiness) before local agents start on it.
- The round report records, for each EGM run, the skill, the model and the subagent tokens, so these rules can be tuned with real numbers.

## 3. Models

- Reviewers use `model: inherit`. A local session that runs Sonnet or Haiku may run `egm-lite`, `egm-drift-report`, `egm-brainstorm`, `egm-draft` and `egm-resolve`.
- The full `egm-review` of a round's goal or an ADR needs Opus. A local session without Opus does not run it with a smaller model and call it a Goldfish review: it records the request in the repository's queue of reviews for the cloud Opus session (in Symmetris, the W1 §6 rule) and goes on with the work that does not depend on it.

## 4. Drift across repositories

- Plans live in one repository and the code in others (Symmetris `docs/backlog/industrial-iot/` describes `vauedge` and `Symmetris-frontend`). `egm-drift-report` takes the document folder and a list of code roots, one per repository, and each finding names the repository and the commit it was read at.
- Besides the four upstream categories, report STALE-OPEN (the document says open or to do, the code already does it), STALE-DONE (the document says done, the code does not) and BROKEN REF (a cited file, ADR, section, branch or commit does not exist).
- Sibling repositories that the plan names, cloned in the same session, count as approved review context: they need no question under the linked-files rule of `egm-review`.
- Contract READMEs written by `egm-bootstrap` are documents too: the drift report checks them against their package.
- Output: one report per document group in a dated folder next to the documents (`<area>/drift-docs-x-codigo-<yyyy-mm-dd>/`), with a README of the findings that change the next step and the tasks they create. Each drifted document gets one dated update line at its top; its text is not rewritten. Example: Symmetris `docs/backlog/industrial-iot/drift-docs-x-codigo-2026-12-31/`.

## 5. Where documents and reports go

- New design documents go where the repository already keeps plans: `docs/backlog/<area>/<slug>-<yyyy-mm-dd>.md`, and decisions in `docs/ADR/`. Do not create `docs/designs/` unless the repository has it.
- Stage reports (`zoom_out_report.md` and the others) are scratch: write them under `.egm/<document-stem>/` at the repository root and do not commit them. Commit only the consolidated report, as `<document-stem>.review-<yyyy-mm-dd>.md` next to the reviewed document. For `egm-lite`, put the findings in the pull request body.
- Reports are written in the language of the reviewed document. Code, identifiers, configuration keys and commit messages stay in English, as the repository rules say.

## 6. Unattended rounds

- A local agent working through a round's goal runs `egm-review` in `uninterrupted` mode (preset 1): no gates, one consolidated report.
- `egm-resolve` there applies `PROPOSE FIX` items that do not touch the never-delegated list of section 1. `CONTEST`, `ESCALATE` and anything on that list go to the round report as questions for the owner, and the work that does not depend on them goes on.
- Interactive sessions keep the upstream gates, one question per turn.

## 7. Place in the gatehouse team

- The Elephant is the agent that owns the document: `spec-analyst` for requirements, `architect` for design and plans. Goldfish reviewers review documents; code still goes through `reviewer` and `verify-delivery`. An EGM review never replaces tests.
- The handoff and the backlog item stay the only shared state between agents; a Goldfish reviewer reads only what it is given and never edits.
- The existing skills are the domain checklists; EGM adds the process (a fresh, read-only reviewer per lens, the stages, the readiness standard, drift). Do not add EGM personas for a domain. This applies to `egm-review` and `egm-review-loop`.
- `GoldfishContext` is one list that goes to every reviewer, so checklists do not go there. The Elephant adds one line to the task of the named reviewer only: `Checklists: <absolute paths of the SKILL.md files>`. When it dispatches through `egm-synthesizer`, it tells the synthesizer which reviewer gets which line. The reviewer applies the checklist inside its own lens, stays read-only, and cites the skill and the section heading or item id a finding comes from.
- At most three skills per reviewer. When more rows match, take first the rows on section 1's never-delegated list (contracts, security boundary, stored data), then the table order. Add a skill's own reference files only for the document's target platforms. Three checklists cost about 3k to 10k tokens for one reviewer, under 5% of a reviewer run (section 2).
- In preset 3 (Stage 9 only), the rows for `egm-design` go to `egm-implementation-readiness`.

  | The document touches | Skills given to the reviewer | Reviewer |
  |---|---|---|
  | sign-in, tokens, roles, CORS, secrets, network exposure | `threat-modeling`; `flutter-security` in Flutter apps; `multi-tenant-isolation` where there are tenants | `egm-design` |
  | public API, proto, file formats, tool contracts | `api-change-review`, `tool-contract-design` | `egm-design` |
  | database schema, migrations, stored data | `data-consistency-review`; `ef-core-migration-safety` in .NET projects | `egm-design` |
  | Rust async, signals, shutdown, retries | `rust-async-safety`, `resilience-patterns` | `egm-design` |
  | Rust FFI, wasm, Flutter bridges, several platforms | `rust-ffi-faces`, `platform-compat` | `egm-design` |
  | events, MQTT, real-time hubs | `transactional-outbox-messaging`, `resilience-patterns` | `egm-design` |
  | field devices, PLC, tags, alarms | `iot-automation-design` | `egm-design` |
  | P&ID, drawing sheets, symbols, tags, I/O points | `isa-5-1-instrument-tags`, `iec-81346-tagging`, `iec-61082-diagrams`; by topic swap in `io-point-model`, `iec-60617-symbols` or `sheet-review` (three at most); only where the `industrial-engineering` layer is installed | `egm-design` |
  | live dashboards, meters, HMI screens | `flutter-live-data-rendering` | `egm-design` |
  | existing screens and forms | `a11y-audit`, `ui-ux-pillars` | `egm-design` |
  | new screens | `ui-handoff-spec`, `a11y-audit` | `egm-design` |
  | user text | `ux-copy-ptbr`, `localization-check` | `egm-design` |
  | offline use and sync | `offline-first-local-sync` | `egm-design` |
  | logs, metrics, traces | `telemetry-tracing` | `egm-design` |
  | performance budgets | `performance-profiling` | `egm-design` |
  | reuse of packages, copies with provenance | `reuse-before-create` | `egm-codebase-details` |
  | Dockerfiles, CI, deploy, rollout | `infra-config-review`, `release-safety-review` | `egm-implementation-readiness` |
  | the test plan | `test-strategy`; `fault-injection-testing` for gateways and sync | `egm-implementation-readiness` |

- Skills that read code or run tools (`web-app-security-audit`, `owasp-sanitizer`, `cargo audit` and the like) are not given to document reviewers: `reviewer` runs them on the code.
- Where an EGM persona and an existing skill cover the same ground, one of them owns it:
  - Code facts: every reviewer still gets the graph-report sections (section 2); `egm-codebase-details` confirms the claims in the code and does not regenerate the graph.
  - Prose: `egm-style` runs only as section 2 says. `humanizer` is a writing skill, never given to a reviewer; authors run it on README, release notes and messages.
  - Readiness: `egm-implementation-readiness` owns the zero-decision rule; `openspec-validation` and `backlog-check` check format only and run as usual.
  - Code review: `reviewer` and `verify-delivery`, as above, with their own security and domain checks.
- The round report lists, for each EGM run, the checklists each reviewer got, next to the tokens of section 2.
- Do not edit the vendored EGM files by hand. Change this file (`scripts/egm/LOCAL.md` in gatehouse) or `scripts/egm/sync_egm.py`, then run the script. To move to a new upstream tag, run it with that tag, read the upstream changes, and adjust this file in the same pull request.
