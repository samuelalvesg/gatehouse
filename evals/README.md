# Skill evaluation cases

Cases that check a skill changes what Claude does. They follow the Anthropic evaluation structure (`skills`, `query`, `files`, `expected_behavior`), grouped one file per skill with three scenarios each.

## How to run

1. Baseline: run each `query` with a fresh session and no skill loaded. Record what happened against each `expected_behavior` line.
2. With the skill: load the skill and run the same query again on the same model.
3. Repeat on every model the skill is used with: Haiku 5.5, Sonnet 5.5, Opus 5.5. Anthropic's guidance is that a skill that works on one model may need more detail on another.
4. Score each `expected_behavior` line as met or not met. A case passes when all lines are met.
5. Record the result in the table below. Do not edit a skill only because one run failed; repeat the run first.

## Results

| Skill | Scenarios | Model | Baseline | With skill | Date |
|---|---|---|---|---|---|
| ui-ux-pillars | 3 | all | NOT RUN | NOT RUN | — |
| a11y-audit | 3 | all | NOT RUN | NOT RUN | — |
| ux-copy-ptbr | 3 | all | NOT RUN | NOT RUN | — |
| verify-delivery | 3 | all | NOT RUN | NOT RUN | — |
| ux-desirability-utility | 3 | all | NOT RUN | NOT RUN | — |

Runs are `NOT RUN`. On 2026-11-30 the owner decided not to run them because of the cost; ask before running. The cases exist so that a change can be measured; they are not evidence that any skill works.

`scripts/docs/check_evals.py` checks that each file has the required keys, names existing skills, and holds at least three scenarios.
