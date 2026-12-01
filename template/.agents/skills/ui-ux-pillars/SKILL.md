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

# Output
Findings by priority (high, medium, low), each with file:line, the reference (section, WCAG number or heuristic number), and the status (`PASS`, `FAIL` or `NOT VERIFIED`).
