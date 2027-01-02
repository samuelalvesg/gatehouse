---
name: flutter-design-system
description: "Enforces Flutter design-system rules: ThemeData and ColorScheme token inheritance, responsive widget architecture, motion with reduced-motion support, and accessible semantics. Use when building or styling Flutter widgets, screens, and design tokens."
---

> Before acting, read `SPECIFICS.md` in this skill's folder if it exists. It holds this repository's exact paths, commands and rules. Start your answer with one line: `SPECIFICS: read` or `SPECIFICS: absent`.

# Flutter design system

## Rules

1. **Theme first.** Resolve colours, text styles and spacing through `Theme.of(context)`, so a theme change reaches every widget:
   - Colours: `colorScheme.<token>` (for example `primary`, `surfaceContainer`, `onSurface`).
   - Type: `textTheme.<style>` (for example `titleMedium`, `bodySmall`).
   - Brand tokens that the scheme does not cover: a `ThemeExtension<T>`.
   - A one-screen override of the theme stays local and says why; change the global theme only for a rule that applies to every screen (project rule).
2. **Spacing grid.** Use 4/8 constants (for example `AppSpacing.xs = 4`, `sm = 8`, `md = 16`, `lg = 24`, `xl = 32`) with `Gap` or `SizedBox` in place of arbitrary padding.
3. **Responsive, mobile first.** Build the single-column phone layout first. Pick wider layouts from the width the widget receives (`LayoutBuilder`, or `MediaQuery.sizeOf(context)` with a breakpoint helper), using the pane pattern in `ui-ux-pillars` §1 (list-detail, supporting pane). Keep one widget tree across breakpoints: show or hide parts instead of swapping `Row` and `Column` branches, so state survives a resize. Avoid overflow with `Flexible`, `Expanded` or a scroll view. From 600 dp, cap fields, buttons, dialogs, sheets, search, menus and snackbars with the table "Maximum widths on wide windows" in `ui-ux-pillars` §1.
   - Wide windows:
     - A wide window is one with width >= 600 dp and height >= 480 dp (not a window class; the classes are in `ui-ux-pillars` §1). It governs centring the page-level content only; the per-component caps "from 600 dp" above stay width-only. A phone in landscape is not a wide window. Decide from the window size, never from device type or orientation.
     - Cap content by tier (form, dialog, page) through one shared helper and centre it. The app bar background spans the window.
     - Wrap content in `Align` + `ConstrainedBox(maxWidth)` at every width, so a resize keeps text, focus and scroll position.
     - A scroll view is not constrained. Compute side padding `max(0, (width - maxWidth) / 2)` from `LayoutBuilder` and pass it as the view padding, so the empty sides still scroll.
     - Prose screens (reader, article, long notes) limit the measure in characters, using the range in `ui-ux-pillars` §1 (running text). Derive it from font size and text scale, not from a fixed dp tier.
     - Test at 360, 700, 1280 and 1700 dp wide and at one height below 480 dp, measuring the rendered width.
4. **Motion.** Prefer `AnimatedContainer`, `AnimatedSwitcher` and `FadeTransition`. Read `MediaQuery.disableAnimationsOf(context)`; when it is true, replace movement with a cut (`Duration.zero`).
5. **Semantics.** Keep the platform minimum target: 48 dp on Android, 44 pt on iOS (platform guidelines, stricter than WCAG 2.2 AA's 24 px). Label custom interactive widgets with `Semantics(label:, button: true)`; add `selected` and `expanded` where they apply. Prefer a named `InkWell` or `IconButton` with a tooltip; a `GestureDetector` target is allowed only if it reaches the platform minimum (48 dp Android, 44 pt iOS; L118, L89) and carries a name. The `selected` and `expanded` flags are WCAG 4.1.2 (WCAG 4.1.2; L193, NOT VERIFIED).

## Procedure

1. Find the existing tokens and the widgets that already use them (`reuse-before-create`).
2. Build the widget on those tokens only.
3. Add a widget test for the states the widget has (default, disabled, error) and for reduced motion. Also test theme colour pairs (`onErrorContainer` on `errorContainer`), the drawer, and the semantics of shared widgets (project rule; NOT VERIFIED until run).
4. List `flutter analyze` (no new warnings) and `flutter test` for the touched package in `VERIFY` as `NOT RUN: gate runs at L2` (rule `gate-cadence`). If the repository uses golden tests, update and review them; they run at L2.
5. Run `a11y-audit` on any screen the widget appears in.

## Output

Dart widget code that reads its colours, text styles and spacing from the theme, with the tests above. Report the gate result as PASS, FAIL or NOT VERIFIED.


## Theme-first rules kept from the vauedge version

1. **Design Token Inheritance (Theme-First)**:
   - NEVER hardcode arbitrary colors, text styles, or spacing dimensions in widgets.
   - Always resolve through `Theme.of(context)`:
     - Colors: `Theme.of(context).colorScheme.<token>` (e.g., `primary`, `surfaceContainer`, `onSurface`).
     - Typography: `Theme.of(context).textTheme.<style>` (e.g., `titleMedium`, `bodySmall`).
     - Custom Tokens: Use `ThemeExtension<T>` for domain-specific brand tokens.
2. **Spacing & Layout Hierarchy**:
   - Consistent spatial scales using 4/8-point grid constants (e.g. `AppSpacing.xs = 4`, `sm = 8`, `md = 16`, `lg = 24`, `xl = 32`).
   - Use `Gap` or `SizedBox` with spacing constants over arbitrary paddings.
3. **Responsive & Adaptive Architecture**:
   - Use `LayoutBuilder`, `MediaQuery.sizeOf(context)`, or custom breakpoint utilities (`isMobile`, `isTablet`, `isDesktop`).
   - Ensure layouts scale smoothly without overflow bugs (`SingleChildScrollView`, `Expanded`, `Flexible`).
4. **Micro-Interactions & Transitions (OpenDesign Standard)**:
   - Prefer standard Flutter motion primitives: `AnimatedContainer`, `AnimatedSwitcher`, `FadeTransition`.
   - Respect user accessibility preferences: wrap animations with `MediaQuery.of(context).disableAnimations` or check `prefersReducedMotion`.
5. **Accessibility & Semantics**:
   - Maintain minimum tap targets (>= 48 dp Android, >= 44 pt iOS).
   - Label custom icon buttons and interactive widgets with `Semantics(label:, button: true)`.
Clean, testable Dart/Flutter widget code that strictly imports design tokens and avoids hardcoded visual styles.
