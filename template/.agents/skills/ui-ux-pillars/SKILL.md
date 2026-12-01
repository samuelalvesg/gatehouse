---
name: ui-ux-pillars
description: UI/UX review checklist for Flutter shared components and screens, grounded in Material 3 adaptive guidance, WCAG 2.2, Nielsen's 10 usability heuristics and mobile-first performance. Use when reviewing or building navigation shells, themes, tokens, states, error and empty states, or when asked to review a UI against references.
---

> Before acting, read `.claude/skills/ui-ux-pillars/SPECIFICS.md` if it exists. It holds this repository's exact paths, commands and rules. Start your answer with one line: `SPECIFICS: read` or `SPECIFICS: absent`.

# UI/UX pillars

Check each section and cite file:line. Claim a contrast, layout or timing result only after measuring it. Anything judged only by reading code is `NOT VERIFIED`.

## Procedure

1. **Pick the scope**: the screen or shared component, and its states (default, loading, empty, error).
2. **Ask for the reference list** when a person who uses the product is available, before showing any finding. Ask them questions instead of handing them a document to fill: one question per flow, with the question tool when there is one, in small rounds. Name the flow and the task, and leave out criteria and likely problems so the answer is not led. Offer "No problem" and "Not used recently", with free text for the problem. Ask width and severity (1 annoys, 2 slows, 3 blocks) as their own questions for each reported problem. Record the answers as given, and say what the person did not walk.
3. **Run sections 1 to 8** on that scope. Skip a section only with a reason written in the report.
4. **Record each finding** with file:line, the reference that backs it (section, WCAG number, heuristic number), and a priority (high, medium, low).
5. **Mark the rest** as `NOT VERIFIED` (for example, screen-reader behaviour, real device timing).

## 1. Adaptive layout (mobile first, then scale up)
- **Before building a list, detail or settings screen, decide the pattern.** Answer these in the handoff, before the components: is there a list of items that opens a detail, a sub-screen or an editor? If yes, the screen uses a list-detail layout (or the route pattern for compact widths) per the project's recorded decisions (see SPECIFICS). If it is a settings page, state its sections and whether they fit one column. Record "no list-detail" with a reason when none applies. A screen built without this answer is a finding (priority medium).
- **Design the phone layout first.** Every screen is complete and usable in one column at the compact width. Wider layouts add space and panes; what a screen does stays the same at every width. This is progressive enhancement (Wroblewski's "mobile first", 2011), applied to window classes.
- Decide by **width of the space the widget gets** (`LayoutBuilder`), not by orientation or device type. Material 3 window size classes: compact < 600 dp; medium 600–839 dp; expanded 840–1199 dp; large 1200–1599 dp; extra-large ≥ 1600 dp. A breakpoint that uses orientation is a finding (the phone in landscape gets a rail, a narrow desktop window gets a bottom bar).
- **Pane pattern by class:**

| Class | Layout | Use |
|---|---|---|
| Compact | One pane; bottom bar or modal drawer; detail opens as a new route | Phone, narrow window |
| Medium | Navigation rail + one pane | Tablet portrait, half-screen window |
| Expanded | List-detail: list (or navigation) on the left, detail on the right; a supporting pane can collapse | Tablet landscape, desktop window |
| Large | One or two panes: list-detail, with a supporting pane only when it can collapse | Desktop window |
| Extra-large (≥ 1600 dp) | Up to three panes: navigation, main content, supporting content (for example, a conversation list next to a chat). The third pane can collapse | Ultra-wide monitor |

- Material 3 (Android canonical layouts) has three layouts: list-detail, supporting pane and feed. A supporting pane sits beside the main content at expanded (about 70/30) and goes below the content or into a bottom sheet at compact. The table above keeps the third pane for extra-large only; that is a project choice, not a Material rule. Record it as a decision and revisit it with a trial before changing it.
- At medium, use two panes only for low-density content with clear actions (for example, a settings view). Dense content stays in one pane. Material's list-detail shows one pane at medium and compact; a two-pane medium is an exception that needs a reason.
- Use the rail only with 3 or more destinations. From expanded, the rail can be extended or become a permanent drawer.
- **Five questions when moving across breakpoints** (Material 3): what is revealed, how the screen is divided, what is resized, what is repositioned, what is swapped (for example, a navigation bar becomes a rail). Keep 40–60 characters per line for text at every breakpoint.
- **Route versus pane.** The route decides the main pane. Side panes are UI state in the state layer (for example, a provider), not routes, so the same action opens a route on compact and a pane on expanded. One function decides which, so callers stay free of width checks.
- **Keep state when the width changes.** Build one widget tree and hide or show its parts. Show or hide parts instead of swapping `if (wide) Row(...) else Column(...)`, because a branch swap remounts the content and loses scroll, focus and typed text.
- **Show a pointer, not a copy.** If a supporting pane shows a conversation, the main pane links to it, because two copies of one input and scroll drift apart.
- **Decide the panes by width only.** The third pane appears from 1600 dp and can collapse, with touch targets of 48 dp. Do not gate it on the pointer kind: a touch laptop or a tablet with a mouse would change layout during use.
- **Selection stays visible.** While a detail is open, its row in the list stays highlighted (Apple HIG, split views). On compact, going back to the list restores the same scroll position and selection.
- **Pane widths have a minimum and a maximum.** Apple recommends a default split near one-third to two-thirds. Record the list width and the minimum detail width as project choices; do not present them as Material numbers.
- Breakpoints are starting points. Validate each one on a real window of that width, and test the boundary values (599, 600, 1199, 1200, 1599, 1600 dp).

### Maximum widths on wide windows

Compact windows use the available width with margins. From 600 dp (M3 `text-fields/guidelines`: full width is for compact), content and components get a maximum width and do not stretch ([Android: adapt layout](https://developer.android.com/design/ui/mobile/guides/layout-and-content/adapt-layout); [Android adaptive quality, Tier 2](https://developer.android.com/docs/quality-guidelines/adaptive-app-quality/tier-2): text fields, buttons and bottom sheets are not full width on large screens). Keep values as tokens or component themes, set once.

Levels: **read** = checked on the Material page or in the framework source; **choice** = a project choice, no source gives the number. Framework defaults change between versions: check them in the source of the Flutter version the project uses. M3 components: `https://m3.material.io/components/`.

| Element | Maximum width (dp) | Source and level |
|---|---|---|
| Single-column form | 480 | choice |
| Lists, settings, cards page | 840 (the M3 expanded breakpoint, reused as a width) | choice |
| Running text | 40–60 characters; never above 80, even inside an 840 page | M3 [snackbar guidelines](https://m3.material.io/components/snackbar/guidelines), read; [WCAG 1.4.8](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html) (AAA), read |
| Text field, dropdown, date or time field | No M3 number. Bound by the column (480); a short value gets a narrower field | M3 `text-fields/guidelines`, read; [NN/g](https://www.nngroup.com/articles/web-form-design/) on field size, read; 480 choice |
| Button | No M3 number. Constrain it or place it beside other content; at most the column | M3 `buttons/guidelines`, read; column cap choice |
| Basic dialog | 280–560. The framework sets only a minimum by default, so set the dialog theme constraints | M3 `dialogs/specs`, read; framework default checked in source |
| Full-screen dialog | Compact only; basic dialog from medium | M3 `dialogs/guidelines`, read |
| Bottom sheet | 640 (Flutter M3 default: keep it). It may become a side sheet | M3 `bottom-sheets/specs`, read; Android adapt layout, read |
| Side sheet | 400 | M3 `side-sheets/specs`, read |
| Date and time picker dialogs | Framework fixed sizes: keep them. Do not scale a date picker up on large windows | framework source checked; M3 `date-pickers/guidelines`, read |
| Date picker form | Dialog on compact; the docked picker (dropdown under a text field) works best on medium and expanded | M3 `date-pickers/guidelines`, read |
| Date range picker | Compact: full screen (recommended). From 600, show it at most 560 wide (theme or `builder`). Below 480 dp of height, keep it full screen (the M3 page does not address height) | M3 `date-pickers/guidelines`, read; 560 and 480 choice |
| Search bar and docked search view | 360–720 | M3 `search/specs`, read |
| Search field inside an app bar | Fills the free space up to 312, then takes half of the extra space | M3 `app-bars/guidelines`, read |
| App bar | Container spans the window: leave it uncapped. Aligning title and actions with the content column is optional | M3 `app-bars/guidelines`, read; alignment choice |
| Menu | 112–280 (framework default for the popup menu). A menu anchor has no default maximum | M3 `menus/specs`, baseline variant, read; framework source checked |
| Snackbar | No M3 number read. From medium, size to the text, one line, away from the edges. The framework default is full width: use `floating` with `width` 480 from 600 | M3 `snackbar/guidelines`, read; 480 choice |
| Inline banner | Same column as the content (at most 840) | choice |

- In a scroll view, centre with padding, so the empty sides still scroll.
- Set these limits once in the app theme (dialog, search bar), not on each call. A width that depends on the window (date range picker, bottom message) goes in one shared helper.
- When the content column is capped, align the app bar's title and actions with it, and keep the bar's background across the window.
- A theme-level dialog maximum also reaches the framework's picker dialogs, which pass no constraints. It also narrows a full-screen range calendar that is a plain dialog: in the full-screen case, wrap the picker in a dialog theme that drops the maximum. Test each picker with the theme applied, including compact and landscape.
- Test each capped element at 360, 700, 1280 and 1700 dp, and measure the rendered width.

## 2. Tokens and theme
- Light and dark come from one path (`ColorScheme.fromSeed(brightness:)`); no hard-coded `Colors.*` in text styles or widgets.
- Use Material colour pairs (`errorContainer` with `onErrorContainer`, `primary` with `onPrimary`). Status colours beyond the scheme (success, warning) go in a `ThemeExtension` with `on*` pairs.
- Type scale derived from `textTheme` (all roles, one title family, one body family). A font downloaded at runtime is a decision to record (offline, privacy).
- Spacing from a 4/8 scale constant, not literals.
- Consistency (Nielsen 4): the same control, label and token for the same job on every screen. Check the screen against the other screens of the same flow.

## 3. Accessibility (see `a11y-audit` for the full list)
- Custom tap targets (`GestureDetector`, `InkWell` with a fixed size) meet the platform target (48 dp Android, 44 pt iOS); WCAG 2.2 AA minimum is 24 px (2.5.8).
- Keyboard: Tab order follows reading order; arrows move between sibling destinations; Enter and Space activate; a focus ring is visible against both themes. Test with `sendKeyEvent`.
- Text scale 200%: nothing truncates. Motion checks use `MediaQuery.disableAnimationsOf(context)`.

## 4. States and feedback
- Every component lists default, hover, focus, pressed, disabled, loading, empty and error.
- Visibility of status (Nielsen 1): every action that takes time shows feedback. Under about 1 s, a busy indicator is optional; from about 1 s, show progress; from about 10 s, show progress with an estimate or a cancel option (Nielsen, *Usability Engineering*, 1993, based on the response-time limits of Miller, 1968). `NOT VERIFIED` for timing until measured.
- First load of a list or a screen: prefer placeholders in the shape of the coming content over a lone spinner. Keep existing data on screen while it refreshes. A placeholder is static under reduced motion.
- Errors (Nielsen 9): next to the source, pair colour with text or an icon, because colour alone does not reach every user, say what happened and how to recover, no blame, announced (`liveRegion`), with an action when one exists.

## 5. Public API of shared packages
- Labels, tooltips and messages come from parameters (no fixed language). Changed defaults are breaking: CHANGELOG and version.
- A package used by one app may default those parameters to that app's language; a published package takes them from the caller.
- Each finding ships with a widget test (semantics, text scale, dark theme, narrow and wide width).

## 6. Motion and shared elements
- Pick the Material pattern by relationship: container transform (card to detail), shared axis (spatial or flow), fade through (unrelated destinations such as bottom-bar tabs), fade (dialogs, menus).
- `Hero` needs a route push. A tab switch is not a route. Whether `Hero` works inside `OpenContainer` or `PageTransitionSwitcher` is `NOT VERIFIED` until tested on the project's Flutter version.
- Durations and curves come from one token set. Animate `transform` and `opacity`. With reduced motion, movement becomes a cut.
- Check `animations` (first-party package) compatibility with the UI library in use before proposing it.

## 7. Usability: Nielsen's heuristics

Three heuristics are checked elsewhere: 2 (match with the real world) in `ux-copy-ptbr`; 4 (consistency) in section 2; 9 (error recovery) in section 4. Check the others here:

| # | Check on the screen | Pass when |
|---|---|---|
| 1 | Status | Section 4 timing rule is met, or the timing is `NOT VERIFIED` |
| 3 | User control and freedom | Every destructive or multi-step action has Cancel, Back or Undo, and the exit is visible |
| 5 | Error prevention | Invalid input is blocked or constrained before submit; destructive actions ask for confirmation; a disabled control says why |
| 6 | Recognition over recall | Options, actions and the current context are visible on the screen; nothing needs memory from a previous screen |
| 7 | Flexibility and efficiency | Expert shortcuts exist (for example, a keyboard shortcut or a filter) without hiding the basic path; shortcuts are documented and can be turned off |
| 8 | Aesthetic and minimalist design | The screen shows only what the current task needs; no decorative content competes with the primary action |
| 10 | Help and documentation | Help is reachable from the screen, searchable, and gives concrete steps |

Also walk each main task from start to finish and count its steps. Having to create something and then edit it, to fill what the first form left out, is a finding (heuristic 7).

## 8. Context and performance (mobile first)
- Design and test for the smallest screen and a low-end device first. Take the audience's devices and connections from current data for the product; when there is none, assume phone only.
- Set a budget before building and record it in the item: for Flutter Web, the Core Web Vitals targets (LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1). Mark `NOT VERIFIED` until measured.
- Flows used on the move must finish in few taps; defer optional content; keep images and fonts small.
- Measurement belongs to `performance-profiling`. This skill only checks that the budget exists and the screen respects it.

# Output
Findings by priority (high, medium, low), each with file:line, the reference (section, WCAG number or heuristic number), and the status (`PASS`, `FAIL` or `NOT VERIFIED`).
