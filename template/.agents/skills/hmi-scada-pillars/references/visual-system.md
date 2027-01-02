# Pillar 9: Visual system (colour, space, shape, type, surface, image, border, motion, tokens)

Go property by property. Each section has a checklist table: what to observe, and the pass/fail rule. "How to check in our stack" points to `SPECIFICS.md` (tokens file, gallery pages, tokens check); the numbers there are the project's, not the standard's.

Sources and levels: WCAG 2.2 (A; thresholds read 2026-12-23, see `accessibility-control-rooms.md`); ISA-101 grey-first and no-decoration ideas (B, from public summaries); ISA-101.01 clause 5.2.1.2 colour rules (B, from a summary); EEMUA 191 and ASM summaries (B; ASM text is member-confidential and was not used); Material 3 as a general reference for roles and elevation (B, not re-fetched this session); NUREG-0700 has colour and flashing sections (values not read). CSS tabular numerals (`font-variant-numeric`) and similar platform facts: not re-fetched, level B. Everything marked C is judgement.

## 9.1 Colour systems
| Observe | Pass when | Ev. |
|---|---|---|
| Background and normal objects | Neutral greys, mid-light or dark; no saturated colour in the normal state | B |
| Semantic palette size | One colour per semantic role; roles: alarm, bad, uncertain, stale, disabled, accent (selection/info). At most about 6 hues in total; extra hues need a written meaning | C |
| Role per state | alarm, bad, uncertain, stale are distinguishable from each other in greyscale and for colour-blind users (marker and word) | A (WCAG 1.4.1); B (ISA-101.01 5.2.1.2) |
| Reserved colours | Red, amber and magenta mean only alarm, transit/caution and bad quality; no decorative or normal-state use. Two palettes, `isa101` (grey first) and `plant` (hue by role), share one role set; values in the project spec named in `SPECIFICS.md` | B (5.2.1.2); palettes C |
| Test with users | Colour distinguishability is confirmed with the real user population (usability test), simulation only screens | B (5.2.1.2) |
| Text contrast | 4.5:1 for text, in light, dark and low-light modes | A (1.4.3) |
| Non-text contrast | 3:1 for outlines, tracks, markers, unlit indicators against the surface | A (1.4.11) |
| Light/dark/low-light | Each mode is its own tested palette; dark is not an inversion; night mode avoids pure white large areas | C |
| Colour alone | Remove colour (greyscale screenshot): every state still readable | A (1.4.1) |
| Saturation budget | Highest saturation and brightness reserved for the highest priority alarm; lower priorities less saturated | B (most noticeable colours for the most important information, 5.2.1.2, and the numbers) |
| Red/green | Not the only pair separating two states | B |
How to check in our stack: palette block of the tokens file; `report tokens --check`; gallery `styles.html`.

## 9.2 Spacing and layout
| Observe | Pass when | Ev. |
|---|---|---|
| Grid | One grid (columns, cell size, inset); every object snaps to it | C |
| Spacing scale | Spacing values come from a short scale (for example 2/4/8/12); no literal values | C (Material uses 4/8 steps: B) |
| Density | Level 1 shows few objects with room; level 3 may be denser; the densest case still keeps the text floor and target size | C |
| Alignment | Labels left-aligned, numbers right-aligned or decimal-aligned in a column; consistent baselines | B |
| Proportion | Nothing is stretched out of aspect (symbols, gauges); resizing scales whole cells, not parts | C |
| Targets | Touch 44 to 48 px, pointer at least 24 px, with spacing between targets | A/B (2.5.8 cited, not re-read) |
| Minimum node size | Each widget kind has a stated minimum size and still shows title, value, unit and marker at that size | C |
| Reading order | Top-left to bottom-right matches process flow; alarm region in a fixed place | B |
How to check: grid, spacing and padding blocks of the tokens file; the "fits its minimum node" invariant; gallery `05-tight-cells.html`.

## 9.3 Shapes and symbols
| Observe | Pass when | Ev. |
|---|---|---|
| State markers | One geometric marker per state (for example triangle for alarm, hollow triangle for uncertain, cross for bad); distinct in ASCII too | C |
| Line weight | Two or three weights only; process line heavier than signal line; outline at least 1 px and 3:1 | C |
| Corner radius | One radius family; sharp or small radius for instruments | C |
| Icon style | One family and one stroke; no icon used for two meanings | B |
| Consistency | Same object, same symbol, same size on every screen | B |
| Fill vs outline | State is not only fill; an empty state still has an outline | C |
How to check: `states` block (glyph, ascii) of the tokens file; gallery state page; pillar 4 for process symbols.

## 9.4 Typography
| Observe | Pass when | Ev. |
|---|---|---|
| Families | One UI family; one monospace/tabular face for numbers and tags | C |
| Numerals | Tabular (fixed-width) figures for values, so digits align and do not jitter on update | B |
| Size floor | No text below 12 px (project choice; WCAG has no pixel minimum) | C |
| Hierarchy | Value largest, then unit and title, then caption; at most about 5 sizes | C |
| Scale | Text resizes to 200 % without loss (1.4.4) and tolerates 1.4.12 spacing | A |
| Line height | Set once (a ratio); multi-line labels not clipped | C |
| Units and labels | Unit adjacent to value, smaller but at the floor; label above or left, same place for the same kind | B |
| Truncation | Clip with an ellipsis or marker, full text on focus/hover/long-press; never clip a value, unit or state word | C |
| Case | Sentence case, no all-caps blocks (readability) | B |
| Fonts | Installed or bundled; no runtime download on an isolated network | C |
How to check: `type_px`, `min_text_px`, `line_height` in the tokens file; invariant "12 px floor".

## 9.5 Backgrounds and surfaces
| Observe | Pass when | Ev. |
|---|---|---|
| Flat vs textured | Flat fills only; no gradient on a static element (a gradient may only highlight a dynamic one); no texture or shadow in operating displays | B for gradients (5.2.1.2); B for the rest |
| Elevation | At most two levels (canvas, card); separation by value difference and outline, not shadow | C |
| Canvas vs card | Card sits on canvas with a visible edge at 3:1 or a gap | A (1.4.11) |
| Abnormal highlight | An abnormal object may change surface or outline; the whole screen background never changes colour for one alarm | C |
| Dark mode | Own surface ramp; not pure black plus pure white | C |
How to check: palette `canvas`, `card`, `outline`; gallery overview page.

## 9.6 Images and imagery
| Observe | Pass when | Ev. |
|---|---|---|
| Photos | None in operating displays; allowed in help, training, overview of asset location | C |
| Logos | Small, in a fixed header, never behind data | C |
| Background artwork in a mimic | Only a simplified site/layout outline at low contrast (below the 3:1 of data), never competing with data-ink; it must not reduce any foreground contrast below its rule | C (data-ink idea: B) |
| Vector vs raster | Symbols are vector (SVG or drawn); raster only for a photo; scale without blur on 4K and small panels | C |
| Alt text and names | A meaningful image has a text alternative; decorative has none | A (1.1.1: cited) |
| Weight | Assets are bundled and bounded in size; no remote image loading from a screen document | C |
How to check: mimic fixtures and gallery mimic page; the screen-document security review for remote references (`screen-document-security`).

## 9.7 Borders and dividers
| Observe | Pass when | Ev. |
|---|---|---|
| Card border | One outline weight at 3:1 against canvas | A |
| Grouping | Related items grouped by space first, a divider second, a box last | B |
| Emphasis | Emphasis by weight or marker, not by thicker coloured borders on everything | C |
| Focus ring | Visible at 3:1 against both neighbours, at least 2 px, never clipped, never hidden by an overlay | A (2.4.7, 2.4.11: cited) |
| Selected vs focused | Distinguishable states | C |
How to check: palette `outline`; tokens `bar`, `gauge` strokes; keyboard walk in each renderer.

## 9.8 Motion and blinking
| Observe | Pass when | Ev. |
|---|---|---|
| Flash rate | No more than three per second; a recommended alarm blink is slow (about 1 Hz), alternates fill and outline, and stops (steady) after acknowledge; flashing is for newly developing critical situations | A (WCAG 2.3.1); B (5.2.1.2); 1 Hz: C |
| Duration | Blinking or moving content over 5 s can be paused/stopped (2.2.2) except alarm state, which stays steady after acknowledge | A |
| Reduced motion | Honours the platform setting; motion becomes a cut | B |
| Purpose | Motion only to show a state change or live flow; none decorative | C |
| Value change | A brief highlight, not a flash; digits do not scroll | C |
| Stale | Animations stop on stale data | C |
How to check: grep for animation/timer code; tokens file has no motion yet unless added; test with the platform reduced-motion switch.

## 9.9 Design tokens as data
| Observe | Pass when | Ev. |
|---|---|---|
| Single source | One versioned tokens file read by every renderer (no copy per renderer) | C |
| Schema | A schema validates it; the typed model and the file cannot drift (test) | C |
| Invariants | Contrast, floor, markers distinct, minimum nodes, ASCII-only simple tier are checked by a command in the gate | C |
| Roles not values | Components reference roles (`alarm`, `text_muted`), never hex | C |
| Versioning | A tokens change bumps the version and lists differences from the previous look, with an owner decision for any change in the meaning of a state | C |
| Today vs proposed | The current look is kept as a data file and expected to fail the checks, so the delta stays visible | C |
How to check: see `SPECIFICS.md` (tokens file, schema, `report tokens --check`).
