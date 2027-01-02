---
name: verify-delivery
description: Runs this repository's delivery gate (build, lint, tests, migration checks) and reports PASS, FAIL or NOT RUN per command. Use once per integration (L2) on the merged integration branch, before a PR is marked ready (L3), and when someone asks whether it is green. Never per task, per handoff or per review.
---

> Before acting, read `SPECIFICS.md` in this skill's folder if it exists. It holds this repository's exact paths, commands and rules. Start your answer with one line: `SPECIFICS: read` or `SPECIFICS: absent`.

# Verify delivery

## Procedure

1. **Detect capability.** Run `command -v <tool>` for each tool the stack needs. A missing tool is `NOT RUN: <tool> missing` for every command that needs it.
2. **List the gate.** Use the commands of the CI workflow, in CI order. If the repository has no CI, the gate is `NOT VERIFIED` until the owner names the commands.
3. **Run each command once.** Record PASS, FAIL (with the count) or NOT RUN (with the reason).
4. **Fix only what failed.** Re-run the failing command after each fix. Run the full gate once at the end of the integration (see Gate levels), not after every edit.
5. **Report** with the block below.

## Rules

- Report `NOT RUN: <reason>` for a missing tool or a command that did not run, so a skipped check is never read as a pass.
- Fix the code, or report the failing test. Changing a test is a stated decision with a reason, because a weakened test hides the defect it was written to catch.
- A test runner that skips tests silently (database, container, device) is FAIL until the skip count is zero or each skip has a stated reason.
- Keep only failures, totals and skip lines in the report; drop green logs.

## Gate levels (implement first, one gate per integration)

Internal adaptation (P235); no source defines it for LLM agents. Not enforced by a hook.

- **Developer agents:** implement, write the tests the change needs, and commit on the task branch. They run no tests, analyzers or check scripts; their handoff carries a `VERIFY` block with each command `NOT RUN: gate runs at L2`, and a bug fix names its regression test.
- **L2, once per integration (the main session or the QA agent, never a developer agent):** parallel agents work in separate worktrees, each on its own branch. Merge the branches one at a time into one integration branch, re-sync the rest after each merge, then run the full gate of every touched repo once, including the migration check when a migration was added. Tasks that touch the same files stay sequential; batches of 2 to 4 branches.
- **L3, before a PR is marked ready (reviewer and main session):** the L2 result on the final head SHA, plus review. If the only commits after L2 are fixes of failed steps, rerun those steps; if anything else was pushed after L2, run L2 again. A draft push needs no gate when drafts run no CI.
- **Red L2:** stop merging. Rerun the failing test 2 or 3 times; a result that changes with no code change is flaky (skill `test-reliability`), never fixed by weakening. Otherwise find the branch the failing test touches (`git diff --stat`, test-to-file mapping), or bisect by merge order. The owning agent fixes it, or the merge is reverted; then rerun only the failing step, and a final L2 only when the fix touched files outside it.
- **Before each run:** say its level (L2, L3 or a rerun of a failed step) and why. Rule `gate-cadence` is the always-loaded summary of this section.
- **Never skipped or deferred (all at L2):** (1) a regression test is shown failing before the fix (on the base without it) and passing after, at least once; (2) security tasks run their own tests; (3) a migration: the migration check plus a database test with at least one pre-existing row; (4) a single-agent, single-file task still goes through L2 before its PR is marked ready; (5) no agent weakens, skips or deletes a test, and a skipped database test is FAIL.

## Commands by stack (copy the ones that apply into the repository's gate, then delete this list)

- .NET: start Docker; `dotnet test <path>/Tests.csproj`; require `Skipped: 0`.
- Flutter / melos: `melos bootstrap`; run the code generator (build_runner) when generated sources changed; `flutter analyze` and `flutter test` in each touched package, with the package list derived from the diff. An IDE or MCP analyzer does not replace a real `flutter analyze` and `flutter test` run.
  - A platform-only import, a plugin, the entrypoint or a bootstrap file in the diff: run the static import check and the web build of skill `platform-compat` (section 5), with one result per target.
- Rust: `cargo fmt --all --check`; `cargo clippy --workspace --all-targets --locked -- -D warnings`; `cargo test --workspace --locked`.
- Node: `npm ci`; `npm run lint`; `npm test`.

## PR in a set: merge order and blockers

A PR that is stacked, changes a contract another repository consumes, is deployed together with another PR, or must merge in a given order carries a `## Merge order and blockers` section in its body: the order (PRs before and after, repository and number), what blocks the merge, what blocks the deploy (configuration by name, never a value; migrations; PRs deployed together), post-merge duties, and what was NOT RUN. Before such a PR leaves draft, check the section: a set PR without it, or with a section that contradicts the current state (a cleared blocker still listed, a PR missing from the order), is FAIL. The repository's PR procedure and the command that updates a PR body are in SPECIFICS.

## Report (same block in the PR body and in `SESSION_HANDOFF.md`)

```
VERIFY: <repo> @ <short sha>
<command> → PASS | FAIL (<n>) | NOT RUN: <reason>
SUITE: total / passed / failed / skipped
MERGE ORDER: present | missing (FAIL) | n/a (single PR)
```
