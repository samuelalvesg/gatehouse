---
name: ui-handoff-spec
description: Generates UI/UX handoff specifications for frontend developers, mapping components, interaction states, responsive layouts, design tokens, content, error handling, and the usability and research checks that must pass before build. Use when a screen or flow is handed from design to development.
---

> Before acting, read `SPECIFICS.md` in this skill's folder if it exists. It holds this repository's exact paths, commands and rules. Start your answer with one line: `SPECIFICS: read` or `SPECIFICS: absent`.

# UI handoff spec

A handoff is not done until its checks are written and each has a status. Developers build from the spec; the checks decide whether the spec is ready.

## Procedure

When the design is missing, ask the user for it. Do not invent a mockup and present it as the design.

0. **Choose the layout pattern first.** Decide whether the screen is a list with detail (master-detail), a settings page, or a single form, using `ui-ux-pillars` §1. For a list with detail, write the pane behaviour per window class (compact route, expanded list plus detail, extra-large supporting pane) before listing any component. A handoff without this decision is incomplete.
1. **Map the components**: the layout widgets, the reusable components they use, and which of them already exist in the project (reuse before creating, `AGENTS.md`).
2. **Specify the tokens and theme** used by each component (see sections below). Name the token, not a literal value.
3. **Specify every state and edge case** for each interactive element and each screen.
4. **Write the real content** for every label, empty state and error, using `ux-copy-ptbr` for pt-BR text.
5. **Run the heuristic table** (below) on every screen in the flow.
6. **Run the accessibility checks** with `a11y-audit`, and the layout checks with `ui-ux-pillars`.
7. **Write the acceptance criteria** and the validation plan (below). Record each item as PASS, FAIL or NOT VERIFIED.

## Component hierarchy and tokens
- Layout widgets, atomic components and reusable UI elements, by name.
- Colours, type roles, spacing units, border radii: token names from the theme.

## States and edge cases
- For every interactive element: default, hover or focus, pressed, disabled, loading, error, empty.
- A disabled control states the reason in text.
- Per interactive element and state, one row, under this exact header: `| element | state | behaviour | token or widget | key | documented | switchable |`. (project rule)
- Edge cases: very long text, no data, offline, slow network, permission denied, right-to-left layout.

## Responsive behaviour
- The breakpoints where the layout changes, and what collapses, stacks or hides at each one.
- Overflow and text-wrap behaviour for each text element.
- Optional: max content width / measure (dp tier, or characters per line for prose screens).

## Motion
- Duration, easing, and the behaviour with reduced motion (a cut, not movement).

## Content specifications
- Real text for every label, empty state and error, with its length limit and the room it needs in each language.

## Heuristic table (Nielsen's 10, one row per screen)

| # | Question for this screen | Status |
|---|---|---|
| 1 | Is every waiting action shown with feedback? | PASS / FAIL / NOT VERIFIED |
| 2 | Does the copy use the user's words, not internal terms? | PASS / FAIL / NOT VERIFIED |
| 3 | Is there a visible Cancel, Back or Undo for each action? | PASS / FAIL / NOT VERIFIED |
| 4 | Does the screen match the pattern used elsewhere in the app? | PASS / FAIL / NOT VERIFIED |
| 5 | Are invalid inputs blocked, and destructive actions confirmed? | PASS / FAIL / NOT VERIFIED |
| 6 | Are options visible, without needing memory from another screen? | PASS / FAIL / NOT VERIFIED |
| 7 | Is there an expert path, without hiding the basic one? | PASS / FAIL / NOT VERIFIED |
| 8 | Does the screen show only what the task needs? | PASS / FAIL / NOT VERIFIED |
| 9 | Do errors say what happened and how to fix it? | PASS / FAIL / NOT VERIFIED |
| 10 | Is help reachable from the screen? | PASS / FAIL / NOT VERIFIED |

Any FAIL goes back to the designer before handoff.

## Example rows

<examples>
<example>
| 3 | Is there a visible Cancel, Back or Undo for each action? | FAIL: bulk delete has no Undo |
</example>
<example>
| 1 | Is every waiting action shown with feedback? | NOT VERIFIED: upload time not measured |
</example>
<example>
| 9 | Do errors say what happened and how to fix it? | PASS: widget test `form_error_test.dart` |
</example>
</examples>

The test name above is illustrative.

## Research and validation plan
- Name the task each screen supports and the user who does it (one sentence each). Link it to the item's problem statement.
- Test the flow with **five users per round**, using a clickable prototype or the running build. Fix what they stumble on, then run the next round with new users. Five users find many problems, not all of them; a single round is not proof that the flow is complete (Nielsen and Landauer, 1993; Faulkner, 2003).
- Test on the smallest target device, with a slow connection when the flow depends on the network.
- Record each finding as a backlog item, not in the chat (location and skill in SPECIFICS).

## Acceptance criteria
- Each screen has its heuristic table, its accessibility result and its layout result, all with a status.
- Each criterion is observable: a test, a measured value, or a named manual check.
- The handoff lists what is `NOT VERIFIED` and who verifies it.

## Output
A structured markdown spec with component names, token names, state tables, the heuristic table, the validation plan and the acceptance criteria.

## Related skills
`ui-ux-pillars` (layout, tokens, states, performance), `a11y-audit` (accessibility), `ux-copy-ptbr` (pt-BR text), `ux-desirability-utility` (utility and desirability before the spec).

## Screen checklist

- Use the app's tokens and theme, not loose values (`grep` the package theme first; do not create a parallel token).
- States: loading, empty, error, offline, no permission, partial or ok, disabled.
- Content: character limits, truncation, missing data, long pt-BR text, numbers, dates and time zone.
- Responsive: phone, tablet, desktop and web (`ui-ux-pillars` §1).
- Interaction: touch and click, focus and keyboard, gestures, shortcuts, feedback, animation that respects reduced motion.
- Data: which provider or endpoint feeds each state; offline and sync conflict.
- Permission: roles, using the glossary's terms. Accessibility goes to `a11y-audit`; text goes to `ux-copy-ptbr`.
- Reuse: which existing widgets the screen uses, separate from what is really new.
