---
name: auto-doc-updater
description: Keeps documentation alive by updating the owning document in the same change set as a code, contract or architecture change. Includes a file-to-owner-agent matrix. Use when a change alters behavior, API, schema, commands, versions or structure.
---

> Before acting, read `.claude/skills/auto-doc-updater/SPECIFICS.md` if it exists. It holds this repository's exact paths, commands and rules. Start your answer with one line: `SPECIFICS: read` or `SPECIFICS: absent`.
# Rule
Code/contract/architecture/command changed → the owning doc changes **in the same delivery** (same commit/PR, when the user asks for a commit). Stale doc = incomplete change. A fact lives in **one file**; others link to it (`AGENTS.md`).

# Steps
1. **Map**: what changed (`git diff --stat`) → which docs mention it: `grep -rn "<symbol|route|command|version>" docs README.md AGENTS.md CLAUDE.md`.
2. **Find the owner** in the matrix below; edit **only the owner**. Replace a duplicate in another `.md` with a link.
3. **Re-verify every claim** about code with `grep`/reading in this session. Unverified → `not verified`.
4. **Numbers**: derive counts, totals and versions from a script (`grep -c`, `wc`, build files), because typed numbers go stale. Prefer writing no number.
5. Affected diagram → skill `diagram-generator`.
6. **Gates** (compare with baseline; old failures do not count): run the project's documentation checks (freshness, links, paths, generated files) and their tests. A check that cannot run is `not verified`.
7. Finished work item → update its status in the item's own file (it stays where it is). Regenerate generated reports with their script.
8. Report (`evidence-report`): docs touched, what stayed `not verified`.

# Owner matrix (single source; only the owner edits, others ask via handoff)
| Document | Owner agent | Trigger |
|---|---|---|
| Architecture docs, ADRs, README (structure) | `@architect` | decision, boundary or new module |
| Dependency diagrams after refactor | `@refactoring-architect` | refactor that moves/merges modules |
| Requirements, `## Spec` of items, glossary | `@spec-analyst` | new requirement/term |
| API catalog (runtime OpenAPI is authoritative) | backend dev (delta: `@architect`) | route, DTO, event |
| Frontend docs, package READMEs | frontend dev | screen, package, state |
| Rust/native crate docs | rust dev | crate, protocol, on-disk format |
| Runbook, DB schema, migration/performance guides | `@sre-database` | migration, index, telemetry, rollback |
| Security findings, `SECURITY.md` | `@secops-engineer` | new/closed finding, dependency |
| Testing guide, integration-test doc, BDD scenarios | `@qa-engineer` | new convention/suite |
| Development guide | whoever changed command/env/version | build, env var, SDK |
| Generated reports | **the generator script** | source change |
| `.claude/SESSION_HANDOFF.md` | active agent | interruption/completion |

# Keep each change small
- Edit the passages the change affects, so the diff stays reviewable.
- Run the path checker after moving a doc or an item.
- Re-check a sentence before copying it from another `.md`.
- Describe the current behaviour; history belongs in `git blame`.
- Extend an existing doc before creating one.


## Additional guidance kept from the promoted version

2. **Find the owner** in the matrix below; edit **only the owner**. Duplicate in another `.md` → replace with a link.
4. **Numbers**: never type counts/totals/versions; derive them from a script (`grep -c`, `wc`, build files). Prefer writing no number.
6. **Gates** (compare with baseline; old failures do not count): project doc checks (`<doc freshness / link / path checkers>`) and their tests.
7. Finished backlog item → update `Status` in the item's own file (do not move it). Generated reports are never edited by hand.
| Generated backlog/done reports | **nobody by hand** | — |
# Do not
Rewrite a whole doc "in passing" · move a doc/item without running the path checker · copy a sentence from another `.md` without re-checking · history comments in docs ("it used to be…") · create a new doc when an existing one serves (reuse).
