---
name: ui-ux-pillars
description: UI/UX review checklist for Flutter shared components and screens, grounded in Material 3 adaptive guidance, WCAG 2.2, Nielsen's 10 usability heuristics and mobile-first performance. Use when reviewing or building navigation shells, themes, tokens, states, error and empty states, or when asked to review a UI against references.
---

> Before acting, read `SPECIFICS.md` in this skill's folder if it exists. It holds this repository's exact paths, commands and rules. Start your answer with one line: `SPECIFICS: read` or `SPECIFICS: absent`.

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
- **Pane widths have a minimum and a maximum.** Record the list width and the minimum detail width as project choices; do not present them as Material numbers. Apple's split-views page gives a one-third default for the primary pane only in its tvOS section; it gives no general ratio (L33). Keep the widths as project choices.
- Breakpoints are starting points. Validate each one on a real window of that width, and test the boundary values (599, 600, 1199, 1200, 1599, 1600 dp).
- **Navigation bar and rail counts** (M3, L37, L38). A navigation bar holds 3 to 5 destinations and is for mobile and tablet only. With more than 5, use a rail or a drawer; with fewer than 3, use tabs. Labels are required, 1 to 2 words, never wrapped or truncated. Destinations keep fixed positions. A collapsed rail holds 3 to 7 items and is not hidden; a compact window always uses a bar. The expanded rail opens from a menu icon.
- **Tabs and app bars** (M3, L39, L40). Tabs group related content at the same level on one page; use navigation for distinct pages. Primary tabs sit under the app bar; secondary tabs set hierarchy inside a content area. An app bar carries one primary action, two at most; more actions go into a toolbar, and the app bar avoids an overflow menu.

### Navigation containers: drawer, collapsible sidebar, resizable panes

Hiding the main navigation lowers its discoverability and slows tasks: in NN/g's 2015 study (L31), hidden menus were used in 27% of desktop tasks against 48% for visible navigation, and tasks took at least 39% longer. Choose the container by what the user must reach, not by the space it saves.

| Pattern | Use when | Do not use when | Rules |
|---|---|---|---|
| Modal navigation drawer (off-canvas) | Compact or medium width, as the only navigation for 5 or more top-level destinations or 2 or more hierarchy levels (M3, L34). It replaces the navigation bar, never sits beside one | Fewer than 5 destinations (a bar is enough); anything that also shows a navigation bar or rail on the same screen (M3: avoid two navigation components) | Scrim behind the sheet. Closes on a destination, a scrim tap, Back or Escape, and a swipe to the anchored edge. Opens from a visible, labelled control such as a menu icon. Focus moves in on open and returns to the trigger on close. Never covers the focused element (section 3). From expanded, use the standard drawer or the expanded rail (L34 deprecation note: the drawer is no longer recommended with Material 3 Expressive, and the expanded rail replaces it) |
| Collapsible sidebar (rail or extended rail) | Expanded and large widths, where names and group headings help and the user toggles them | Compact (the bottom bar is the navigation there) | Collapsed state keeps every destination on screen as an icon with a tooltip and an accessible name. It is not fully hidden. The toggle is a labelled button, reachable by keyboard. Remember the state per device only if the product asks. Reduced motion: an immediate change. Content keeps scroll, focus and typed text (one widget tree). Apple: consider letting people hide the sidebar, and show no more than two levels of hierarchy in it (L33) |
| Resizable splitter (window splitter) | A desktop screen where the user must set the ratio of two areas (for example, an editor and a preview) | Default for app screens, phones and any screen where the fixed proportions of the breakpoint are enough | Start with fixed proportions per breakpoint. If the user can drag: the separator has the `separator` role and is focusable; arrow keys move it, Home and End go to its limits; both panes keep their minimum widths; the size is kept per screen; a single-pointer alternative exists (WCAG 2.5.7, L02). APG keys (L35): arrows move it, Enter collapses or restores the primary pane, Home and End (optional) go to the limits, F6 (optional) cycles panes. Role `separator` with `aria-valuenow`, `aria-valuemin`, `aria-valuemax`, `aria-controls`. The APG task force has not finished review, so test in the app |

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
- Overlays (drawer, sheet, sticky header, snackbar) must not entirely hide the focused element: WCAG 2.4.11 Focus Not Obscured (Minimum), level AA (L36). Partial overlap passes that criterion; a sticky notification that fully covers the focused control fails it. Test it with keyboard focus through the overlay.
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

## 9. Component choice (Material 3 first; Apple HIG where Material is silent)

Choose the component by the priority of the message and by what the person must do next. One design system per screen: Material is the default in Flutter. Apple HIG rules are used as general principles, not as a second design system on the same screen.

| Need | Use | Not |
|---|---|---|
| Low-priority message, optional action (for example, undo after a delete) | Snackbar: one at a time, one action at most, disappears by itself (M3, L41) | Dialog |
| Blocking decision or critical information | Dialog (M3, L41); alert on iOS (HIG, L43) | Snackbar; an alert that only informs |
| Choice among actions for an intentional action | Bottom sheet with a menu (M3, L41); action sheet on iOS (HIG, L43) | Alert or dialog |
| Two opposing states (on and off) | Switch (M3) or toggle (HIG, L44) | A toggle to pick from a list |
| One mode from a small set | Segmented control (HIG, L44); M3 segmented buttons not read | A tab bar (tabs are navigation) |
| Supplementary options beside content | Chips (M3, L42): assist, filter, input, suggestion | Replacing a primary action |
| Find items in a large set | Search bar in the view; search app bar for global search; icon button when search is secondary (M3, L42) | A hidden search |
| Extra actions on a list item | Visible overflow on the item (M3, L42); context menu as a shortcut only (HIG, L44) | A context menu as the only path |

- Snackbars and alerts are not for information without an action. Give non-actionable news in context (HIG, L43).
- A tab bar navigates between top-level sections, stays visible, and never carries actions; use a toolbar for those (HIG, L44).
- Start the search as the person types, and say in the placeholder what it searches (HIG, L44).
- In a list, keep each element in the same position in every item (M3, L42).

## 10. Foundations: color, type, motion, sheets, feedback (HIG and Material 3)

- **Color.** Use one meaning per color; keep status and interactive colors consistent (HIG, L45). Material pairs color roles with at least 3:1 contrast, and custom components must map to those roles (M3, L47).
- **Type.** Follow the platform default and minimum sizes (iOS: 17 pt default, 11 pt minimum). A thin custom weight needs a larger size. Test legibility in the contexts where the text is read (HIG, L45).
- **Motion.** Add motion only where it supports the task; system components adjust motion to accessibility settings (HIG, L46). Material 3's physics-based motion (Expressive, May 2025) is listed as unavailable for Flutter on the M3 page (L47): do not promise it in Flutter; use the Flutter primitives in `flutter-design-system`.
- **Layout.** The most important content goes at the top and the leading side, and the layout must support right-to-left (HIG, L45).
- **Sheets and modality.** A sheet holds a scoped task closely related to the current view. Use a modal presentation only when the content must block the view: critical information, or confirming or changing the last action (HIG, L46).
- **Pickers.** Use a picker for medium-to-long lists; a short list fits a pull-down button; a very large set fits a list (HIG, L46).
- **Feedback.** Match the delivery to the significance: status is passive, a risk of data loss interrupts. Keep feedback accessible through more than one channel (HIG, L48).
- **Progress.** Indicators are transient. Use a determinate one when the duration is known, an indeterminate one when it is not (HIG, L48).
- **Text fields.** Use them for small input. A placeholder never replaces the visible label. Use a secure field for passwords (HIG, L48).
- **Lists.** Prefer text in lists; use groups and headers for hierarchy (HIG, L48).
- **Notifications.** Ask for consent before sending; send high-value information that can be read at a glance (HIG, L48).
- **Buttons, FAB and cards.** One filled button or one FAB for the main action; move low-priority actions into a menu or icon buttons. Medium FAB is recommended; the small FAB is no longer recommended. A card holds one topic; do not force content into cards when spacing or dividers are enough (M3, L49).

## 11. Patterns: onboarding, data entry, loading, drag and drop, accounts, help (HIG)

- **Onboarding.** Keep it fast, optional, and after launch. Teach by doing; prefer context-specific tips to one long flow. Postpone setup and customization, and use sensible defaults (HIG, L50).
- **Data entry.** Ask for nothing the system can supply (settings, permissions). Prefill reasonable defaults, verify values as they are entered, and give feedback at once. Keep the Next or Continue button disabled until the required data is present (HIG, L50).
- **Loading.** Show something at once: placeholders or skeletons that are replaced as content arrives. Let people keep using the app while content loads. Avoid loading indicators where content can appear immediately (HIG, L50).
- **Drag and drop.** Within one container a drop moves; across containers it copies. Support multi-item drags, and prefer letting people undo a drop (HIG, L51).
- **Accounts.** Require an account only when the core function needs it, and delay the sign-in. Explain the benefit in the sign-in view. If the app creates an account, it must offer deletion in the app, not only deactivation; if deletion cannot be done in the app, link directly to a web page for it, easy to find. Deletion and the web version must feel the same. With Sign in with Apple, revoke its tokens on deletion. Explain any data the law requires to keep (HIG, L51). Do not call the authentication step a "passcode" (HIG, L51).
- **Help and tips.** Tie help to the task on screen: an inline view for one or two steps, a tutorial for multistep goals. A tip is one or two sentences, action-oriented, not promotional, and shown only to people who can use it (HIG, L51).

## 12. Patterns: undo, settings, notifications, sharing (HIG)

- **Undo and redo.** Let people reverse recent actions, and help them predict the result: describe what will be undone in the message or the menu label. Undo and redo buttons use the standard symbols and sit in a toolbar. Do not redefine standard gestures (HIG, L52).
- **Settings.** Use the system settings for global options (accessibility, scrolling, authentication); do not copy them into the app, which implies that the system choice may not apply. Put general, rarely changed options in an in-app settings area, and put task-specific options inside the task (HIG, L52).
- **Notifications.** Request permission before any notification. Respect the system's Focus and scheduled delivery; use the lowest interruption level that the information needs. Reserve the critical level for urgent health or safety information (HIG, L53).
- **Collaboration and sharing.** Use the system share sheet and the Messages integration. Write short phrases that state the permission ("Only invited people can edit"). Keep the custom sharing choices to a minimum and group them so they are understood at a glance (HIG, L54).

## 13. Patterns: haptics, files, search, multitasking (HIG)

- **Haptics.** Use short haptics for discrete events, and match their intensity to the animation they accompany. Avoid overuse: the best haptic is one people notice only when it is off. Long-running haptics dilute the feedback (HIG, L55).
- **Files.** Let people create and open documents from menus and keyboard shortcuts; offer a preview (Quick Look) even for files the app cannot open (HIG, L55).
- **Search.** A search field for in-app search; personalise suggestions from earlier searches. Let people scope or filter by attributes. If search history is shown, provide a way to clear it, because others may see it (HIG, L55).
- **Multitasking.** The app must save and restore context at any time: pause activities that need attention when people switch away, and do not send a notification for a routine task that the person can check on return (HIG, L56).

## 14. Components and gestures (HIG)

- **Menus.** Labels are short: no articles (the rule is "View Settings", not "View the Settings"). An unavailable item is dimmed; a menu with only unavailable items stays openable. An ellipsis (…) means the action needs more input (HIG, L57).
- **Pop-up buttons and pull-downs.** A pop-up button holds a flat list of mutually exclusive options; use a pull-down for actions, multi-select or submenus. Give a useful default and a label that predicts the options (HIG, L57).
- **Sliders.** Minimum on the leading side and maximum on the trailing side. Give live feedback while the value changes. A horizontal slider for a fixed range; a circular one for values that repeat (HIG, L58).
- **Steppers.** Show the value next to the stepper, because the stepper shows no value. Pair it with a text field when the values vary widely (HIG, L58).
- **Icons.** One concept per icon, simple shapes. Use a selected-state version only when the system does not provide it. Prefer SF Symbols or a consistent custom set (HIG, L58).
- **Page controls.** Only for an ordered sequence of pages; use a sidebar or split view for hierarchical navigation. Centre at the bottom; at most two indicator images (HIG, L58).
- **Share (activity views).** Use the system share button. Give custom actions a short verb title without the product name; exclude system actions that do not apply (HIG, L58).
- **Gestures.** Give more than one way to perform each important action. Custom gestures must be discoverable, distinct, and never the only path. Shortcut gestures supplement the standard ones, never replace them (HIG, L59).

## 15. Materials, containers and layout components (HIG)

- **Materials.** A material separates foreground from background and gives depth. Apple's Liquid Glass is a functional layer for controls and navigation that floats over content; the regular variant keeps text legible and suits alerts, sidebars and popovers. Standard materials differentiate within the content layer (HIG, L60).
- **Status bar.** Keep it readable: do not let controls show through it, and prefer a blurred edge effect behind it. Hide it briefly for full-screen media (HIG, L60).
- **Labels.** A label is static text that people read or copy, not edit. A label on a button states the action (for example, "Send") (HIG, L61).
- **Tab views.** Use only for closely related, mutually exclusive panes; keep each pane self-contained, so its controls change only that pane. Tab labels are short nouns. Do not switch tabs with a pop-up button; for similar choices use a segmented control (HIG, L61).
- **Collections.** Use the standard row or grid layout; a table is simpler for text. Leave enough padding so each item is easy to reach (HIG, L62).
- **Boxes.** A box groups related content; keep it small relative to its container, and avoid nested boxes (HIG, L62).
- **Full screen.** Offer it where people focus on a task, a game or media. Let people choose when to exit; pause media when they leave; hide toolbars for content only if a familiar gesture restores them (HIG, L62).

## 16. Accessibility, writing, privacy and permissions, toolbars, launch (HIG)

- **Contrast and weight.** Meet a contrast standard (WCAG or APCA) for text and icons; a thin weight needs a larger size (HIG, L63).
- **Writing.** Set a voice and a list of common terms, and keep them consistent. Button and link labels are verbs ("Send"); never "Click here"; avoid clever labels, which screen-reader users hear without context (HIG, L64).
- **Privacy and permissions.** Ask only for the data the feature needs, and only when it is needed in context. Write the purpose string as an active sentence that says how and why the data is used (not "Turn on microphone access") (HIG, L65).
- **Pre-alert screens.** If the context does not explain a permission request, show a custom screen before the system alert. Users can review and change the choice in Settings (HIG, L65).
- **Toolbars.** Hold the title, navigation controls and actions, but not so many items that they crowd. Define which items move to an overflow as the width shrinks. A toolbar acts on the view; a tab bar navigates between areas (HIG, L66).
- **Keyboard shortcuts.** Do not repurpose standard shortcuts for other actions; add custom shortcuts only for app-specific commands (HIG, L67).
- **Launch.** Start instantly; no text and no branding on the launch screen, because it cannot be localised (HIG, L67).
- **Text views.** For long, editable or specially formatted text; for short text use a label or text field. Keep text legible and support Dynamic Type (HIG, L67).

## 17. Scroll views, app icons, image views (HIG)

- **Scrolling.** Keep the default scroll gestures and keyboard shortcuts; custom scrolling must keep the elastic behaviour people expect. Make it obvious that content scrolls, because indicators are not always visible (HIG, L68).
- **Automatic scrolling.** Scroll to a selection or an insertion point that is off screen, following the pointer when it leaves the view; scroll only as far as needed (HIG, L68).
- **App icon.** The icon must read at a glance on the Home Screen, in search, in notifications and in share sheets. Use clear edges in foreground layers and vary opacity for depth (HIG, L69).
- **Image views.** For displaying an image only. If an image must be tappable, use a button that shows the image, not a behaviour added to an image view. For icons, use a symbol or an interface icon instead (HIG, L70).

## 18. Disclosure and popovers (HIG)

- **Disclosure.** Hide details until they matter; put the most used controls at the top, always visible, and advanced options collapsed by default. A disclosure control must say its state (collapsed or expanded) (HIG, L71).
- **Popovers.** Only for a small amount of information or a few related tasks, because the popover disappears after use. Point the arrow at the element that opened it. Do not use a popover to show a warning: use an alert. Do not use popovers in compact layouts; the system adapts them to the size class (HIG, L72).

## 19. Buttons, alerts, sheets and toggles (HIG)

- **Buttons.** Offer a set of choices with buttons of the same size; highlight the preferred one with a more prominent style. Give the primary role to the most likely non-destructive choice, which answers Return. Never give the primary role to a destructive action. Use a loading indicator inside the button for feedback (HIG, L74).
- **Alerts.** The title says what happened, its context and why, in one or two lines; avoid "Error" or a code alone. Add informative text only when it adds value. Button titles name the action ("Delete", "Erase"), not "OK". Put the default button on the trailing side and Cancel on the leading side. Use the destructive style only for an action the person did not deliberately choose (HIG, L75).
- **Sheets.** Show one sheet at a time from the main interface: close the first before opening the next. Use a non-modal sheet for supplementary controls that affect the main task. Offer a way to dismiss that does not depend only on a Done button. On iPhone, the large detent is the default; a medium detent lets content be shown in stages (HIG, L76).
- **Toggles.** Two opposing states; use a checkbox when the settings form a hierarchy, and radio buttons for more than two mutually exclusive options. Label a group whose relationship is unclear. When an icon already says what the button does, do not add a text label (HIG, L77).

## 20. Tab bars, search, feedback and layout adaptation (HIG)

- **Tab bars.** Prefer a tab bar for the sections people use most. A badge only for critical information, because badges lose meaning when overused. If people can choose their own tabs, the default is five or fewer, so compact and regular layouts match (HIG, L78).
- **Search.** Default to a broader scope and let people narrow it. Tokens filter by a term or attribute; pair them with search suggestions so people learn they exist. Search can live in a tab, in a bottom toolbar or in the top toolbar, depending on space (HIG, L79).
- **Feedback.** Confirm a completion only for significant actions; people expect success and need to hear about failure. When a command cannot run, say why (HIG, L80).
- **Adaptation.** Support Dynamic Type: stack adjacent views vertically at large sizes, let rows grow, and never crop text. Use a scroll edge effect rather than a solid background under controls. Resize for window sizes and orientation changes (HIG, L81).

## 21. Size classes, safe areas and grids (HIG layout, full page)

- **Size classes.** Choose the layout by the space available (compact or regular, per axis), not by device type or orientation. Check every combination, including resized windows. Keep the same functionality at every size; only the visible amount changes. Larger space may switch a tab bar to a sidebar. Keep the device idiom recognisable (HIG, L82).
- **Safe areas and guides.** Respect the safe area so that the status bar, toolbars, tab bars and hardware features (such as the Dynamic Island) never cover content. Use the standard margins and text-width guides (HIG, L82).
- **Windows (macOS).** Keep controls and critical information away from the bottom edge, because people move windows partly off screen (HIG, L82).
- **Grids (tvOS).** Use the standard grids: unfocused content width 860 pt, horizontal spacing 40 pt, minimum vertical spacing 100 pt. Keep spacing consistent, and extra space above titled rows. Keep partly hidden content symmetrical on both sides (HIG, L82).
- **Windows and volumes (visionOS).** Support resizing and keep content centred at large sizes. Set minimum and maximum sizes when needed. Use 3D content sparingly in a window. Show supplementary content in an adjacent window, not in an ornament (HIG, L82).
- **watchOS.** No more than three glyph buttons, or two text buttons, in a row (HIG, L82).

## 22. Progress, text fields, pickers and lists (HIG)

- **Progress.** Switch from indeterminate to determinate as soon as the duration is known. Never switch between the spinner and the bar. Describe the task accurately and briefly; avoid "loading" or "authenticating". Show the indicator in one consistent place. A spinner is for background work or small areas, and is not labelled (HIG, L83).
- **Refresh.** Offer a pull-to-refresh control, and also update the data automatically; people should not have to start every update (HIG, L83).
- **Text fields.** Choose the clipping behaviour on purpose: clip, wrap or truncate. Show the keyboard type that matches the input. Offer a clear button for quick clearing. Use the leading end for the field's purpose and the trailing end for extra features. Prefer a list of options to typed text where possible (HIG, L84).
- **Pickers.** Use a compact date picker when space is tight, a graphical or inline one when people browse dates or pick ranges. Use a picker for medium-to-long lists, and a button that opens the list for longer ones (HIG, L85).
- **Lists and tables.** Limit the rows in short watch lists and show the most relevant items first. Keep detail views short when people move between them with page navigation. On macOS, sort by a clicked column, and let people resize columns (HIG, L86).

## 23. Notification content, actions and badges (HIG, rest of page)

- **Content.** Do not put the app name or icon in the notification body; the system shows the app icon. A sound supports a notification but is never the only signal, because people may not hear it (HIG, L87).
- **Actions.** Use a short title-case term for each action, with no app name. Do not offer an action that only opens the app. Prefer non-destructive actions, and give each action a simple interface icon (HIG, L87).
- **Badges.** Use a badge only for the count of unread notifications, never for other numbers such as scores or prices. Badging must not be the only way to show important information, because people can turn it off. Update the badge as soon as the notifications are read (HIG, L87).
- **Watch.** A short look is brief and discreet: no sensitive text in the title, and never the only channel for critical information. A long look keeps the system structure and offers up to four custom actions. The first non-destructive action is the default for a double tap (HIG, L87).

## 24. Cross-platform rules from the visionOS and games pages (HIG)

- **Perceivability.** Do not rely on colour alone for an important detail; give text alternatives to audio or video (subtitles). Let people customise text size, control mapping and motion intensity (HIG, L88, L89).
- **Defer permissions.** Ask for a permission when the feature that needs it is in use, with the reason shown in that context (HIG, L89).
- **Touch targets.** Buttons keep a minimum size; the HIG gives 44x44 pt as the iOS default and 28x28 pt as the minimum for games (HIG, L89).
- **Comfort and safety.** Keep content in the field of view, avoid jarring motion and warn about unsafe use where the device demands it (visionOS) (HIG, L88).

## 25. Inputs: focus, Action button, Apple Pencil (HIG)

- **Focus.** Focus shows the item an input will act on; focusing an item selects it only when that does not switch the view. Use a focus ring for text and search fields, and a highlight for list and collection rows. If the focused item disappears during discrete directional input, move focus to a nearby item; otherwise hide the indicator. Keep the system's keyboard focus order and groups (HIG, L90).
- **Action button.** Labels are title case, start with a verb, use present tense, drop articles and prepositions, and stay at three words at most ("Start Race"). Let the system teach the setup; do not repeat its guidance. Offer few secondary functions, and make later presses continue the first one (HIG, L91).
- **Apple Pencil.** A mark starts the moment the pencil touches the screen, with no button or mode first. Respond to pressure, tilt and orientation with simple, continuous changes. Avoid hover that acts; use hover only as a preview. Double tap and squeeze must not run destructive actions. Keep Scribble available wherever text entry is natural, do not autoscroll or resize a field while the person writes, and give enough space to write (HIG, L92).
- **Pointing devices.** Not yet read in full (23,290 characters); no rule is recorded from them.

## 26. Pointing devices (HIG)

- **Consistency.** People expect the same gestures everywhere. A modifier key (for example, Option while dragging) must give the same result with a touch and with a pointer (HIG, L93).
- **Pointer effects.** Prefer the system effects (highlight, lift, hover) for elements that behave like standard ones. Do not create decorative pointer effects. Keep custom pointer shapes simple. Do not show instructional text with the pointer (HIG, L93).
- **Hit regions.** Add about 12 pt of padding around elements with a bezel and about 24 pt around elements without one. Make the hit regions of adjacent bar buttons contiguous (HIG, L93).
- **Hidden controls.** Reveal a hidden control on touch only when it is essential, and hide it again after use or after a few seconds. Do not keep hidden controls visible just for touch. A tap on a hidden control's area reveals it without activating it (HIG, L93).
- **Pointer hiding.** Hide the pointer while a trackpad gesture is in progress; it returns when the person moves it (HIG, L93).

## 27. Dark mode and branding (HIG)

- **Appearance.** Follow the system appearance; do not add an app-only appearance setting, which makes people think the app ignores their choice. Check both modes. Use semantic colours that adapt, and system label colours for text. Contrast at least 4.5:1; aim for 7:1 for custom small text. Soften large white backgrounds in images so they do not glow in dark mode (HIG, L96).
- **Icons and images.** Use symbols that adapt to the mode, and separate light and dark assets when one asset does not work in both (HIG, L96).
- **Branding.** Apply the accent colour sparingly, for primary actions and status (for example, an unread badge). Keep system fonts for body text and captions. Use familiar components and keep their size, placement and behaviour. Branding must not take space from content. Apple trademarks do not appear in the app name or images (HIG, L97).

## 28. Right-to-left layouts (HIG)

- **Mirroring.** Use standard components and layouts so they flip by themselves. Flip progress and slider controls, and reverse the order of numerals that show progress or counting; never flip the digits themselves. Keep the direction of a control that means a real direction ("to the right") (HIG, L98).
- **Text.** Align one- and two-line text to the reading direction; align a paragraph to its own language. Use the same alignment for all items in a list (HIG, L98).
- **Icons and images.** Flip interface icons that show text direction or forward motion. Do not flip photographs, artwork, logos, or universal signs such as the checkmark. Increase Arabic or Hebrew text by about 2 pt next to uppercase Latin text so it does not look small (HIG, L98).

## 29. Inclusion and plain language (HIG)

- **Copy.** Use plain, direct words; define any technical term the first time, or avoid it. Replace colloquial expressions, which do not translate. Use "we" and "our" for the product or company only, not as a personal tone (HIG, L99).
- **Gender.** Avoid gendered wording and gendered avatars; give people tools to customise them. If the product must know a person's gender, offer inclusive options and say why. Use gender-neutral symbols (for example, person.crop.circle) for generic people (HIG, L99).
- **Security questions.** Do not ask questions that depend on one culture or experience (for example, "first car"). Use universal prompts instead (HIG, L99).
- **Stereotypes and examples.** Show a range of people and places; avoid stereotyped roles and high-affluence settings where they do not fit (HIG, L99).
- **Accessibility as a range.** Disabilities are a spectrum, and anyone can have temporary or situational ones. Do not assume a disability stops someone from using the app. Put accomplishments before a disability in any description of a person (HIG, L99).
- **Languages.** Prepare for other languages and regions before translating. Check that colours carry the same meaning in each locale (HIG, L99).

## 30. Sensors and nearby devices (HIG)

- **Motion data.** Collect motion data only when it gives the person a tangible benefit, never just to have it. Explain why in the copy that the system shows in the permission request (HIG, L100).
- **Nearby interactions.** They need a permission, use random identifiers that last only for the session, and must never be the only way to finish a task. Keep the device in portrait for accurate distance and direction (HIG, L100).
- **Feedback.** Mix visual, audible and haptic feedback to suit the context: visual when the person looks at the screen, audible and haptic when they look at the room (HIG, L100).

## 31. Images and resolution (HIG)

- **Scale.** Deliver bitmap images at each scale factor the platform uses (iOS: @2x and @3x; iPadOS: @2x; tvOS and macOS: @1x and @2x). Design at the lowest resolution and scale up. Prefer resizable vector shapes, with control points on whole values (HIG, L102).
- **Formats.** Use de-interlaced PNG for bitmap art, an 8-bit palette for PNG that does not need full colour, and optimised JPEG for photos (HIG, L102).
- **Safe zone.** Keep essential content inside the safe zone of an image that is cropped or scaled, such as a focused layered image (HIG, L102).

## 32. Symbols and icon states (HIG)

- **Variants.** Use the variant that shows the state: a slash for unavailable, fill for selected, enclosed shapes for small sizes. The view decides the default (outline or fill) (HIG, L103).
- **Colour.** Use variable colour to show change, not depth; use hierarchical rendering for depth. Check the rendering mode in each context for legibility (HIG, L103).
- **Animation.** Animate a symbol only when it says something; too many animations distract. Symbols that depict Apple products cannot be customised (HIG, L103).
- **Labels.** Give each custom symbol an accessibility label, so that screen readers describe it (HIG, L103).

## 33. System surfaces: shortcuts, snippets and controls (HIG)

- **Shortcuts.** Offer shortcuts for the most common and important tasks, in order of importance. Use short, memorable activation phrases. Ask only for missing information, and offer a likely default. Put all critical information in the full dialogue text, because audio-only devices read it out (HIG, L106, L107).
- **Snippets.** Keep the view short (no taller than 400 pt), legible in both appearances, and deep-link to the app for detail (HIG, L106).
- **Controls.** Offer a control only for an action that saves a visit to the app. Update it when its state changes. Give a toggle a symbol for both states. Redact the title and value on a locked device when they are sensitive, and require authentication for actions that affect security (HIG, L108).

## 34. Widgets (HIG)

- **Content.** Choose one simple idea tied to the app's main purpose, with dynamic and timely content. Show only what relates to the widget's purpose; do not replicate the app icon or mirror the widget inside the app (HIG, L109).
- **Freshness.** Let the system refresh dates and times. Show when the data was last updated if people check more often than it refreshes. Use animation of up to two seconds for updated data (HIG, L109).
- **Layout.** Standard margin of 16 pt (11 pt only for grouped content). Text at 11 pt or larger; never rasterise text, so that it scales and VoiceOver can read it. Use the system Dynamic Type range from Large to AX5 (HIG, L109).
- **Interaction.** Deep-link to the exact content or action. Keep the targets few and large enough; an inline accessory has one target. Avoid app-like layouts inside a widget (HIG, L109).
- **Appearance.** Use full-colour images only for media, and keep semantic colours so that light, dark, tinted and clear appearances all stay legible. Describe the widget with a verb-first sentence and one description for all sizes (HIG, L109).

## 35. Live Activities (HIG)

- **When.** Only for tasks and events with a clear start and end, lasting a few hours at most. Show only information related to that task. Update only when the content changes; alert only for updates that need attention (HIG, L110).
- **Ending.** End the Live Activity as soon as the task or event ends. A custom dismissal time of 15 to 30 minutes is usually enough (HIG, L110).
- **Privacy.** Show an innocuous summary on the Lock Screen and Always-On display; the person taps for the sensitive detail (HIG, L110).
- **Interaction.** Use one interactive element at most, for essential and temporary actions (pause or resume playback). Give people a control in the app to turn a Live Activity off, and offer an App Shortcut that starts it (HIG, L110).
- **Layout.** Fit the compact and minimal views into a 28 pt circle, using abbreviations or graphics. Use a 14 pt standard margin on the Lock Screen. Verify contrast in Night Mode. Do not copy the notification layout (HIG, L110).

## 36. Android accessibility (Material guidelines)

- **Vision.** Set text in scalable pixels (sp), with a body size of at least 12 sp. Keep text-to-background contrast at 4.5:1 or more, and surface-to-element contrast at 3:1 or more. Give links and actions more than one visual cue. Use the Material accessible colour system (Android Developers, L118).
- **Touch.** Every touch area is at least 48 dp, even when the visual element is smaller (L118).
- **Screen readers.** Describe elements in code with semantic properties. Give icons and images a text description, set decorative items to null, and group elements so people can skip between blocks (L118).
- **Motor and voice.** Do not rely on gestures alone: give every action a button or accessibility action, so switch access and voice access can reach it (L118).

## 37. System bars and grids (Android Material guidelines)

- **System bars.** Make the status and navigation bars transparent or translucent and let the content show behind them. Use window insets, so that content is not covered. Set the icon style for contrast. Use a translucent bar when the content scrolls beneath it, and a transparent one when it does not (Android Developers, L119).
- **Grid.** Use an 8 dp grid for layout and spacing, and a 4 dp grid for small elements such as icons. Write sizes in dp and text in sp, never in pixels (L120).
- **Size classes.** Window size classes are compact, medium and expanded. Use the recommended ratios 16:9, 3:2, 4:3, 1:1, 3:4 and 2:3 for images and surfaces (L120).

## 38. Adaptive layout, navigation, predictive back and settings (Android Material guidelines)

- **Adaptive layout.** Decide by window class width first, then height. Use reflow, reveal and presentation change, not a portrait-only lock (which letterboxes). Cap content width so nothing stretches full width. Let a component change its presentation, for example a bottom sheet becoming a side sheet. Think in panes; foldable cover screens and monitors are also layouts (L121).
- **Navigation.** A navigation bar holds three to five destinations; a drawer can hold more but is harder to reach on compact widths. Use a navigation rail on large screens, not a bottom bar (L122).
- **Compact navigation (Microsoft NavigationView, desktop reference, L150).** A compact left pane shows icons only and overlays the content when opened. For narrow windows, a minimal pane (menu button only) is better than collapsing items into an overflow menu. Parents with children suit an expanded pane, because a compact pane needs a trip to the parent to reach its children. Keep hierarchy to two levels.
- **Predictive back.** Show the destination during the back swipe, and let the swipe be cancelled, returning the content to its place. Custom animations keep an 8 dp margin, with a minimum scale of 90% (L123).
- **Settings.** Respect the system settings and do not override accessibility choices. Keep settings few and infrequent; put frequent actions where they apply. Group 15 or more settings under subscreens, with the same term in the label and the title. Labels are brief, start with the key word, avoid negatives ("Block", not "Don't"), and use impersonal nouns ("Notifications") (L124).

## 39. Edge-to-edge, onboarding and notifications (Android Material guidelines)

- **Edge-to-edge.** Draw backgrounds and scrolling content under the system bars. Do not put tap targets or drag areas under the system insets, where they conflict with gesture navigation. Inset critical UI from display cutouts; solid app bars and carousels may draw into them. Make status bars translucent over scrolling content (L125).
- **Onboarding.** Ask only for critical information, and collect it in context. Use "permission priming": explain a permission when it is needed, not all at once at launch. Prefer biometric prompts and autofill for sign-in. Consider a short welcome instead of a long walkthrough. Recovery ("Forgot password") is easy to find; show password requirements up front; never pre-fill a password on reset; keep form and button widths capped on large screens (L126).
- **Notifications.** Ask for permission before sending non-exempt notifications, and link to notification settings. Do not use notifications for cross-promotion, for people who never opened the app, as the main channel of communication, or to pull people back without value. The tap must open UI related to the notification. A collapsed notification shows the app icon, a header, a timestamp and the content text. Content titles are up to 30 characters without the app name; content text is up to 40 characters and does not repeat the title. An expanded one shows at most three actions, none repeating the tap. A foreground service must show a non-dismissible notification with a stop action (L127).

## 40. Colour, components and help (Android Material guidelines)

- **Colour.** Use a small palette and give each colour one meaning. Do not rely on red and green alone, because some people cannot tell them apart; repeat the colour pattern and add text or icons. Use a vibrant primary colour for the most important action and muted colours elsewhere. Build surfaces from tonal palettes, and use the container and "on" role pairs for contrast. Keep a static fallback scheme for devices without dynamic colour (L128).
- **Components.** Group components as navigation (bar, drawer, tabs, top and bottom app bars), selection (checkboxes, radio buttons, chips, switches, sliders) and text input (text fields) (L129).
- **Help and feedback.** Keep help secondary: overflow menu, bottom of the drawer, or settings. Use the standard labels "Help" and "Send Feedback" (L130).
- **Passkeys.** Support passkeys as the default sign-in through the Credential Manager, and offer them at account creation, at recovery, after a password sign-in and in account settings. Use the button label "Create a passkey" and "Sign in" (not "Log in"); do not show a separate button for each sign-in method. Explain a passkey as "sign in with your screen lock", without much technical detail. Confirm when a passkey is created, and in settings show the password manager and the creation date of each passkey (L131).

## 41. Layout structure: basics, anatomy and content (Android Material guidelines)

- **Anatomy.** An Android screen has system bars, a navigation area and a body. The body continues under the navigation area and stays inside the system bar insets (L132, L133).
- **Margins and grid.** A standard margin is 16 dp for compact widths, and margins grow on larger screens. Body content and actions stay inside the margins. Use column grids, and the baseline grid for spacing units; avoid over-fine grids (L134).
- **Containment.** Build the containers first, then place content inside them. Use cards for highlights, and spacing or dividers where cards are not needed. Choose a one-dimensional or two-dimensional layout for each element (L134).
- **Notate.** Describe how content sits in a custom layout: alignment, constraints and how images fit their container (L132).
- **Safe areas.** Honour display cutouts, edge-to-edge insets, edge displays, the software keyboard and the system bars (L132).

## 42. Common layouts and immersive content (Android Material guidelines)

- **List-detail.** On compact screens show either the list or the detail, not both. Good for messages, contacts and file browsers (L135).
- **Feed.** Use lazy lists or lazy grids, with consistent spacing across rows and columns (L135).
- **Supporting content.** Use bottom sheets for supporting content, and open them as a pane on larger screens (L135).
- **WebView.** Prefer a standard browser for web content; use an in-app WebView only when needed (L135).
- **Immersive mode.** Tapping the screen reveals the controls and system bars; never hide the system bars permanently on a personal device. Put a scrim behind text and controls drawn over media. Combine immersive mode with picture-in-picture or casting to keep the experience going (L136).

## 43. Images, postures and themes (Android Material guidelines)

- **Images and icons.** Use vector formats first (SVG or Vector Drawable); provide raster assets for each density bucket. Give icons built-in padding so that the touch area stays at least 48 dp. Keep text out of image assets. Provide a scrim between background images and text. Use lowercase file names with a prefix such as "ic_" (L137).
- **Orientation and postures.** Do not lock to portrait: it looks like a bug and causes letterboxing when multitasking. Support landscape, and think in panes. For foldables, be hinge-aware, and use a navigation rail on a cover screen (L138).
- **Themes.** Follow the system light or dark, dynamic and contrast settings. Keep a custom theme as a fallback for devices without dynamic colour. Check text and surface contrast in every theme. Do not lock the app to the light theme (L139).

## 44. Live updates, widgets and picture-in-picture (Android Material guidelines)

- **Live updates.** Use them only for a finite, user-started task with a clear end time. Not for information bundled from several apps, recommendations, or visuals that need bespoke animations (L140).
- **Widgets.** Choose one primary use case; design within the sizing guidelines; test several sizes and form factors (including Android Auto); give every widget a preview that matches its size and does not change size when dropped. Lists in car widgets do not scroll. Checklists need clear tap targets (L141, L142).
- **Widget sizing and style.** Design adaptive widgets, with breakpoints and responsive rectangular containers, not fixed squares. Use Material colour roles, and support the dark theme (L141, L142).
- **Configuration.** Ask for configuration at placement when the widget is empty without it; otherwise let people configure it later. Do not cancel adding the widget if the configuration is not completed; show an empty state (L142).
- **Picture-in-picture.** Declare support. Hide the UI and keep playback running; disable seamless resizing for non-video content; use minimal UI; keep the source rectangle hint for a smooth transition; swipe down removes the window (L143).

## 45. Glossary and translating between platforms (Android Material guidelines)

- **Terms.** CTA is the primary action the person should take. Canonical layouts are reusable compositions for common sizes. A task is a sequence of activities on the back stack (L144).
- **Translating a design.** Keep primary navigation at five items or fewer on parent views, and move secondary items (profile, settings) into the top app bar. Use a navigation drawer or a rail where the design has one. Turn iOS sheets into full-screen dialogs or bottom sheets, action sheets into bottom sheets, and alerts into system dialogs. Turn segmented controls into tabs. Do not use list indicators, and keep to the 8 dp grid (L145).
- **Style.** Keep platform-specific colour, type, icons and motion: Roboto is the default system font, use Material icons, and keep Material motion with its ripple feedback. A one-sheet style guide can serve as the source for both platforms (L145).

## 46. Microsoft Fluent 2 and Canonical: layout, spacing and accessibility

- **Spacing.** Use a spacing ramp in multiples of 4 px (2, 4, 6, 8, 10 and so on). Space groups content: more space means a weaker relationship, so use space rather than dividers. Extra space gives more importance to an element (Microsoft Fluent 2, L146).
- **Grid and breakpoints.** A 12-column grid, with gutters and margins that change by breakpoint. Breakpoints: small 320–479, medium 480–639, large 640–1023, x-large 1024–1365, xx-large 1366–1919. Use reposition, resize and show-more-or-less responses (L146).
- **Contrast.** Text needs 4.5:1; large text needs 3:1; interactive and non-text elements such as icons need 3:1 against adjacent colours (L147).
- **Focus and reflow.** Focus follows a Z pattern (left to right, top to bottom), and is not lost when a temporary UI such as a dialog closes. Content reflows without horizontal scrolling at high zoom, and can be used in both orientations (L147).
- **Language.** Use plain, concise, consistent words and short sentences (L147).
- **Canonical.** Aim for WCAG 2.1 Level AA, check with an accessibility report tool, and use the WAI-ARIA practices. Hide decorative elements from assistive technology (L148).

## 47. Microsoft Learn: breakpoints and responsive techniques

- **Breakpoints.** Design for the width of the app window, not the physical screen. Three width classes: small below 640 px, medium 641–1,007 px, and large 1,008 px and above (Microsoft Learn, L151).
- **Techniques.** Use reposition (stacked items go side by side on wider windows), resize (margins and element sizes), reflow (show or hide metadata and columns by width), and rearchitect (split or fork the app's structure for a form factor) (L152).
- **Metadata.** On small windows show the minimum metadata (for example, an avatar); show more detail on larger windows (L152).

## 48. Fluent 2 Android: buttons, progress and labels

- **Buttons.** Use one primary button per layout, for the most important action. Give every button an accessible label whose first word matches the visible label; an icon-only button needs a label that says what it does. Use one active verb, and text labels on menu FABs. A FAB briefly disappears when people move between tabs (Fluent 2, L157).
- **Progress.** Use an indicator only for work that takes more than a second. For content with a known structure that does not block the UI, use a shimmer placeholder. Prefer determinate progress. Do not switch the indicator type for the same activity. Add an animated label for screen readers, short and without a full stop (L158).
- **Avatars.** A circular avatar represents one person; a square group avatar represents a team or organisation. Show an overflow avatar with the count of hidden people, and open the full list from it. Presence badges and activity rings are optional (Fluent 2, L159, L160).
- **Shimmer.** A skeleton reflects only the consistent structure of the content (for example avatar, title and subtitle). Do not use it for long loads: a long shimmer makes people think something is broken (L161).
- **Desktop references.** Title bar and app silhouette rules (Microsoft Learn, L154–L155) apply to Windows desktop and are not integrated into the mobile skill.

## 49. Fluent 2 iOS components and Microsoft content spacing

- **Navigation bar.** Shows the title and actions for the current screen; Back goes top left, Done or Save top right. For complex hierarchies, a segmented control in the bar flattens them. Give white text on gradient backgrounds enough contrast (Fluent 2 iOS, L162).
- **Segmented control.** One option selected at a time, for changing views within one context, not for actions or navigation (use buttons or the tab bar). Five segments at most on a phone; concise labels; do not mix text and icon segments (L163).
- **Text field.** Short free-form input. Validate per character, when the field loses focus, or on Return. Placeholder text is a hint, never required information, and has no full stop. Helper text states the format (for example "MM/DD/YYYY"). For long input, use a text view (L164).
- **Button.** Use one primary button per layout; a Back, Done or Save button follows the native position (L165).
- **Progress and loading.** Indicators only for work longer than a second; for long processes, use a determinate bar. Keep the indicator in one consistent place. A shimmer does not animate when Reduce Motion is on (L166, L167, L168, L169).
- **HUD.** Modal by default and centred; for quick, user-started tasks such as saving or downloading (L170).
- **Tooltip.** Plain text, non-essential, to teach or explain. Limit it to the essentials; no end punctuation unless it is a full sentence (L171).
- **Card nudge.** A dismissible reminder or recommendation at the top of a screen; never used for status or feedback (L172).
- **Content spacing (Microsoft, L173).** Consistent spacing groups controls: 8 epx between buttons and between a control and its header, 12 epx between a control and its label, 16 epx between a control and an expander button; use Body and Caption type for lists, with 32 epx icons.

## 50. Vanilla Framework: accessibility, copy and error messages

- **Accessibility checks.** Text contrast 4.5:1; other elements such as icons 3:1. No flashing above 3 flashes per second. Interactive targets at least 24 px, or enough space around them. Audio or video longer than 3 seconds must not autoplay and must be pausable. Keyboard focus is visible and never trapped; a dialog takes focus on open, returns it to its trigger on close, and closes with Escape. Respect reduced motion, and show a tooltip on focus as well as hover (Vanilla, L174).
- **Meaning.** Do not convey meaning by colour alone: an error needs text as well as a red border (L174).
- **Copy.** Put the most important information first; use short words and sentences, sentence case, and inclusive language. Button labels start with a verb and are three words or fewer. Links say where they go, not "learn more" or "click here" (L175).
- **Errors.** Do not blame the person. Say what went wrong and give a short, verb-first fix (L175).
- **Alt text.** Under about 125 characters; empty alt for decoration; logos use the brand name only (L175).
- **Notifications.** Title as a verb phrase with no punctuation; body in 3–6 words per line, at most three lines; primary action matches the title; cancel is secondary (L175).
- **Text.** Set text to wrap, not crop, at large text sizes and 200% zoom (L174).

## 51. Vanilla Framework: components, layouts and motion

- **Motion.** Vanilla turns off animations and transitions when the system asks for reduced motion. Static state changes use shorter durations than motion: 0.1 s snap, 0.165 s fast, 0.333 s brisk, 0.5 s slow, 1 s sleepy (L183).
- **Tooltips.** Explain a concept only. Never hide needed information in a tooltip, and do not put one on a disabled element: say why it is disabled instead (L179).
- **Segmented control.** On narrow screens, swap it for a select (L179).
- **Modal.** The element that opens a dialog ends its label with an ellipsis, which tells people a dialog follows (L179).
- **Empty states.** Three cases: no content yet, an empty result after an action, and an error. Each one guides the person to the next step (L179).
- **Notifications.** Four severities: information, caution, negative, positive. Dismissible, with an optional timestamp and actions (L179).
- **Lists.** Interactive chips and links never contain another interactive element. Read-only status uses a read-only chip, not a separate status label (L179).
- **Navigation shell.** Use a header landmark for the bar, one main region per screen, and an aside landmark for side content. Side navigation collapses at 620 px and expands at 1036 px in the web layout; the mobile skill keeps its own breakpoints (L182).
- **Code blocks.** Wrap long code only on purpose (L181). Web-only, not integrated further.

## 52. Vanilla Framework: forms, tables, colour tokens and text

- **Form errors.** A field with an error says so to assistive technology (Vanilla marks it with aria-invalid; WCAG 3.3.1). Show the error next to the field in text, not only in colour (L185).
- **Sortable lists and tables.** Sorting is a real button inside the column header and works with Enter and Space. On small screens, a table can become a card view with a label on each cell (L185).
- **Status colours.** Use one semantic set for every status: negative, caution, positive, information. Vanilla's values are a reference only; the mobile skill keeps the brand palette (L186).
- **Off-screen text.** Visually hidden text stays available to screen readers (L187).
- **Measure.** Aim for about 90 characters per line for running text (L187).
- **Disabled controls.** Vanilla dims disabled inputs to 0.5 opacity. Check that the dimmed label still meets the 4.5:1 text contrast rule before relying on it (L185, L186).
- **Brochure layout.** Grids of 4, 6 or 12 columns; widths in 25% steps (50/50, 25/25/50, 25/75) (L188).
- **Changing type or colour tokens.** Expect visual shifts and QA every screen after the change, even when no API breaks (Vanilla v4 migration, L190).

# Output
Findings by priority (high, medium, low), each with file:line, the reference (section, WCAG number or heuristic number), and the status (`PASS`, `FAIL` or `NOT VERIFIED`).
