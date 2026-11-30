---
name: bdd-spec-writer
description: Writes executable BDD scenarios (Given/When/Then) with clear acceptance criteria and edge cases. Use before implementing new features or behavior changes.
---

# BDD spec writer

Scenarios state what the system must do, in the domain's terms. They are the input for the tests that `qa-engineer` writes.

## Procedure

1. **Read the requirement** (the backlog item or the request). Name the actor and the business rule in one sentence. If you cannot, ask for the rule before writing.
2. **Write the happy path first**: one scenario for the main behaviour.
3. **Add one scenario per rule**, plus the boundary values (minimum, maximum, just outside), invalid inputs and the error state for each rule.
4. **Check each scenario**: it tests one behaviour, it does not depend on another scenario's data, and running it twice gives the same result.
5. **Append** the scenarios under `## Spec` in the backlog item. Run `openspec-validation` on the item when the repository has it.

## Rules

- Write in English (Given/When/Then). Use the domain's terms, not the UI's labels, unless the label is the rule.
- Describe intent and outcome, not clicks or implementation details.
- A scenario with no `Then` that can fail is not a scenario. Remove it or make the outcome observable.
- Ask a question when the requirement does not state a behaviour, so no scenario tests an assumption.

## Structure

```gherkin
Feature: <feature name>

  Scenario: <happy path>
    Given <precondition>
    When <action>
    Then <observable outcome>

  Scenario: <boundary or error>
    Given <context>
    When <invalid action or unexpected condition>
    Then <graceful failure or error response>
```

## Output

Scenarios appended under `## Spec`, with the ids the `qa-engineer` hands back as `SCENARIOS:` in the handoff.
