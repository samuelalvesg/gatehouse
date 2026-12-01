---
name: a11y-audit
description: Accessibility audit (WCAG 2.2 AA) for Flutter and Web screens. Use before delivering new screens or during UI reviews.
---

> Before acting, read `SPECIFICS.md` in this skill's folder if it exists. It holds this repository's exact paths, commands and rules. Start your answer with one line: `SPECIFICS: read` or `SPECIFICS: absent`.

# Accessibility audit

Verify each criterion against the official WCAG 2.2 text (W3C Recommendation, 5 October 2023) before quoting it in a report.

## Criteria

| Criterion | Requirement (level AA unless marked A) |
|---|---|
| 1.4.3 Contrast (minimum) | Text ≥ 4.5:1; large text ≥ 3:1 |
| 1.4.11 Non-text contrast | Controls, focus rings and meaningful graphics ≥ 3:1 |
| 1.4.1 Use of colour | Information is not conveyed by colour alone |
| 1.4.10 Reflow | Content works at 320 CSS px width (200% zoom) without horizontal scrolling |
| 2.1.1 Keyboard | Every function is operable by keyboard |
| 2.4.3 Focus order | Focus order follows the meaning and operability |
| 2.4.7 Focus visible | A visible focus indicator |
| 2.4.11 Focus not obscured (minimum) | A focused control is not fully hidden by sticky or overlay content |
| 2.5.7 Dragging movements | Any drag action has a single-pointer alternative |
| 2.5.8 Target size (minimum) | Targets ≥ 24 × 24 CSS px, or with enough spacing |
| 2.3.1 Three flashes | Nothing flashes more than three times per second (level A) |
| 3.3.1 Error identification (A) | Errors are described in text |
| 3.3.7 Redundant entry (A) | Information already given in the same process is not asked again, unless essential |
| 3.3.8 Accessible authentication (minimum) | Login does not depend on a cognitive test without an alternative |
| 4.1.2 Name, role, value | Every control has an accessible name, role and state |

Platform targets are stricter and are not WCAG AA: 48 dp (Android, Material) and 44 pt (iOS, Human Interface Guidelines). 2.5.5 (44 px) is AAA.

## Flutter

- Use `Semantics(label:, button:, ...)` where the widget is not natively semantic; add `selected:` and `expanded:` where they apply, and a `liveRegion` for errors (WCAG 4.1.2; L193, NOT VERIFIED). Use `ExcludeSemantics` only for decorative elements.
- Tests: `await expectLater(tester, meetsGuideline(androidTapTargetGuideline))`, `iOSTapTargetGuideline`, `labeledTapTargetGuideline`, `textContrastGuideline`.
- Motion: check `MediaQuery.disableAnimationsOf(context)`.
- Test recipes (read from project test code, not run here): `TextScaler.linear(2)` for the 200% check; `tester.ensureSemantics()` with `matchesSemantics(isLiveRegion: true)` or `isSemantics(selected:, expanded:)`; `tester.sendKeyEvent` for keyboard. Project rule; NOT VERIFIED until run.
- Screen readers (TalkBack, VoiceOver): read the screen once on a device. Automated checks catch only part of the issues; anything not read on a device is `NOT VERIFIED`.

## Procedure

1. Check contrast with a tool and by eye.
2. Walk the screen with the keyboard only, including focus order and focus visibility. Check that shortcut modifiers do not collide with browser or OS keys, that shortcuts can be switched off, and that they still fire when nothing has focus (needs a focus-scope anchor). Project rule; NOT VERIFIED.
3. Read the screen with a screen reader once.
4. Check zoom at 200% and at 320 CSS px width.
5. Check drag actions and redundant entry in each multi-step flow.
6. Report each failure with the criterion, the element and the fix.

## Common issues
- Images without text alternatives; icon buttons without a name; low contrast on text and on focus rings; forms without labels or error text; focus lost after a dialog closes; a sticky header hiding the focused field.

## Output (at most 20 lines)

`# | issue | criterion | severity (critical, major, minor) | remediation`. Anything not tested with a screen reader is marked `NOT VERIFIED`.

<examples>
<example>
| 1 | Password field has no label | 4.1.2 | critical | Give the field a visible label that is also its accessible name |
</example>
<example>
| 2 | Error shown only as a red border | 1.4.1, 3.3.1 (A) | major | Add error text below the field and announce it |
</example>
<example>
| 3 | Sticky bar fully hides the focused field | 2.4.11 | major | Scroll the field into view or reserve space for the bar |
</example>
<example>
| 4 | Swipe is the only way to delete; screen reader NOT VERIFIED | 2.5.7 | major | Add a delete button with the same action |
</example>
</examples>

## Priority

Order findings by who they block: anything that stops a keyboard or screen-reader user from finishing a task comes first.


## Additional guidance kept from the promoted version

# Criteria (verify against official WCAG text when reporting)
- Contrast: text >= 4.5:1 (large >= 3:1); component/graphics >= 3:1 (1.4.3, 1.4.11).
- Keyboard: fully operable, logical focus order, visible focus indicator, no focus traps (2.1.1, 2.4.3, 2.4.7).
- Touch target: 2.5.8 (AA, WCAG 2.2) requires >= 24x24 px; platform guidelines recommend 48 dp (Android) / 44 pt (iOS). 2.5.5 (44 px) is AAA level, not AA.
- Names/roles: every control must have an accessible label (4.1.2); error described in text, not color alone (3.3.1, 1.4.1).
- Zoom/font 200%: layout does not break; no truncated text.
- Motion: respect "reduce motion" preferences.
# Flutter
- Use `Semantics(label:, button:, ...)` where the widget is not natively semantic; use `ExcludeSemantics` only for decorative elements.
- Test with screen readers (TalkBack / VoiceOver) whenever possible; automated checks catch only a subset of issues.
# Output (<= 20 lines)
`# | issue | criterion | severity (critical/major/minor) | remediation`. For untested items in screen readers: note "not verified".
# Additional guidance
- Touch target: WCAG 2.5.8 (AA, 2.2) asks ≥ 24×24 px; the practical platform reference is **48 dp (Android) / 44 pt (iOS)**. 2.5.5 (44 px) is level **AAA**, not AA.
- Motion: the project already uses `prefersReducedMotion`; respect it.
- Flutter tests: `await expectLater(tester, meetsGuideline(androidTapTargetGuideline))`, `iOSTapTargetGuideline`, `labeledTapTargetGuideline`, `textContrastGuideline`; verify with TalkBack/VoiceOver when possible; items not tested on a screen reader: "not verified".
