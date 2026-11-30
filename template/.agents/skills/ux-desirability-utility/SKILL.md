---
name: ux-desirability-utility
description: Checks whether a feature is useful (it solves a real need) and desirable (it creates a positive emotional response and expresses the product's identity), before and after design. Use when a new feature, screen or brand change is proposed, or before a spec is written.
---

# Utility and desirability

Two questions come before any visual work: does the product solve a real need (utility), and does the experience make people want to use it (desirability). Aesthetics never replace the task: a desirable screen that hides the task fails heuristic 8 in `ui-ux-pillars`.

## Literature

- **Utility and desirability** are two facets of the User Experience Honeycomb (Morville, 2004). The others are usable, findable, accessible, credible and valuable. Source: [Semantic Studios summary](https://semanticstudios.com/user_experience_design/); Morville's own site was not checked.
- **Emotional design** (Norman, *Emotional Design*, 2004): three levels: visceral (first impression of looks), behavioural (use feels good), reflective (the meaning the product has for the person). Attractive things can work better, but only if they also work. Source: [Wikipedia summary](https://en.wikipedia.org/wiki/Emotional_design).
- **Reaction cards**: a list of words (for example, "useful", "confusing", "trustworthy") that people pick after using a product, to measure reaction. Benedek and Miner (2002), Microsoft Product Reaction Cards. Not checked in this session.

## Procedure

1. **Write the need** in one sentence: who, which task, which problem, and what the person does today without the feature.
2. **Check utility**: can the people who have the problem name the task the feature supports? If not, validate with five users before design (see `ui-handoff-spec`, research plan).
3. **Check the value**: what does the person gain, and what does it cost in time, data or attention? Record the trade-off.
4. **Check desirability** on the screen:
   - Visceral: does the first screen look coherent with the brand tokens? (`ui-ux-pillars` §2)
   - Behavioural: does the main action feel responsive? Does a success confirmation or a small, meaningful motion reward the action? (`ui-ux-pillars` §4 and §6; reduced motion turns it into a cut)
   - Reflective: does the wording match the product's voice? (`ux-copy-ptbr`)
5. **Check the limit**: remove any decoration that competes with the primary action (heuristic 8).
6. **Validate**: after the feature is built, run one round with five users and the reaction cards. Record the words they choose and the task they completed.

## Rules

- Mark desirability `NOT VERIFIED` until users have reacted to the feature, so a designer's opinion is not reported as a result.
- Name the need before building. When it cannot be named, ask the owner, so the feature is built against a real problem.
- A brand or visual change is checked against the same task flows, with the same heuristic table as any other screen.

## Output

| Facet | Question | Evidence | Status |
|---|---|---|---|
| Utility | Need named, task supported | The need sentence and the users who confirmed it | PASS / FAIL / NOT VERIFIED |
| Value | Gain versus cost recorded | The trade-off in one line | PASS / FAIL / NOT VERIFIED |
| Desirability | Visceral, behavioural, reflective checked | File:line and reaction-card result | PASS / FAIL / NOT VERIFIED |
| Limit | Decoration does not compete with the task | Screen reviewed | PASS / FAIL / NOT VERIFIED |

Findings go to the backlog item (`backlog-items`). Connect this skill to `spec-analyst` for the problem statement and to `bdd-spec-writer` for the scenarios that prove utility.
