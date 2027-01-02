# Pillar 7: Accessibility for control rooms

Detail and procedure live in `a11y-audit`; this file adds what changes in a control room. Source: WCAG 2.2 (`w3.org/TR/WCAG22/`, fetched 2026-12-23, level A; one fetch covered about the first 100000 characters, so 2.5.8 text was **not** re-read here and is cited as in `ui-ux-pillars`). Thresholds read: 1.4.1 (A) colour not the only means; 1.4.3 (AA) text 4.5:1, large text 3:1; 1.4.11 (AA) UI components and graphical parts 3:1; 1.4.12 (AA) text spacing tolerance; 1.4.4 (AA) 200 % resize; 2.2.2 (A) pause/stop/hide for moving or auto-updating content over 5 s; 2.3.1 (A) no more than three flashes in one second.

| Id | Rule (testable) | Ev. |
|---|---|---|
| AX-1 | Contrast measured in light, dark and low-light modes: text 4.5:1, state markers, outlines and tracks 3:1 against their neighbours. | A |
| AX-2 | Colour-blind safe: every state is distinguishable in a protanopia/deuteranopia simulation and in greyscale, by marker and word. | A (1.4.1) |
| AX-3 | Text floor 12 px (12 px is a project choice for plant monitors, level C; WCAG sets no pixel minimum). Nothing smaller, including axis labels and units. | C |
| AX-4 | Auto-updating values and animations can be paused or frozen (2.2.2). An operator can freeze a display to read it; live control state still updates in the alarm list. | A |
| AX-5 | No flash above three per second; recommended slower blink for alarms with an off switch for the blink while keeping the marker. | A |
| AX-6 | Web renderer: roles and names on every control; alarm changes announced politely (not assertive for every update); a table equivalent exists for any chart; keyboard reaches every action; focus visible. | A (WCAG 4.1.2, 2.1.1, 2.4.7: cited, not re-read) |
| AX-7 | Terminal renderer: a `--simple` tier with ASCII only, no colour dependence, usable on a monochrome terminal and with a screen reader reading line by line; the state word is in the text. | C |
| AX-8 | Target size: touch 44 to 48 (see `ui-ux-pillars`), pointer targets at least 24 px (2.5.8 AA, not re-read). | B |
| AX-9 | Audio is never the only alarm channel, and a visual-only environment (muted room) is supported. | C |
| AX-10 | Language and units: the UI language, number format and time zone are declared; a language change does not change values. | C |
