# Patterns registry

Patterns that the skills should follow, each tied to its sources in [LITERATURE.md](LITERATURE.md) and to the skill where it applies.

**Status**:
- `adopted`: written in the skill now. The skill may still need a correction; see the `Note` below the table.
- `partial`: written in some of the places it applies to.
- `proposed`: agreed as a gap, not yet written.
- `internal`: a decision of this project, not from literature.

| ID | Pattern | Sources | Applies to | Status |
|---|---|---|---|---|
| P01 | Design the phone (compact) layout first; wider layouts add panes and never change what a screen does | L18, L03 | `ui-ux-pillars` SKILL.md §1 (original §1), `flutter-design-system` rule 3 | adopted |
| P02 | Choose layout by the width the widget gets, not orientation or device type | L03 | `ui-ux-pillars` SKILL.md §1 (original §1) | adopted |
| P03 | Pane count by breakpoint: compact 1; medium 1 (2 only for low-density content); expanded 1–2; large 1–2; extra-large 1–3. List-detail at expanded and above | L03 | `ui-ux-pillars` SKILL.md §1 (original §1) | adopted (corrected) |
| P04 | Route drives the main pane; side panes are UI state (provider), not routes | internal (Symmetris backlog item, 2026-10-03) | `ui-ux-pillars` SKILL.md §1 (original §1) | adopted |
| P05 | One widget tree across breakpoints: show or hide, never swap `Row` and `Column` branches | internal (`EquipesShell` lesson) | `ui-ux-pillars` SKILL.md §1 (original §1), `flutter-design-system` rule 3 | adopted |
| P06 | Never show the same live content in two panes | internal | `ui-ux-pillars` SKILL.md §1 (original §1) | adopted |
| P07 | Check each screen against Nielsen's ten heuristics, marked PASS, FAIL or NOT VERIFIED | L01 | `ui-ux-pillars` SKILL.md §7 (original §7), `ui-handoff-spec` | adopted |
| P08 | Status feedback by time: under 1 s optional; from 1 s progress; from 10 s progress with an estimate or cancel | L04 | `ui-ux-pillars` SKILL.md §4 (original §4) | adopted |
| P09 | Accessibility checked against WCAG 2.2 AA criteria, with level A items marked as A; platform target stated separately | L02 | `a11y-audit` | adopted (corrected) |
| P10 | Five users per research round, then iterate; one round is not proof of completeness | L05, L06 | `ui-handoff-spec` | adopted |
| P11 | Utility and desirability checked before design, with reaction cards after build | L07, L08, L09 | `ux-desirability-utility` | adopted |
| P12 | Performance budget set before building; mobile-only test profile first | L11 (L10 removed 2026-12-01: its figures could not be verified) | `ui-ux-pillars` SKILL.md §8 (original §8) | adopted |
| P13 | Skill description says what the skill does and when to use it, in the third person, under 1,024 characters | L15 | every `SKILL.md`; validator warning not yet written | adopted (validator warnings at zero) |
| P14 | Each change to a skill is measured on fixed cases before and after (evaluation first: three scenarios and a baseline), not judged by reading | L15, L14 | skills with a behaviour contract (design, security, review) | proposed (cases written in `evals/`; not run by owner decision on 2026-11-30, cost) |
| P15 | Long skills: keep the hard rules and the procedure near the top, and put long reference material in separate files | L12, L15 | skills over 150 lines (`humanizer`, `security-audit`, `find-skills`) | proposed |
| P16 | Pair each "never" with what to do instead ("write in flowing prose paragraphs", not "do not use markdown") | L17 | the 10 skills with "Never" or "Do not" lines | partial (own skills reviewed, safety limits kept; derived and inspired skills unchanged) |
| P17 | Use tags to separate instructions, examples and data when a skill injects data | L16 | skills that receive external text | proposed (effect on Markdown skills not verified) |
| P18 | Reasoning steps are written as a procedure; their gain on small local models is not assumed | L13 | `local-llama-bridge`, `root-cause-debug` | proposed (small-model gain not verified) |
| P19 | Across breakpoints, decide five things for each view: reveal, divide, resize, reposition, swap; keep 40–60 characters per line | L03 | `ui-ux-pillars` SKILL.md §1 (original §1) | adopted |
| P20 | Match the specificity of a skill to how fragile the task is: text guidance for variable tasks, exact scripts for fragile ones | L15 | every skill that runs a sequence (`verify-delivery`, `backlog-items`) | proposed |
| P21 | Fragile operations use validate, fix, repeat loops: a validator runs before the next step, and its errors name the fix | L15 | skills that change files or state (`backlog-items`, `localization-check`) | proposed |
| P22 | Give one default and one escape hatch, not a list of options | L15 | design and tooling skills that list alternatives | proposed |
| P23 | Keep examples relevant and varied (3–5), wrapped so they are not mistaken for instructions | L17, L16 | skills with output formats (`ux-copy-ptbr`, `bdd-spec-writer`) | partial (examples in `a11y-audit`, `ui-handoff-spec`, `ux-copy-ptbr`; other output formats pending) |
| P24 | Skill files reference other files one level deep from SKILL.md; files over 100 lines start with a table of contents | L15 | skills with references (`docling`, `flutter-security`) | adopted (validator rule; docling and flutter-security fixed) |
| P25 | Explain the reason behind each rule, so the model can generalise it | L17 | every rule list with bare "never" | partial (own skills reviewed, safety limits kept; derived and inspired skills unchanged) |
| P26 | Shared state is the backlog item and the handoff, not the chat; the receiver reads `DECISIONS` before acting | L19, L20 | `template/AGENTS.md`, `README.md`, `TEAM.md`, architect agent | adopted |
| P27 | One agent by default; specialists only for a named trigger, recorded in the handoff; QA and reviewer keep separate contexts | L19, L21 | `template/AGENTS.md` (recommendation, not enforced) | adopted (as a recommendation) |
| P28 | Measure cost per item (tokens, tool calls, time) before changing the default; a missing count is NOT VERIFIED, not zero | L19, L22 | `CALLS:` line in RETURN; `template/scripts/agents/token_cost.py` | partial (tool and `CALLS:` line exist; no execution records yet) |
| P29 | A hidden main navigation is less discoverable (desktop use: hidden 27%, visible 48%; L31): the bottom bar or rail keeps the main destinations visible at every width; on phones, up to 4 top-level links show visibly; a navigation drawer is for 5 or more primary destinations or 2+ hierarchy levels, and is never combined with a navigation bar (L34) | L31, L33, L34 | `ui-ux-pillars` SKILL.md §1 (original §1) (navigation containers) | adopted |
| P30 | A collapsible sidebar collapses to icons with tooltips and accessible names, never to nothing | L31, L33 | `ui-ux-pillars` SKILL.md §1 (original §1) (navigation containers) | adopted |
| P31 | A user-resizable splitter only when the user must set the ratio; the default is fixed proportions per breakpoint, with the separator role, arrow keys and minimum widths if it exists | L35, L32 | `ui-ux-pillars` SKILL.md §1 (original §1) (navigation containers) | adopted (the WAI-ARIA pattern is still under review, see L35) |
| P32 | Overlays (drawer, sheet, sticky header, snackbar) leave the focused element at least partly visible | L36 | `ui-ux-pillars` SKILL.md §3 (original §3) | adopted |
| P33 | Pane minimums and the default split are project choices, not Material or Apple numbers; Apple's one-third primary-pane default applies to tvOS only (L33) | L33, L02 | `ui-ux-pillars` SKILL.md §1 (original §1) | partial (split ratio not verified; see the note below the table) |
| P34 | A navigation bar holds 3 to 5 destinations, mobile and tablet only; more means a rail or drawer, fewer than 3 means tabs | L37, L38 | `ui-ux-pillars` SKILL.md §1 (original §1) | adopted |
| P35 | A collapsed rail (3 to 7 items) is never hidden; compact windows always use a bar | L38 | `ui-ux-pillars` SKILL.md §1 (original §1) | adopted |
| P36 | Tabs group related content at one level; navigation moves between distinct pages | L40 | `ui-ux-pillars` SKILL.md §1 (original §1) | adopted |
| P37 | An app bar carries one primary action, two at most; more actions go into a toolbar, not an overflow menu | L40 | `ui-ux-pillars` SKILL.md §1 (original §1) | adopted |
| P38 | Pick the component by message priority: snackbar for low priority, dialog or alert for blocking decisions; alerts never only inform | L41, L43 | `ui-ux-pillars` SKILL.md §9 (original §9) | adopted |
| P39 | A choice among actions uses a bottom sheet (M3) or an action sheet (iOS), not a dialog or alert | L41, L43 | `ui-ux-pillars` SKILL.md §9 (original §9) | adopted |
| P40 | Two opposing states use a switch or toggle; choosing from a list does not | L44 | `ui-ux-pillars` SKILL.md §9 (original §9) | adopted |
| P41 | A context menu, or a hidden menu, is never the only path to an action; a visible overflow stays | L42, L44 | `ui-ux-pillars` SKILL.md §9 (original §9) | adopted |
| P42 | One design system per screen; HIG rules are principles where Material is silent; Cupertino widgets are not the default | L44, L41 | `ui-ux-pillars` SKILL.md §9 (original §9) | internal (decision for this stack) |
| P43 | Search starts as the person types, and the placeholder states the scope | L44, L42 | `ui-ux-pillars` SKILL.md §9 (original §9) | adopted |
| P44 | Colour carries one meaning; roles keep a 3:1 contrast pair; custom components map to roles | `ui-ux-pillars` SKILL.md §2 and Supplementary rules, colour block (original §10 Colour) | `ui-ux-pillars` SKILL.md §10 (original §10) | adopted |
| P45 | Type uses the platform default and minimum sizes; thin weights get larger sizes | `ui-ux-pillars` references/apple-hig.md, iOS type line and thin-weight line (original §10 Type); SKILL.md §10, legibility check | `ui-ux-pillars` SKILL.md §10 (original §10) | adopted |
| P46 | Motion only where it serves the task; M3 Expressive physics motion is not promised in Flutter (listed as unavailable) | `ui-ux-pillars` SKILL.md §6 and Supplementary rules, colour block (original §10 Motion) | `ui-ux-pillars` SKILL.md §10 (original §10) | adopted |
| P47 | A modal presentation only when the content must block; a sheet holds a scoped, related task | `ui-ux-pillars` references/apple-hig.md, Sheets bullet (original §10 Sheets) | `ui-ux-pillars` SKILL.md §10 (original §10) | adopted |
| P48 | Picker, pull-down or list is chosen by the size of the choice set | `ui-ux-pillars` references/apple-hig.md, Pickers bullet [§22, L85] (original §10 Pickers) | `ui-ux-pillars` SKILL.md §10 (original §10) | adopted |
| P49 | Feedback matches significance and uses more than one channel; passive for status, interrupting for data loss | `ui-ux-pillars` SKILL.md §4, Feedback bullet (original §10 Feedback) | `ui-ux-pillars` SKILL.md §10 (original §10) | adopted |
| P50 | One filled button or FAB for the main action; low-priority actions go to menus or icon buttons; cards hold one topic | `ui-ux-pillars` SKILL.md §9, buttons and cards bullets (original §10 Buttons, FAB and cards) | `ui-ux-pillars` SKILL.md §10 (original §10) | adopted |
| P51 | Onboarding is optional, fast and taught by doing; context tips over one long flow | L50 | `ui-ux-pillars` references/apple-hig.md (original §11) | adopted |
| P52 | Data entry asks only what the system cannot supply; Next stays disabled until the required data is present | L50 | `ui-ux-pillars` references/apple-hig.md (original §11) | adopted |
| P53 | Loading shows placeholders at once and keeps the app usable | L50 | `ui-ux-pillars` references/apple-hig.md (original §11) | adopted |
| P54 | Drag and drop moves within a container and copies across containers; prefer undo | L51 | `ui-ux-pillars` references/apple-hig.md (original §11) | adopted |
| P55 | An account is required only when the core needs it; account deletion must be possible in the app | L51 | `ui-ux-pillars` references/apple-hig.md (original §11) | adopted |
| P56 | Help is tied to the task; a tip is one or two sentences, not promotional, shown to those who can use it | L51 | `ui-ux-pillars` references/apple-hig.md (original §11) | adopted |
| P57 | Undo describes its result and uses the standard symbol; standard gestures are not redefined | L52 | `ui-ux-pillars` references/apple-hig.md (original §12) | adopted |
| P58 | Global settings stay in the system settings; the app's settings area holds general, rarely changed options | L52 | `ui-ux-pillars` references/apple-hig.md (original §12) | adopted |
| P59 | Request notification permission first; pick the lowest interruption level the information needs | L53 | `ui-ux-pillars` references/apple-hig.md (original §12) | adopted |
| P60 | Sharing uses the system sheet; permission phrases are short and custom choices are few | L54 | `ui-ux-pillars` references/apple-hig.md (original §12) | adopted |
| P61 | Haptics are short and tied to discrete events; overuse is tested with people | L55 | `ui-ux-pillars` references/apple-hig.md (original §13) | adopted |
| P62 | Search history, if shown, can be cleared; suggestions are personalised from earlier searches | L55 | `ui-ux-pillars` references/apple-hig.md (original §13) | adopted |
| P63 | The app saves and restores context at any time; no notification for a task the person can check on return | L56 | `ui-ux-pillars` references/apple-hig.md (original §13) | adopted |
| P64 | Menu labels are short (no articles); an unavailable item is dimmed, not removed; an ellipsis marks input needed | L57 | `ui-ux-pillars` references/apple-hig.md (original §14) | adopted |
| P65 | Pop-up button for one exclusive choice from a flat list; pull-down for actions, multi-select or submenus | L57 | `ui-ux-pillars` references/apple-hig.md (original §14) | adopted |
| P66 | A stepper shows no value; pair it with a field when values vary widely; a slider's minimum is leading | L58 | `ui-ux-pillars` references/apple-hig.md (original §14) | adopted |
| P67 | Page controls only for ordered pages; hierarchical navigation uses a sidebar or split view | L58 | `ui-ux-pillars` references/apple-hig.md (original §14) | adopted |
| P68 | Every important action has more than one way to perform it; custom gestures are never the only path | L59 | `ui-ux-pillars` references/apple-hig.md (original §14) | adopted |
| P69 | Keep the status bar readable; controls must not show through it | L60 | `ui-ux-pillars` references/apple-hig.md (original §15) | adopted |
| P70 | Tab views hold only related, self-contained panes; tab labels are short nouns; no pop-up for tab switching | L61 | `ui-ux-pillars` references/apple-hig.md (original §15) | adopted |
| P71 | Collections use the standard row or grid; text goes in a table | L62 | `ui-ux-pillars` references/apple-hig.md (original §15) | adopted |
| P72 | Boxes stay small relative to their container and do not nest | L62 | `ui-ux-pillars` references/apple-hig.md (original §15) | adopted |
| P73 | Full-screen modes let the person choose when to exit; media pauses on exit | L62 | `ui-ux-pillars` references/apple-hig.md (original §15) | adopted |
| P74 | Contrast meets WCAG or APCA for text and icons; a thin weight gets a larger size | L63 | `ui-ux-pillars` references/apple-hig.md (original §16) | adopted |
| P75 | Button and link labels are verbs; no "Click here"; no cleverness in labels | L64 | `ui-ux-pillars` references/apple-hig.md (original §16) | adopted |
| P76 | Request only the data a feature needs, in context; purpose strings are active sentences with how and why | L65 | `ui-ux-pillars` references/apple-hig.md (original §16) | adopted |
| P77 | If context does not explain a permission request, a custom screen comes before the system alert | L65 | `ui-ux-pillars` references/apple-hig.md (original §16) | adopted |
| P78 | Toolbars define overflow items as width shrinks; a tab bar only navigates | L66 | `ui-ux-pillars` references/apple-hig.md (original §16) | adopted |
| P79 | Standard keyboard shortcuts are not repurposed; launch screens carry no text or branding | L67 | `ui-ux-pillars` references/apple-hig.md (original §16) | adopted |
| P80 | Scrollability is made apparent; custom scrolling keeps the elastic behaviour | L68 | `ui-ux-pillars` references/apple-hig.md (original §17) | adopted |
| P81 | Automatic scrolling reveals only what is needed (selection, insertion point) | L68 | `ui-ux-pillars` references/apple-hig.md (original §17) | adopted |
| P82 | An image view only displays; a tappable image is a button; icons are symbols | L70 | `ui-ux-pillars` references/apple-hig.md (original §17) | adopted |
| P83 | Disclosure hides advanced options by default and states its collapsed or expanded state | L71 | `ui-ux-pillars` references/apple-hig.md (original §18) | adopted |
| P84 | Popovers hold a few related tasks; a warning uses an alert; no popovers in compact layouts | L72 | `ui-ux-pillars` references/apple-hig.md (original §18) | adopted |
| P85 | The primary role goes to the likely non-destructive choice, never to a destructive action | L74 | `ui-ux-pillars` references/apple-hig.md (original §19) | adopted |
| P86 | Alert titles say what happened and why; button titles name the action, not "OK" | L75 | `ui-ux-pillars` references/apple-hig.md (original §19) | adopted |
| P87 | Destructive style only for actions the person did not deliberately choose | L75 | `ui-ux-pillars` references/apple-hig.md (original §19) | adopted |
| P88 | One sheet at a time; a sheet offers a dismissal path that does not rely only on Done | L76 | `ui-ux-pillars` references/apple-hig.md (original §19) | adopted |
| P89 | Checkbox for hierarchical settings; radio buttons for more than two exclusive options | L77 | `ui-ux-pillars` references/apple-hig.md (original §19) | adopted |
| P90 | Badges only for critical information; a user-customised tab bar defaults to five or fewer | L78 | `ui-ux-pillars` references/apple-hig.md (original §20) | adopted |
| P91 | Search starts with a broad scope; tokens are paired with suggestions | L79 | `ui-ux-pillars` references/apple-hig.md (original §20) | adopted |
| P92 | Confirm only significant completions; always say why a command cannot run | L80 | `ui-ux-pillars` references/apple-hig.md (original §20) | adopted |
| P93 | Support Dynamic Type by stacking views and growing rows; never crop text | L81 | `ui-ux-pillars` references/apple-hig.md (original §20) | adopted |
| P94 | Layout follows the space available (size class), not the device type or orientation; the same functionality at every size | L82 | `ui-ux-pillars` references/apple-hig.md (original §21) | adopted |
| P95 | Respect the safe area; no controls or critical information at the bottom edge of a macOS window | L82 | `ui-ux-pillars` references/apple-hig.md (original §21) | adopted |
| P96 | Supplementary content goes in an adjacent window or panel, not in a control overlay | L82 | `ui-ux-pillars` references/apple-hig.md (original §21) | adopted |
| P97 | Button limits in small layouts: at most three glyph buttons or two text buttons in a row | L82 | `ui-ux-pillars` references/apple-hig.md (original §21) | adopted |
| P98 | Switch from indeterminate to determinate once the duration is known; never switch between spinner and bar | L83 | `ui-ux-pillars` references/apple-hig.md (original §22) | adopted |
| P99 | Avoid vague progress text such as "loading"; a spinner is not labelled | L83 | `ui-ux-pillars` references/apple-hig.md (original §22) | adopted |
| P100 | Refresh controls complement automatic updates; people do not start every update | L83 | `ui-ux-pillars` references/apple-hig.md (original §22) | adopted |
| P101 | Text fields choose clipping on purpose; the keyboard type matches the input | L84 | `ui-ux-pillars` references/apple-hig.md (original §22) | adopted |
| P102 | Compact date picker when space is tight; a list of options is preferred to typed text where possible | L84, L85 | `ui-ux-pillars` references/apple-hig.md (original §22) | adopted |
| P103 | Short lists limit their rows; detail views stay short when people move between them | L86 | `ui-ux-pillars` references/apple-hig.md (original §22) | adopted |
| P104 | Notification bodies do not repeat the app name or icon; sound is never the only signal | L87 | `ui-ux-pillars` references/apple-hig.md (original §23) | adopted |
| P105 | Notification actions are short title-case terms, never only "open the app", and non-destructive when possible | L87 | `ui-ux-pillars` references/apple-hig.md (original §23) | adopted |
| P106 | Badges show only unread counts; badging is never the only way to show important information | L87 | `ui-ux-pillars` references/apple-hig.md (original §23) | adopted |
| P107 | Critical information is never only in a short look or a badge | L87 | `ui-ux-pillars` references/apple-hig.md (original §23) | adopted |
| P108 | Information is never carried by colour alone; audio and video get text alternatives; people customise text size and motion | L88, L89 | `ui-ux-pillars` references/apple-hig.md (original §24) | adopted |
| P109 | Permissions are requested when the feature needs them, with the reason shown in that context | L89 | `ui-ux-pillars` references/apple-hig.md (original §24) | adopted |
| P110 | Touch targets keep a platform minimum; the game guidance gives 44x44 pt as the iOS default | L89 | `ui-ux-pillars` references/apple-hig.md (original §24) | adopted |
| P111 | Focus ring for text fields, highlight for list rows; hide the focus indicator when the focused item disappears | L90 | `ui-ux-pillars` references/apple-hig.md (original §25) | adopted |
| P112 | Action labels: title-case verb, present tense, no articles, three words at most | L91 | `ui-ux-pillars` references/apple-hig.md (original §25) | adopted |
| P113 | Apple Pencil marks on touch with no mode; hover previews only, never hover actions | L92 | `ui-ux-pillars` references/apple-hig.md (original §25) | adopted |
| P114 | Double tap and squeeze never run destructive actions | L92 | `ui-ux-pillars` references/apple-hig.md (original §25) | adopted |
| P115 | A modifier key gives the same result with touch and pointer | L93 | `ui-ux-pillars` references/apple-hig.md (original §26) | adopted |
| P116 | Pointer effects are the system ones for standard elements; no decorative pointer effects or instructional pointer text | L93 | `ui-ux-pillars` references/apple-hig.md (original §26) | adopted |
| P117 | Hit regions add about 12 pt (bezel) or 24 pt (no bezel) of padding | L93 | `ui-ux-pillars` references/apple-hig.md (original §26) | adopted |
| P118 | No app-only appearance setting; the app follows the system light or dark mode | L96 | `ui-ux-pillars` references/apple-hig.md (original §27) | adopted |
| P119 | Text contrast at least 4.5:1, and 7:1 for custom small text | L96 | `ui-ux-pillars` references/apple-hig.md (original §27) | adopted |
| P120 | Accent colour used sparingly, for primary actions and status | L97 | `ui-ux-pillars` references/apple-hig.md (original §27) | adopted |
| P121 | Branding never takes space from content; no Apple trademarks in the app name | L97 | `ui-ux-pillars` references/apple-hig.md (original §27) | adopted |
| P122 | Use standard components so they mirror in right-to-left; flip progress controls and reverse progress numerals, never the digits | L98 | `ui-ux-pillars` references/apple-hig.md (original §28) | adopted |
| P123 | Flip icons that show text direction or forward motion; never flip photos, logos or universal signs | L98 | `ui-ux-pillars` references/apple-hig.md (original §28) | adopted |
| P124 | Align text to its reading direction; one alignment for all list items | L98 | `ui-ux-pillars` references/apple-hig.md (original §28) | adopted |
| P125 | Plain words; technical terms defined or avoided; "we" refers to the product only | L99 | `ui-ux-pillars` references/apple-hig.md (original §29) | adopted |
| P126 | No gendered wording or avatars; inclusive options when gender must be known | L99 | `ui-ux-pillars` references/apple-hig.md (original §29) | adopted |
| P127 | Security questions use universal prompts, not culture-specific ones | L99 | `ui-ux-pillars` references/apple-hig.md (original §29) | adopted |
| P128 | Internationalise before translating; colour meanings are checked per locale | L99 | `ui-ux-pillars` references/apple-hig.md (original §29) | adopted |
| P129 | Motion and nearby data are collected only for a tangible benefit, with the reason in the permission copy | L100 | `ui-ux-pillars` references/apple-hig.md (original §30) | adopted |
| P130 | A nearby interaction is never the only way to finish a task | L100 | `ui-ux-pillars` references/apple-hig.md (original §30) | adopted |
| P131 | Bitmap images are delivered at each scale factor the platform uses; vectors are preferred where possible | L102 | `ui-ux-pillars` references/apple-hig.md (original §31) | adopted |
| P132 | Essential content stays in the safe zone of a cropped or scaled image | L102 | `ui-ux-pillars` references/apple-hig.md (original §31) | adopted |
| P133 | An icon's variant shows its state: slash for unavailable, fill for selected | L103 | `ui-ux-pillars` references/apple-hig.md (original §32) | adopted |
| P134 | Variable colour shows change, not depth; check the rendering mode in each context | L103 | `ui-ux-pillars` references/apple-hig.md (original §32) | adopted |
| P135 | Custom icons carry an accessibility label; animations only when they say something | L103 | `ui-ux-pillars` references/apple-hig.md (original §32) | adopted |
| P136 | Shortcuts cover the most common tasks in order of importance; critical information is in the spoken text too | L107 | `ui-ux-pillars` references/apple-hig.md (original §33) | adopted |
| P137 | Snippets stay under 400 pt and deep-link to the app for detail | L106 | `ui-ux-pillars` references/apple-hig.md (original §33) | adopted |
| P138 | Controls update when their state changes; sensitive title and value are hidden on a locked device | L108 | `ui-ux-pillars` references/apple-hig.md (original §33) | adopted |
| P139 | Actions that affect security require authentication, including when started from a control | L108 | `ui-ux-pillars` references/apple-hig.md (original §33) | adopted |
| P140 | A widget shows one simple idea tied to the app's main purpose, with dynamic content | L109 | `ui-ux-pillars` references/apple-hig.md (original §34) | adopted |
| P141 | Text in a widget is 11 pt or larger and never rasterised | L109 | `ui-ux-pillars` references/apple-hig.md (original §34) | adopted |
| P142 | Widget margins are 16 pt (11 pt for grouped content) | L109 | `ui-ux-pillars` references/apple-hig.md (original §34) | adopted |
| P143 | A widget interaction deep-links to the exact content; few large targets | L109 | `ui-ux-pillars` references/apple-hig.md (original §34) | adopted |
| P144 | Full-colour images in widgets only for media content | L109 | `ui-ux-pillars` references/apple-hig.md (original §34) | adopted |
| P145 | Show when a widget's data was last updated if people check it more often than it refreshes | L109 | `ui-ux-pillars` references/apple-hig.md (original §34) | adopted |
| P146 | Live Activities only for tasks with a clear start and end; end them when the task ends | L110 | `ui-ux-pillars` references/apple-hig.md (original §35) | adopted |
| P147 | Lock Screen and Always-On views show an innocuous summary of sensitive data | L110 | `ui-ux-pillars` references/apple-hig.md (original §35) | adopted |
| P148 | At most one interactive element in a Live Activity; the app offers a control to turn it off | L110 | `ui-ux-pillars` references/apple-hig.md (original §35) | adopted |
| P149 | Compact and minimal views fit a 28 pt circle; abbreviations or graphics replace long text | L110 | `ui-ux-pillars` references/apple-hig.md (original §35) | adopted |
| P150 | Live Activities are updated only when the content changes; alerts only for updates that need attention | L110 | `ui-ux-pillars` references/apple-hig.md (original §35) | adopted |
| P151 | Body text is at least 12 sp and uses scalable units | L118 | `ui-ux-pillars` references/material-android.md (original §36) | adopted |
| P152 | Contrast is 4.5:1 for text and 3:1 for surfaces and elements | L118 | `ui-ux-pillars` references/material-android.md (original §36) | adopted |
| P153 | Touch areas are at least 48 dp even when the visual element is smaller | L118 | `ui-ux-pillars` references/material-android.md (original §36) | adopted |
| P154 | Every gesture-based action has a button or accessibility action | L118 | `ui-ux-pillars` references/material-android.md (original §36) | adopted |
| P155 | Status and navigation bars are transparent or translucent, with insets so content is not covered | L119 | `ui-ux-pillars` references/material-android.md (original §37) | adopted |
| P156 | Layout uses an 8 dp grid; icons and small elements use 4 dp | L120 | `ui-ux-pillars` references/material-android.md (original §37) | adopted |
| P157 | Sizes are in dp and text in sp, never pixels | L120 | `ui-ux-pillars` references/material-android.md (original §37) | adopted |
| P158 | Images and surfaces use the recommended aspect ratios (16:9, 3:2, 4:3, 1:1, 3:4, 2:3) | L120 | `ui-ux-pillars` references/material-android.md (original §37) | adopted |
| P159 | Layout decisions start from window class width; no portrait-only lock | L121 | `ui-ux-pillars` references/material-android.md (original §38) | adopted |
| P160 | Content width is capped; components change presentation instead of stretching | L121 | `ui-ux-pillars` references/material-android.md (original §38) | adopted |
| P161 | Navigation bar for three to five destinations; rail on large screens, never a bottom bar there | L122 | `ui-ux-pillars` references/material-android.md (original §38) | adopted |
| P162 | Predictive back shows the destination and can be cancelled; the app keeps an 8 dp margin in custom animations | L123 | `ui-ux-pillars` references/material-android.md (original §38) | adopted |
| P163 | Settings respect system choices and accessibility; subscreens for 15 or more settings | L124 | `ui-ux-pillars` references/material-android.md (original §38) | adopted |
| P164 | Setting labels are brief, start with the key word, avoid negatives, and use impersonal nouns | L124 | `ui-ux-pillars` references/material-android.md (original §38) | adopted |
| P165 | Tap targets are kept out of the system inset areas (gesture navigation) | L125 | `ui-ux-pillars` references/material-android.md (original §39) | adopted |
| P166 | Critical UI is inset from display cutouts | L125 | `ui-ux-pillars` references/material-android.md (original §39) | adopted |
| P167 | Permissions are primed at the moment of need, with the reason shown | L126 | `ui-ux-pillars` references/material-android.md (original §39) | adopted |
| P168 | Onboarding asks only for critical information and prefers a short welcome | L126 | `ui-ux-pillars` references/material-android.md (original §39) | adopted |
| P169 | A notification has at most three expanded actions; no action repeats the tap | L127 | `ui-ux-pillars` references/material-android.md (original §39) | adopted |
| P170 | Notifications ask for permission first and are not used for cross-promotion or as the main channel | L127 | `ui-ux-pillars` references/material-android.md (original §39) | adopted |
| P171 | Notification titles are up to 30 characters and do not repeat the app name; text is up to 40 characters | L127 | `ui-ux-pillars` references/material-android.md (original §39) | adopted |
| P172 | Password requirements are shown up front; passwords are never pre-filled on reset | L126 | `ui-ux-pillars` references/material-android.md (original §39) | adopted |
| P173 | A foreground service notification cannot be dismissed and has a stop action | L127 | `ui-ux-pillars` references/material-android.md (original §39) | adopted |
| P174 | Colour is never the only signal (red and green); one meaning per colour; a vibrant primary only for the main action | L128 | `ui-ux-pillars` references/material-android.md (original §40) | adopted |
| P175 | Help sits in secondary navigation with the standard labels | L130 | `ui-ux-pillars` references/material-android.md (original §40) | adopted |
| P176 | Passkeys are the default sign-in, offered at account creation, recovery, after password sign-in and in settings | L131 | `ui-ux-pillars` references/material-android.md (original §40) | adopted |
| P177 | Compact margins are 16 dp; body content and actions stay inside the margins and system bar insets | L134 | `ui-ux-pillars` references/material-android.md (original §41) | adopted |
| P178 | Build containers first, then content; cards for highlights, whitespace or dividers elsewhere | L134 | `ui-ux-pillars` references/material-android.md (original §41) | adopted |
| P179 | Use a baseline grid for spacing units; avoid over-fine grids | L134 | `ui-ux-pillars` references/material-android.md (original §41) | adopted |
| P180 | Honour display cutouts, edge-to-edge insets, the keyboard and system bars in every layout | L132 | `ui-ux-pillars` references/material-android.md (original §41) | adopted |
| P181 | On compact screens, list-detail shows either the list or the detail | L135 | `ui-ux-pillars` references/material-android.md (original §42) | adopted |
| P182 | Supporting content uses bottom sheets, a pane on large screens; WebViews only when a browser is not enough | L135 | `ui-ux-pillars` references/material-android.md (original §42) | adopted |
| P183 | Never permanently hide system bars on a personal device; tap reveals the controls | L136 | `ui-ux-pillars` references/material-android.md (original §42) | adopted |
| P184 | Text and controls over media sit on a scrim | L136 | `ui-ux-pillars` references/material-android.md (original §42) | adopted |
| P185 | Use vector formats first; icons carry built-in padding for a 48 dp touch area | L137 | `ui-ux-pillars` references/material-android.md (original §43) | adopted |
| P186 | Do not lock the app to portrait; support landscape and folded or tabletop postures | L138 | `ui-ux-pillars` references/material-android.md (original §43) | adopted |
| P187 | Follow the system light, dark, dynamic and contrast settings; keep a custom fallback theme | L139 | `ui-ux-pillars` references/material-android.md (original §43) | adopted |
| P188 | Do not lock the app to the light theme | L139 | `ui-ux-pillars` references/material-android.md (original §43) | adopted |
| P189 | Live updates only for finite, user-started tasks with a clear end | L140 | `ui-ux-pillars` references/material-android.md (original §44) | adopted |
| P190 | A widget has one primary use case and a preview that matches its size | L141, L142 | `ui-ux-pillars` references/material-android.md (original §44) | adopted |
| P191 | Widgets are adaptive, not fixed squares; they support the dark theme | L141, L142 | `ui-ux-pillars` references/material-android.md (original §44) | adopted |
| P192 | Widget configuration does not cancel the add when unfinished; an empty state is shown | L142 | `ui-ux-pillars` references/material-android.md (original §44) | adopted |
| P193 | Picture-in-picture hides the UI and keeps playback going; minimal UI; swipe down removes it | L143 | `ui-ux-pillars` references/material-android.md (original §44) | adopted |
| P194 | Primary navigation has five items or fewer on parent views; secondary items move to the top app bar | L145 | `ui-ux-pillars` references/material-android.md (original §45) | adopted |
| P195 | Cross-platform translation: sheets become full-screen dialogs or bottom sheets, alerts become system dialogs | L145 | `ui-ux-pillars` references/material-android.md (original §45) | adopted |
| P196 | Each platform keeps its own colour, type, icons and motion; a one-sheet style guide is the shared source | L145 | `ui-ux-pillars` references/material-android.md (original §45) | adopted |
| P197 | Spacing uses multiples of 4 px; space groups content instead of dividers | L146 | `ui-ux-pillars` references/fluent-canonical.md (original §46) | adopted |
| P198 | Breakpoints and size classes drive reposition and resize; the layout reflows without horizontal scroll at zoom | L146, L147 | `ui-ux-pillars` references/fluent-canonical.md (original §46) | adopted |
| P199 | Text contrast 4.5:1; large text and interactive or non-text elements 3:1 | L147 | `ui-ux-pillars` references/fluent-canonical.md (original §46) | adopted |
| P200 | Focus follows a Z order and is not lost when a temporary UI closes | L147 | `ui-ux-pillars` references/fluent-canonical.md (original §46) | adopted |
| P201 | Canonical and Microsoft both target WCAG 2.1 AA | L147, L148 | `ui-ux-pillars` references/fluent-canonical.md (original §46) | adopted |
| P202 | Design for the app window width, not the physical screen; three width classes (below 640, 641–1,007, 1,008 and above) | L151 | `ui-ux-pillars` references/fluent-canonical.md (original §47) | adopted |
| P203 | Responsive techniques: reposition, resize, reflow, show or hide metadata, rearchitect | L152 | `ui-ux-pillars` references/fluent-canonical.md (original §47) | adopted |
| P204 | On small windows show the minimum metadata; more detail on larger windows | L152 | `ui-ux-pillars` references/fluent-canonical.md (original §47) | adopted |
| P205 | One primary button per layout for the most important action | L157 | `ui-ux-pillars` references/fluent-canonical.md (original §48) | adopted |
| P206 | A button's accessible label starts with the same word as its visible label; icon-only buttons are labelled | L157 | `ui-ux-pillars` references/fluent-canonical.md (original §48) | adopted |
| P207 | FABs briefly disappear when people move between tabs | L157 | `ui-ux-pillars` references/fluent-canonical.md (original §48) | adopted |
| P208 | Progress indicators only for work longer than a second; shimmer for known-structure content | L158 | `ui-ux-pillars` references/fluent-canonical.md (original §48) | adopted |
| P209 | Do not switch the indicator type for the same activity; labels for screen readers are short and without a full stop | L158 | `ui-ux-pillars` references/fluent-canonical.md (original §48) | adopted |
| P210 | A circle is one person; a square is a group; an overflow avatar shows the hidden count | L159, L160 | `ui-ux-pillars` references/fluent-canonical.md (original §48) | adopted |
| P211 | A shimmer mirrors the consistent structure of the content and is not used for long loads | L161 | `ui-ux-pillars` references/fluent-canonical.md (original §48) | adopted |
| P212 | Segmented controls select within a view and never trigger actions or navigation; five segments at most on a phone | L163 | `ui-ux-pillars` references/fluent-canonical.md (original §49) | adopted |
| P213 | Placeholder text is a hint, never required information; helper text states the format | L164 | `ui-ux-pillars` references/fluent-canonical.md (original §49) | adopted |
| P214 | Tooltips are plain, non-essential hints; card nudges are dismissible and never show status | L171, L172 | `ui-ux-pillars` references/fluent-canonical.md (original §49) | adopted |
| P215 | Shimmers and animated indicators respect Reduce Motion | L168 | `ui-ux-pillars` references/fluent-canonical.md (original §49) | adopted |
| P216 | Content spacing: 8 epx between buttons, 12 epx between a control and its label, 16 epx to an expander | L173 | `ui-ux-pillars` references/fluent-canonical.md (original §49) | adopted |
| P217 | Colour alone never carries meaning; errors have text | L174 | `ui-ux-pillars` references/vanilla-web.md (original §50) | adopted |
| P218 | Focus is visible, never trapped; dialogs return focus to their trigger and close with Escape | L174 | `ui-ux-pillars` references/vanilla-web.md (original §50) | adopted |
| P219 | Button labels start with a verb and have three words or fewer | L175 | `ui-ux-pillars` references/vanilla-web.md (original §50) | adopted |
| P220 | Errors say what went wrong and give a verb-first fix, without blame | L175 | `ui-ux-pillars` references/vanilla-web.md (original §50) | adopted |
| P221 | Notification titles are verb phrases with no punctuation; bodies run 3–6 words per line | L175 | `ui-ux-pillars` references/vanilla-web.md (original §50) | adopted |
| P222 | Never hide needed information in a tooltip; a disabled control says why it is disabled | L179 | `ui-ux-pillars` references/vanilla-web.md (original §51) | adopted |
| P223 | Empty states cover no content, an empty result after an action, and an error, and each guides the next step | L179 | `ui-ux-pillars` references/vanilla-web.md (original §51) | adopted |
| P224 | Animations stop when reduced motion is requested; static changes are shorter than motion | L183 | `ui-ux-pillars` references/vanilla-web.md (original §51) | adopted |
| P225 | Interactive elements never nest inside other interactive elements | L179 | `ui-ux-pillars` references/vanilla-web.md (original §51) | adopted |
| P226 | A field with an error says so to assistive technology and in text, not only colour | L185 | `ui-ux-pillars` references/vanilla-web.md (original §52) | adopted |
| P227 | Sortable column headers are buttons that work with Enter and Space; small screens may show a card view | L185 | `ui-ux-pillars` references/vanilla-web.md (original §52) | adopted |
| P228 | One semantic set for statuses: negative, caution, positive, information | L186 | `ui-ux-pillars` references/vanilla-web.md (original §52) | adopted |
| P229 | Visually hidden content stays available to screen readers | L187 | `ui-ux-pillars` references/vanilla-web.md (original §52) | adopted |
| P230 | Keyboard focus ring only in keyboard highlight mode | pillar_ui `lib/src/widgets/focus_ring.dart` (project code, not a published standard) | `ui-ux-pillars` SKILL.md §3 Focus | partial |
| P231 | Shortcuts use Alt+digit and do not collide with browser or OS keys | project app code; L191 | `ui-ux-pillars` SKILL.md §3 Keyboard; `flutter-keyboard-shortcuts` | partial |
| P232 | HeroController is checked per navigator for nested or shell routes | project app code; L192 | `ui-ux-pillars` SKILL.md §6; `flutter-go-router-navigation` | partial |
| P233 | Semantics expose state (button, selected, expanded) as well as label | L193 | `ui-ux-pillars` SKILL.md §3 Screen readers; `a11y-audit` | partial |
| P234 | Custom tap targets with a fixed size reach the platform minimum (48 dp Android, 44 pt iOS) and carry a name | L118, L89 | `ui-ux-pillars` SKILL.md §3 Touch targets | adopted |
| P235 | Test cadence: developer agents implement, write tests and commit without running them; L2 full gate once per integration of worktree branches, L3 on the final head before ready; the never-skipped list runs at L2 | L194, L195, L196, L197, L198, L199; internal, adapted (no source defines it for LLM agents) | `verify-delivery` (Gate levels); `template/AGENTS.md` | proposed |
| P236 | Text at 200% wraps; a title may truncate only if its full text is shown elsewhere on the screen | project dry run (bible_with_me) | `ui-ux-pillars` SKILL.md §3 Text scale | internal |
| P237 | Ctrl+letter shortcuts collide with browser shortcuts on Web; a bare key must not take text input | project dry run (bible_with_me) | `ui-ux-pillars` SKILL.md §3 Keyboard | internal |
| P238 | A busy control keeps its accessible name | project dry run (bible_with_me) | `ui-ux-pillars` SKILL.md §4 States | internal |
| P239 | A disabled icon-only control says why, or the list edge makes the reason obvious | project dry run (SDK) | `ui-ux-pillars` SKILL.md §4 States | internal |
| P240 | A published package may ship strings only when the caller can override them | project dry run (SDK) | `ui-ux-pillars` SKILL.md §5 Public API | internal |
| P241 | A text button used as a control has a visible affordance | project dry run (SDK) | `ui-ux-pillars` SKILL.md §7 #6 | internal |

**Corrections applied (2026-11-30):** P03 now gives two panes at large and three at extra-large (M3); P09 marks 3.3.1 and 3.3.7 as level A.

**Corrections applied (2026-12-01):** the Apple "one-third to two-thirds" split ratio was removed from `ui-ux-pillars` SKILL.md §1 (original §1) (the HIG page was not opened and the search snippets gave no ratio, so it is P33 `NOT VERIFIED`); drawer, collapsible sidebar and resizable panes were added as P29 to P31, and focus-not-obscured as P32. Read in full on 2026-12-01: L31, L32, L35, L36. Later the same day, read via Chrome: L33 (Apple split views and sidebars) and L34 (M3 navigation drawer). L34 showed that M3 deprecates the drawer in favour of the expanded rail and says not to combine a drawer with a navigation bar; P29 and the skill were corrected to match. Only the M2 page and the M3 rail page body remain unread.
