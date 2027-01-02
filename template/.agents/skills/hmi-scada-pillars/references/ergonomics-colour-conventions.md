# Pillar 3: Control-room ergonomics and colour conventions

Sources (all **paywalled**; only catalogue pages and abstracts read, 2026-12-23):
- ISO 11064 series *Ergonomic design of control centres*: ISO/TR 11064-10 lists the parts: 1 principles, 2 suite arrangement, 3 room layout, 4 workstation layout and dimensions, 5 displays and controls, 6 environmental requirements (thermal, air, lighting, acoustics, vibration), 7 evaluation; it also points to ISO 9241-210 (BSI/ISO catalogue, level B). Content of Part 5: abstract not found.
- ISO 9241-210:2019 human-centred design (ISO page: reviewed and confirmed 2025). ISO 9241-125:2017 visual presentation of information (scope: coding techniques; excludes charts and graphs). Content beyond scope lines: not read.
- ISA-101.01 clause 5.2.1.2 *Color* (from a summary, level B; clause text not read).
- IEC 60073 / IEC 60204-1 colours of indicators and pushbuttons: only a vendor blog (Schneider), a distributor page and a vendor guide (viox.com) read, level B: red emergency or danger, amber abnormal or caution, green normal or safe, white/grey/black neutral; push buttons prefer white or black for start and stop; colour is paired with position, symbol or flashing. Sources disagree for switchgear (red = closed in some power practice), so state the convention per equipment family.
- NUREG-0700 (NRC, free PDF): colour section and flashing section exist; values not read this session.

How to cite: "ISO 11064-5 addresses displays and controls (abstract not read)"; "IEC 60073-style meaning as summarised by a vendor". No clause numbers.

| Id | Rule (testable) | Ev. |
|---|---|---|
| ER-1 | A colour-to-meaning table exists for the project and is the only place colours get meaning. One meaning per colour; the same colour means the same thing everywhere. | B (5.2.1.2 consistency); B for the table |
| ER-2 | Common machine-panel meanings (red danger or emergency, yellow caution or abnormal, green safe or running, blue mandatory action) are respected where the console mimics a physical panel; where the plant uses a different convention (e.g. red = open), it is declared in the table and shown with a word as well. | B |
| ER-3 | Colour-vision deficiency and age-related vision change are design inputs (red-green, green-yellow, white-cyan types; lens yellowing dulls blues and purples toward grey): use differential contrast and brightness, never separate alarm from normal by hue alone, add shape, position or word. About 8 % of men have red-green deficiency (vendor source). | B (5.2.1.2); 8 %: B |
| ER-4 | Console layout: the main task is inside the normal line of sight; displays for a task are grouped; alarm list is always visible at level 1 and 2. Physical distances and viewing angles are ISO 11064-4/5 matters (`clause not confirmed`) and are outside a software review: record as `NOT VERIFIED`. | C |
| ER-5 | Lighting: a low-light or night mode exists and is tested for contrast; glare and ambient light are checked on the real monitor. | C |
| ER-6 | The design process is human-centred: operators take part in task analysis and in a review of screens before release (ISO 9241-210 idea). | B |
| ER-7 | Start and stop controls differ by shape or position, not only colour; an emergency stop is never a software button alone. | B/C |
| CL-1 | Colour emphasises key information (alarms, abnormal conditions); the normal state is calm. | B (5.2.1.2) |
| CL-2 | **Alarm colours are reserved**: red, amber and magenta (the project's alarm, transit/caution and bad-quality roles) are never decoration or a normal state. A "red = closed" or "red = running" mapping breaks this rule. | B (5.2.1.2, with the facility alarm philosophy) |
| CL-3 | Colour is never the sole indicator of an important condition; code it also with shape, text, brightness, size or texture. | A (WCAG 1.4.1); B (5.2.1.2) |
| CL-4 | Colour-vision deficiency and age-related change are design inputs: differential contrast and brightness; blue is never the only carrier of a critical state. Screening by simulation (Machado matrices, CIELAB distance) is allowed, level C. | B (5.2.1.2); simulation C |
| CL-5 | Colours are checked against the real user population, normally by usability testing. Record the test; a simulation is only a screening step. | B (5.2.1.2) |
| CL-6 | No gradients on static elements; a gradient may only highlight a dynamic element. | B (5.2.1.2) |
| CL-7 | The most noticeable colours go to the most important information; colour is used conservatively and the same colour means the same thing everywhere. | B (5.2.1.2) |
| CL-8 | Colour and/or flashing direct attention to newly developing critical situations. | B (5.2.1.2) |
| CL-9 | Grey-first palette for normal equipment (`isa101`); the `plant` palette adds hue by role (green on, blue liquid) and keeps red, amber, magenta reserved. | B (vendor how-tos); C for `plant` |
| CL-10 | Text 4.5:1 and symbols/outlines 3:1 against the surface in light and dark; verified values and the colour-blind check are in the project spec named in `SPECIFICS.md`. | A (WCAG 1.4.3, 1.4.11) |
| CL-11 | Regional conflict: process practice red = abnormal and green = normal; electrical practice red = live or closed and green = dead or open; IEC panels red = danger, green = safe. The project never uses red for a non-alarm state, never relies on green/red for running, offers a no-hue palette, writes the convention in the style guide and prints a word on every state. | B (vendor/forum sources) + A (CL-2, CL-3) |

Cross-links: `references/visual-system.md` (numbers), `references/accessibility-control-rooms.md`, `references/equipment-state-tables.md` (state to role).
