---
name: verify-delivery
description: Runs this repository's delivery gate (build, lint, tests, migration checks) and reports PASS, FAIL or NOT RUN per command. Use before handing off to @qa-engineer or @reviewer, before marking a PR ready, and whenever someone asks whether it is green.
---

> Before acting, read `SPECIFICS.md` in this skill's folder if it exists. It holds this repository's exact paths, commands and rules. Start your answer with one line: `SPECIFICS: read` or `SPECIFICS: absent`.

# Verify delivery

## Procedure

1. **Detect capability.** Run `command -v <tool>` for each tool the stack needs. A missing tool is `NOT RUN: <tool> missing` for every command that needs it.
2. **List the gate.** Use the commands of the CI workflow, in CI order. If the repository has no CI, the gate is `NOT VERIFIED` until the owner names the commands.
3. **Run each command once.** Record PASS, FAIL (with the count) or NOT RUN (with the reason).
4. **Fix only what failed.** Re-run the failing command after each fix. Run the full gate again at the end.
5. **Report** with the block below.

## Rules

- Report `NOT RUN: <reason>` for a missing tool or a command that did not run, so a skipped check is never read as a pass.
- Fix the code, or report the failing test. Changing a test is a stated decision with a reason, because a weakened test hides the defect it was written to catch.
- A test runner that skips tests silently (database, container, device) is FAIL until the skip count is zero or each skip has a stated reason.
- Keep only failures, totals and skip lines in the report; drop green logs.

## Commands by stack (copy the ones that apply into the repository's gate, then delete this list)

- .NET: start Docker; `dotnet test <path>/Tests.csproj`; require `Skipped: 0`.
- Flutter / melos: `melos bootstrap`; run the code generator (build_runner) when generated sources changed; `flutter analyze` and `flutter test` in each touched package, with the package list derived from the diff. An IDE or MCP analyzer does not replace a real `flutter analyze` and `flutter test` run.
- Rust: `cargo fmt --all --check`; `cargo clippy --workspace --all-targets --locked -- -D warnings`; `cargo test --workspace --locked`.
- Node: `npm ci`; `npm run lint`; `npm test`.

## Report (same block in the PR body and in `SESSION_HANDOFF.md`)

```
VERIFY: <repo> @ <short sha>
<command> → PASS | FAIL (<n>) | NOT RUN: <reason>
SUITE: total / passed / failed / skipped
```
