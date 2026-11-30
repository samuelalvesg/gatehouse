---
name: test-strategy
description: Defines test coverage plans, the distribution of test levels (unit, integration, contract, end to end), edge cases and regression suites for new features and bug fixes. Use when planning tests for a feature or a bug fix.
---
# Testing Pyramid & Allocation
1. **Unit Tests (Fast, Isolated, Deterministic)**:
   - High volume (~70%). Cover pure business domain logic, calculation rules, edge cases, and state machines without I/O or network.
2. **Integration Tests (Subsystems & Real Dependencies)**:
   - Medium volume (~20%). Cover repository queries, database migrations, API routes, middleware, and serialized communication.
3. **Contract / E2E Tests (System Boundaries)**:
   - Focused volume (~10%). Cover critical user journeys, external webhook contracts, and end-to-end integration flows.

# Test Strategy Checklist
- Given/When/Then scenario coverage.
- Happy path, boundary values (empty, zero, max), negative/unauthorized paths.
- Concurrency and race conditions where state is shared.
- Idempotency of retries and network reconnects.
- Clear test names following standard convention: `UnitOfWork_StateUnderTest_ExpectedBehavior`.

# Output
Test plan with prioritized test cases, expected inputs/outputs, and target file locations.
