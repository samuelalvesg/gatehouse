---
name: test-mutation-audit
description: Evaluates test suite quality by introducing artificial faults (mutations) and checking that the tests fail. Use when judging whether a test suite really detects defects.
---
# Mutation Types
1. **Conditional Mutations**: Invert comparison operators (`>` to `<=`, `==` to `!=`).
2. **Boundary Mutations**: Offset loop boundaries and thresholds (`< n` to `<= n`, `offset + 1`).
3. **Return Value Mutations**: Replace return values with default/null/empty collections.
4. **Statement Removal**: Comment out key side effects or cache updates to ensure tests verify state changes.

# Audit Workflow
1. Identify high-risk or core business logic files. Start from a clean working tree (`git status`), or mutate in a separate worktree, so uncommitted work is safe.
2. Introduce one mutation at a time (manual or via tooling if present in repo).
3. Execute relevant test suites, then restore the original code before the next mutation.
4. If tests pass despite the mutation, the mutation **survived**:
   - Flag as inadequate test assertion or missing scenario.
5. If tests fail, the mutation was **killed** (effective test).

# Finish
Check that `git diff` shows no mutation left in the code, and say so in the report.

# Output (<= 25 lines)
`# | mutated location | mutation applied | test result (killed/survived) | required test coverage improvement`
