---
name: db-integration-tests
description: "Chooses and writes backend tests: pure unit tests with mocks, controller contract tests, and database integration tests against a real database container, with a rule that skipped database tests fail the gate. Use when writing a test for a service, controller, repository or migration."
metadata:
  triggers:
    files:
      - '**/*Tests/**/*.cs'
      - '**/test/**/*.py'
    keywords:
      - integration test
      - Testcontainers
      - Skipped
      - regression
---

> Before acting, read `SPECIFICS.md` in this skill's folder if it exists. It holds this repository's exact paths, commands and rules. Start your answer with one line: `SPECIFICS: read` or `SPECIFICS: absent`.

# Database Integration Tests

## Choose the test type

| Behavior under test | Test type |
|---|---|
| Pure logic: validation, calculation, formatting | Unit test with mocked dependencies, no database |
| Controller routing and HTTP contract | Controller test with mocked services |
| Persisted rules, constraints, migrations, JSON columns, tenant isolation, concurrency | Integration test against a real database container |

## Rules

1. **Unit tests run without a database.** A test that needs a constraint or a query is an integration test.
2. **Integration tests reset their own data** before each test, so order does not matter.
3. **Skipped integration tests fail the gate.** If the container runtime is missing, the run must report the skip count, and a non-zero count is not a pass.
4. **Every change brings both levels** for its logic and its persisted path. A bug fix also brings a regression test that fails before the fix.
5. **Migrations are tested against existing rows.** An empty table hides a missing default on a non-nullable column.
6. **Raw SQL bypasses the ORM's query filters and tracking.** Cover each raw query with an integration test that checks soft-delete and tenant filters by hand.
7. **Fix the code when a test fails.** Never skip, delete or loosen an assertion to get green, because that hides the defect.

## Shape of an integration test

```text
class <Rule>Tests (async setup and teardown)
  setup: clear the tables this class uses        # clean state before each test
  test <Method>_<Scenario>_<ExpectedBehavior>:    # marked with the attribute that skips without a container
    arrange: insert the rows the rule needs, through the real schema
    act: call the service
    assert: check the persisted result, not only the return value
```

The repository's attribute, base class, complete model test and run command are in SPECIFICS.

## Related Topics

- Test strategy by layer: `test-strategy`.
- Migration review: `ef-core-migration-safety`.
- Tenant isolation tests: `multi-tenant-isolation`.
