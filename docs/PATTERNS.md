# Patterns registry

Patterns that the skills should follow, each tied to its sources in [LITERATURE.md](LITERATURE.md) and to the skill where it applies.

**Status**:
- `adopted`: written in the skill now. The skill may still need a correction; see the `Note` below the table.
- `partial`: written in some of the places it applies to.
- `proposed`: agreed as a gap, not yet written.
- `internal`: a decision of this project, not from literature.

| ID | Pattern | Sources | Applies to | Status |
|---|---|---|---|---|
| P01 | Design the phone (compact) layout first; wider layouts add panes and never change what a screen does | L18, L03 | `ui-ux-pillars` §1, `flutter-design-system` rule 3 | adopted |
| P02 | Choose layout by the width the widget gets, not orientation or device type | L03 | `ui-ux-pillars` §1 | adopted |
| P03 | Pane count by breakpoint: compact 1; medium 1 (2 only for low-density content); expanded 1–2; large 1–2; extra-large 1–3. List-detail at expanded and above | L03 | `ui-ux-pillars` §1 | adopted (corrected) |
| P04 | Route drives the main pane; side panes are UI state (provider), not routes | internal (Symmetris backlog item, 2026-10-03) | `ui-ux-pillars` §1 | adopted |
| P05 | One widget tree across breakpoints: show or hide, never swap `Row` and `Column` branches | internal (`EquipesShell` lesson) | `ui-ux-pillars` §1, `flutter-design-system` rule 3 | adopted |
| P06 | Never show the same live content in two panes | internal | `ui-ux-pillars` §1 | adopted |
| P07 | Check each screen against Nielsen's ten heuristics, marked PASS, FAIL or NOT VERIFIED | L01 | `ui-ux-pillars` §7, `ui-handoff-spec` | adopted |
| P08 | Status feedback by time: under 1 s optional; from 1 s progress; from 10 s progress with an estimate or cancel | L04 | `ui-ux-pillars` §4 | adopted |
| P09 | Accessibility checked against WCAG 2.2 AA criteria, with level A items marked as A; platform target stated separately | L02 | `a11y-audit` | adopted (corrected) |
| P10 | Five users per research round, then iterate; one round is not proof of completeness | L05, L06 | `ui-handoff-spec` | adopted |
| P11 | Utility and desirability checked before design, with reaction cards after build | L07, L08, L09 | `ux-desirability-utility` | adopted |
| P12 | Performance budget set before building; mobile-only test profile first | L10, L11 | `ui-ux-pillars` §8 | adopted |
| P13 | Skill description says what the skill does and when to use it, in the third person, under 1,024 characters | L15 | every `SKILL.md`; validator warning not yet written | adopted (validator warnings at zero) |
| P14 | Each change to a skill is measured on fixed cases before and after (evaluation first: three scenarios and a baseline), not judged by reading | L15, L14 | skills with a behaviour contract (design, security, review) | proposed (cases written in `evals/`; not run by owner decision on 2026-11-30, cost) |
| P15 | Long skills: keep the hard rules and the procedure near the top, and put long reference material in separate files | L12, L15 | skills over 150 lines (`humanizer`, `security-audit`, `find-skills`) | proposed |
| P16 | Pair each "never" with what to do instead ("write in flowing prose paragraphs", not "do not use markdown") | L17 | the 10 skills with "Never" or "Do not" lines | partial (own skills reviewed, safety limits kept; derived and inspired skills unchanged) |
| P17 | Use tags to separate instructions, examples and data when a skill injects data | L16 | skills that receive external text | proposed (effect on Markdown skills not verified) |
| P18 | Reasoning steps are written as a procedure; their gain on small local models is not assumed | L13 | `local-llama-bridge`, `root-cause-debug` | proposed (small-model gain not verified) |
| P19 | Across breakpoints, decide five things for each view: reveal, divide, resize, reposition, swap; keep 40–60 characters per line | L03 | `ui-ux-pillars` §1 | adopted |
| P20 | Match the specificity of a skill to how fragile the task is: text guidance for variable tasks, exact scripts for fragile ones | L15 | every skill that runs a sequence (`verify-delivery`, `backlog-items`) | proposed |
| P21 | Fragile operations use validate, fix, repeat loops: a validator runs before the next step, and its errors name the fix | L15 | skills that change files or state (`backlog-items`, `localization-check`) | proposed |
| P22 | Give one default and one escape hatch, not a list of options | L15 | design and tooling skills that list alternatives | proposed |
| P23 | Keep examples relevant and varied (3–5), wrapped so they are not mistaken for instructions | L17, L16 | skills with output formats (`ux-copy-ptbr`, `bdd-spec-writer`) | partial (examples in `a11y-audit`, `ui-handoff-spec`, `ux-copy-ptbr`; other output formats pending) |
| P24 | Skill files reference other files one level deep from SKILL.md; files over 100 lines start with a table of contents | L15 | skills with references (`docling`, `flutter-security`) | adopted (validator rule; docling and flutter-security fixed) |
| P25 | Explain the reason behind each rule, so the model can generalise it | L17 | every rule list with bare "never" | partial (own skills reviewed, safety limits kept; derived and inspired skills unchanged) |
| P26 | Shared state is the backlog item and the handoff, not the chat; the receiver reads `DECISIONS` before acting | L19, L20 | `template/AGENTS.md`, `README.md`, `TEAM.md`, architect agent | adopted |
| P27 | One agent by default; specialists only for a named trigger, recorded in the handoff; QA and reviewer keep separate contexts | L19, L21 | `template/AGENTS.md` (recommendation, not enforced) | adopted (as a recommendation) |
| P28 | Measure cost per item (tokens, tool calls, time) before changing the default; a missing count is NOT VERIFIED, not zero | L19, L22 | `CALLS:` line in RETURN; `template/scripts/agents/token_cost.py` | partial (tool and `CALLS:` line exist; no execution records yet) |
| P29 | A hidden main navigation is less discoverable (desktop use: hidden 27%, visible 48%; L31): the bottom bar or rail keeps the main destinations visible at every width; on phones, up to 4 top-level links show visibly; a navigation drawer is for 5 or more primary destinations or 2+ hierarchy levels, and is never combined with a navigation bar (L34) | L31, L33, L34 | `ui-ux-pillars` §1 (navigation containers) | adopted |
| P30 | A collapsible sidebar collapses to icons with tooltips and accessible names, never to nothing | L31, L33 | `ui-ux-pillars` §1 (navigation containers) | adopted |
| P31 | A user-resizable splitter only when the user must set the ratio; the default is fixed proportions per breakpoint, with the separator role, arrow keys and minimum widths if it exists | L35, L32 | `ui-ux-pillars` §1 (navigation containers) | adopted (the WAI-ARIA pattern is still under review, see L35) |
| P32 | Overlays (drawer, sheet, sticky header, snackbar) leave the focused element at least partly visible | L36 | `ui-ux-pillars` §3 | adopted |
| P33 | Pane minimums and the default split are project choices, not Material or Apple numbers; Apple's one-third primary-pane default applies to tvOS only (L33) | L33, L02 | `ui-ux-pillars` §1 | adopted |
| P34 | A navigation bar holds 3 to 5 destinations, mobile and tablet only; more means a rail or drawer, fewer than 3 means tabs | L37, L38 | `ui-ux-pillars` §1 | adopted |
| P35 | A collapsed rail (3 to 7 items) is never hidden; compact windows always use a bar | L38 | `ui-ux-pillars` §1 | adopted |
| P36 | Tabs group related content at one level; navigation moves between distinct pages | L40 | `ui-ux-pillars` §1 | adopted |
| P37 | An app bar carries one primary action, two at most; more actions go into a toolbar, not an overflow menu | L40 | `ui-ux-pillars` §1 | adopted |
| P38 | Pick the component by message priority: snackbar for low priority, dialog or alert for blocking decisions; alerts never only inform | L41, L43 | `ui-ux-pillars` §9 | adopted |
| P39 | A choice among actions uses a bottom sheet (M3) or an action sheet (iOS), not a dialog or alert | L41, L43 | `ui-ux-pillars` §9 | adopted |
| P40 | Two opposing states use a switch or toggle; choosing from a list does not | L44 | `ui-ux-pillars` §9 | adopted |
| P41 | A context menu, or a hidden menu, is never the only path to an action; a visible overflow stays | L42, L44 | `ui-ux-pillars` §9 | adopted |
| P42 | One design system per screen; HIG rules are principles where Material is silent; Cupertino widgets are not the default | L44, L41 | `ui-ux-pillars` §9 | internal (decision for this stack) |
| P43 | Search starts as the person types, and the placeholder states the scope | L44, L42 | `ui-ux-pillars` §9 | adopted |
| P44 | Colour carries one meaning; roles keep a 3:1 contrast pair; custom components map to roles | L45, L47 | `ui-ux-pillars` §10 | adopted |
| P45 | Type uses the platform default and minimum sizes; thin weights get larger sizes | L45 | `ui-ux-pillars` §10 | adopted |
| P46 | Motion only where it serves the task; M3 Expressive physics motion is not promised in Flutter (listed as unavailable) | L46, L47 | `ui-ux-pillars` §10 | adopted |
| P47 | A modal presentation only when the content must block; a sheet holds a scoped, related task | L46 | `ui-ux-pillars` §10 | adopted |
| P48 | Picker, pull-down or list is chosen by the size of the choice set | L46 | `ui-ux-pillars` §10 | adopted |
| P49 | Feedback matches significance and uses more than one channel; passive for status, interrupting for data loss | L48 | `ui-ux-pillars` §10 | adopted |
| P50 | One filled button or FAB for the main action; low-priority actions go to menus or icon buttons; cards hold one topic | L49 | `ui-ux-pillars` §10 | adopted |
| P51 | Onboarding is optional, fast and taught by doing; context tips over one long flow | L50 | `ui-ux-pillars` §11 | adopted |
| P52 | Data entry asks only what the system cannot supply; Next stays disabled until the required data is present | L50 | `ui-ux-pillars` §11 | adopted |
| P53 | Loading shows placeholders at once and keeps the app usable | L50 | `ui-ux-pillars` §11 | adopted |
| P54 | Drag and drop moves within a container and copies across containers; prefer undo | L51 | `ui-ux-pillars` §11 | adopted |
| P55 | An account is required only when the core needs it; account deletion must be possible in the app | L51 | `ui-ux-pillars` §11 | adopted |
| P56 | Help is tied to the task; a tip is one or two sentences, not promotional, shown to those who can use it | L51 | `ui-ux-pillars` §11 | adopted |
| P57 | Undo describes its result and uses the standard symbol; standard gestures are not redefined | L52 | `ui-ux-pillars` §12 | adopted |
| P58 | Global settings stay in the system settings; the app's settings area holds general, rarely changed options | L52 | `ui-ux-pillars` §12 | adopted |
| P59 | Request notification permission first; pick the lowest interruption level the information needs | L53 | `ui-ux-pillars` §12 | adopted |
| P60 | Sharing uses the system sheet; permission phrases are short and custom choices are few | L54 | `ui-ux-pillars` §12 | adopted |
| P61 | Haptics are short and tied to discrete events; overuse is tested with people | L55 | `ui-ux-pillars` §13 | adopted |
| P62 | Search history, if shown, can be cleared; suggestions are personalised from earlier searches | L55 | `ui-ux-pillars` §13 | adopted |
| P63 | The app saves and restores context at any time; no notification for a task the person can check on return | L56 | `ui-ux-pillars` §13 | adopted |
| P64 | Menu labels are short (no articles); an unavailable item is dimmed, not removed; an ellipsis marks input needed | L57 | `ui-ux-pillars` §14 | adopted |
| P65 | Pop-up button for one exclusive choice from a flat list; pull-down for actions, multi-select or submenus | L57 | `ui-ux-pillars` §14 | adopted |
| P66 | A stepper shows no value; pair it with a field when values vary widely; a slider's minimum is leading | L58 | `ui-ux-pillars` §14 | adopted |
| P67 | Page controls only for ordered pages; hierarchical navigation uses a sidebar or split view | L58 | `ui-ux-pillars` §14 | adopted |
| P68 | Every important action has more than one way to perform it; custom gestures are never the only path | L59 | `ui-ux-pillars` §14 | adopted |
| P69 | Keep the status bar readable; controls must not show through it | L60 | `ui-ux-pillars` §15 | adopted |
| P70 | Tab views hold only related, self-contained panes; tab labels are short nouns; no pop-up for tab switching | L61 | `ui-ux-pillars` §15 | adopted |
| P71 | Collections use the standard row or grid; text goes in a table | L62 | `ui-ux-pillars` §15 | adopted |
| P72 | Boxes stay small relative to their container and do not nest | L62 | `ui-ux-pillars` §15 | adopted |
| P73 | Full-screen modes let the person choose when to exit; media pauses on exit | L62 | `ui-ux-pillars` §15 | adopted |
| P74 | Contrast meets WCAG or APCA for text and icons; a thin weight gets a larger size | L63 | `ui-ux-pillars` §16 | adopted |
| P75 | Button and link labels are verbs; no "Click here"; no cleverness in labels | L64 | `ui-ux-pillars` §16 | adopted |
| P76 | Request only the data a feature needs, in context; purpose strings are active sentences with how and why | L65 | `ui-ux-pillars` §16 | adopted |
| P77 | If context does not explain a permission request, a custom screen comes before the system alert | L65 | `ui-ux-pillars` §16 | adopted |
| P78 | Toolbars define overflow items as width shrinks; a tab bar only navigates | L66 | `ui-ux-pillars` §16 | adopted |
| P79 | Standard keyboard shortcuts are not repurposed; launch screens carry no text or branding | L67 | `ui-ux-pillars` §16 | adopted |
| P80 | Scrollability is made apparent; custom scrolling keeps the elastic behaviour | L68 | `ui-ux-pillars` §17 | adopted |
| P81 | Automatic scrolling reveals only what is needed (selection, insertion point) | L68 | `ui-ux-pillars` §17 | adopted |
| P82 | An image view only displays; a tappable image is a button; icons are symbols | L70 | `ui-ux-pillars` §17 | adopted |
| P83 | Disclosure hides advanced options by default and states its collapsed or expanded state | L71 | `ui-ux-pillars` §18 | adopted |
| P84 | Popovers hold a few related tasks; a warning uses an alert; no popovers in compact layouts | L72 | `ui-ux-pillars` §18 | adopted |

**Corrections applied (2026-11-30):** P03 now gives two panes at large and three at extra-large (M3); P09 marks 3.3.1 and 3.3.7 as level A.

**Corrections applied (2026-12-01):** the Apple "one-third to two-thirds" split ratio was removed from `ui-ux-pillars` §1 (the HIG page was not opened and the search snippets gave no ratio, so it is P33 `NOT VERIFIED`); drawer, collapsible sidebar and resizable panes were added as P29 to P31, and focus-not-obscured as P32. Read in full on 2026-12-01: L31, L32, L35, L36. Later the same day, read via Chrome: L33 (Apple split views and sidebars) and L34 (M3 navigation drawer). L34 showed that M3 deprecates the drawer in favour of the expanded rail and says not to combine a drawer with a navigation bar; P29 and the skill were corrected to match. Only the M2 page and the M3 rail page body remain unread.
