---
name: flutter-design-system
description: "Enforces Flutter design-system rules: ThemeData and ColorScheme token inheritance, responsive widget architecture, motion with reduced-motion support, and accessible semantics. Use when building or styling Flutter widgets, screens, and design tokens."
---

# Flutter design system

## Rules

1. **Theme first.** Resolve colours, text styles and spacing through `Theme.of(context)`, so a theme change reaches every widget:
   - Colours: `colorScheme.<token>` (for example `primary`, `surfaceContainer`, `onSurface`).
   - Type: `textTheme.<style>` (for example `titleMedium`, `bodySmall`).
   - Brand tokens that the scheme does not cover: a `ThemeExtension<T>`.
2. **Spacing grid.** Use 4/8 constants (for example `AppSpacing.xs = 4`, `sm = 8`, `md = 16`, `lg = 24`, `xl = 32`) with `Gap` or `SizedBox` in place of arbitrary padding.
3. **Responsive, mobile first.** Build the single-column phone layout first. Pick wider layouts from the width the widget receives (`LayoutBuilder`, or `MediaQuery.sizeOf(context)` with a breakpoint helper), using the pane pattern in `ui-ux-pillars` §1 (list-detail, supporting pane). Keep one widget tree across breakpoints: show or hide parts instead of swapping `Row` and `Column` branches, so state survives a resize. Avoid overflow with `Flexible`, `Expanded` or a scroll view. From 600 dp, cap fields, buttons, dialogs, sheets, search, menus and snackbars with the table "Maximum widths on wide windows" in `ui-ux-pillars` §1.
4. **Motion.** Prefer `AnimatedContainer`, `AnimatedSwitcher` and `FadeTransition`. Read `MediaQuery.disableAnimationsOf(context)`; when it is true, replace movement with a cut (`Duration.zero`).
5. **Semantics.** Keep the platform minimum target: 48 dp on Android, 44 pt on iOS (platform guidelines, stricter than WCAG 2.2 AA's 24 px). Label custom interactive widgets with `Semantics(label:, button: true)`.

## Procedure

1. Find the existing tokens and the widgets that already use them (`reuse-before-create`).
2. Build the widget on those tokens only.
3. Add a widget test for the states the widget has (default, disabled, error) and for reduced motion.
4. Run the gate: `flutter analyze` with no new warnings, and `flutter test` in the touched package. If the repository uses golden tests, update and review them.
5. Run `a11y-audit` on any screen the widget appears in.

## Output

Dart widget code that reads its colours, text styles and spacing from the theme, with the tests above. Report the gate result as PASS, FAIL or NOT VERIFIED.
