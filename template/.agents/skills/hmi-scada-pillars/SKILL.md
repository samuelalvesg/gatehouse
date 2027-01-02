---
name: hmi-scada-pillars
description: Review checklist for industrial HMI and supervisory screens (mimics, alarm lists, trends, operator confirmations, consoles in Flutter, web, egui or terminal), grounded in public material on ISA-101, ISA-18.2 / IEC 62682 / EEMUA 191, ISO 11064, OPC UA quality codes, Endsley situation awareness, WCAG 2.2 and the NIST/IEC 62443 family. Use when reviewing or designing an HMI, mimic, alarm list, trend, supervisory console or operator confirmation in any renderer. General UI/UX goes to `ui-ux-pillars`; this skill adds what an operator screen needs on top.
---

> Before acting, read `SPECIFICS.md` in this skill's folder if it exists. It holds this repository's exact paths, commands and rules. Start your answer with one line: `SPECIFICS: read` or `SPECIFICS: absent`.

# HMI / SCADA pillars (core)

Check each pillar and cite file:line or screenshot. Claim a contrast, size or rate only after measuring it; what was judged by reading alone is `NOT VERIFIED`. Wording rule: say "aligned with" a standard, never "compliant with" or "certified". Most standards here are paywalled; each reference file says what was really read.

Overlap, so nothing is repeated here: general layout, navigation, states and Nielsen heuristics are in `ui-ux-pillars`; WCAG detail in `a11y-audit`; Flutter tokens in `flutter-design-system`; data path, quality and safe commands in `iot-automation-design`; diagrams of the system in `diagram-generator`. For a standards-conformance claim about the OT system use `ot-standards-check`.

## Evidence levels
- **A**: standard text read in the session: public (WCAG 2.2, OPC UA Part 4 StatusCode). Each A rule is in `references/evidence-ledger.md` with clause and source of reading.
- **B**: public guidance or secondary summary, including any summary of a paywalled clause (vendor white papers, ISA/ASM articles, Wikipedia-grade summaries).
- **C**: engineering judgement; no source. A C rule is a finding of at most medium priority unless the owner adopted it.
Never write a clause number that was not confirmed: write `clause not confirmed`.

## Pillars (one reference file each, load the ones in scope)
1. Philosophy and hierarchy: `references/isa-101-hmi.md`
2. Alarms: `references/alarm-management.md`
3. Ergonomics and colour conventions: `references/ergonomics-colour-conventions.md`
4. Symbols and mimic: `references/symbols-pid-mimic.md`
5. Situational awareness, trends, quality, units, time: `references/situational-awareness-trends-quality.md`
6. Operator interaction safety: `references/operator-interaction-safety.md`
7. Accessibility for control rooms: `references/accessibility-control-rooms.md`
8. Cross-renderer fidelity: `references/cross-renderer-fidelity.md`
9. Visual system (colour, space, shape, type, surface, image, border, motion, tokens): `references/visual-system.md`
10. Equipment state tables (valve with two triangles, control valve, pump/motor, tank, instrument value, line, alarm marker) and the per-screen review checklist: `references/equipment-state-tables.md`

Evidence upgrade table (rule, evidence, clause, source of reading): `references/evidence-ledger.md`.

## Procedure
1. **Scope:** screen, display level (1 to 4), renderer(s), operating mode (normal, abnormal, alarm flood, offline, stale), who reads it (operator, supervisor, remote or mobile).
2. **Questions:** when a user is available, ask one question per flow before showing findings (which task, which console, how long the operator looks at it). Offer "No problem" and "Not used recently". For each reported problem ask width (how many operators) and severity.
3. **Run pillars 1 to 10** on that scope. Skip one only with a written reason. Pillar 9 goes property by property with its table; pillar 10 runs its checklist on every symbol.
4. **Test the abnormal path first.** Review every screen in six states: normal, alarm, stale, bad quality, no data, disabled. A screen that only looks right in normal is a failed review.
5. **Record each finding:** file:line or screenshot id, rule id (for example `AL-4`), evidence level, severity.
6. **Colour test with the real users** (ISA-101.01 5.2.1.2, level B: summary): colours must be distinguishable by the actual operators, including colour-deficient ones and older eyes; a simulation only screens. Record the trial or mark it `NOT VERIFIED`.
7. **Mark the rest** `NOT VERIFIED` (screen-reader behaviour, real monitor contrast, operator trial).

## Severity scale
| Level | Meaning |
|---|---|
| 4 critical | An operator can act on a false, hidden or stale value, or a confirmation can be given by accident |
| 3 blocks | Task cannot be done, or an alarm cannot be seen or acknowledged |
| 2 slows | Extra steps, hunting, misreading likely |
| 1 annoys | Inconsistency, polish |

## Output
Findings by severity (4 to 1), each with location, rule id, evidence A/B/C, status (`PASS`, `FAIL`, `NOT VERIFIED`) and the smallest fix. End with a table of pillars: checked, skipped (reason), not verified. Keep it under 40 lines.

## Hard rules (always checked, any renderer)
- Colour is never the only carrier of state (WCAG 1.4.1, A; ISA-101.01 5.2.1.2, B). Every abnormal state has a shape, word or marker.
- Alarm colours (red, amber, magenta) are reserved for alarm, transit/caution and bad quality; no decorative use, no "red = closed" (5.2.1.2, B). No gradient on a static element (B).
- A stale, uncertain, bad or missing value never looks like a good one, and never renders as `0`.
- A control that changes the process shows the value before and after, has no default-yes, and expires.
- An alarm needs an action, a priority and a way to see its state; nothing flashes more than three times per second (WCAG 2.3.1, A).
- The same state uses the same colour, marker and word on every screen and renderer.
