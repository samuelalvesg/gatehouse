# Pillar 1: HMI philosophy and display hierarchy (ISA-101)

Source: ANSI/ISA-101.01 (2015 edition per the public table of contents) *Human Machine Interfaces for Process Automation Systems*. **Paywalled.** Read this session: only the public table of contents (`isa.org/documents/d/isa-public/isa-101-01-toc`, 2026-12-23): sections 4 HMI system management (lifecycle: standards, design, implement, operate), 5 human factors (5.2 sensory limits, 5.3 cognitive limits), 6 display styles and 6.3 *Display Hierarchy* with sample Level 1 to 4 displays, 7 user interaction (7.2 includes a table of example numeric decimal formatting), 8 performance, 9 training. Rule content below comes from public secondary summaries (ISA article *The High Performance HMI*, control.com *Going Gray*, a vendor how-to; all fetched in search results 2026-12-23, level B) and engineering judgement (C). For **5.2.1.2 Color** and **6.3 Display hierarchy** only a summary was seen (level B); no clause text was read.

How to cite: "aligned with the ISA-101 approach (grey-first, colour for abnormal, four display levels)". Clause numbers 5.2.1.2 and 6.3 come from that summary; say so when citing them. Every other clause is `clause not confirmed`. Do not say "ISA-101 requires"; the standard is a set of practices to adopt by a project style guide.

| Id | Rule (testable) | Ev. |
|---|---|---|
| HM-1 | Colour emphasises key information such as alarms and abnormal conditions; normal state is calm and greyscale-first. Test: screenshot of a healthy plant has no saturated colour except where an operator action is pending. | B for the emphasis rule (5.2.1.2); B for the grey-first style |
| HM-2 | At most four display levels; each screen declares one (1 broadest, 4 most focused; a level is not the navigation depth). Content per level: HM-11 to HM-14; our mapping below. | B (6.3) |
| HM-3 | From any alarm, the path to the display that explains it is at most 2 actions. | C |
| HM-4 | Navigation has a persistent, same-place control to go up one level and to the overview; the current level and location are visible. | B |
| HM-5 | A written style guide and an object library exist; every graphic element comes from the library, no per-screen redraw. Test: grep for ad hoc colours or sizes. | B |
| HM-6 | A value shown as a number carries unit, a defined format (decimals fixed per tag), and is right-aligned/tabular so digits compare. | B |
| HM-7 | Analogue values that have limits show the value in context (a range bar or marker with the limits), not only a number. | B |
| HM-8 | No decoration: no 3D, shadows, background photos in operating displays; **no gradients on static elements** (a gradient may only highlight a dynamic one). | B for gradients (5.2.1.2); B for the rest |
| HM-9 | Response budget is written: display call-up time, value update time, alarm display time. A missing budget is a finding. | C |
| HM-10 | A lifecycle exists: style guide reviewed, screens tested with operators, changes controlled. | B |
| HM-11 | Level 1 shows all top-priority alarms with their acknowledged state next to the related equipment, key values with deviation, direction or trend, related utilities, and orients the operator to existence, severity, location and direction of change of abnormal conditions. It is generally not used for control (no setpoint changes). Start-up and shutdown get their own overviews that keep the normal overview items in the same places. | B (6.3.1) |
| HM-12 | Level 2 is the primary operating display: task-based, minimal navigation, all top and middle priority alarms of the system, a clear cue to lower-priority alarms not shown, enough information and primary controllers to run the area, start-up and shutdown task information. | B (6.3.2) |
| HM-13 | Level 3 is system or subsystem detail for non-routine tasks (line-ups, equipment switching, diagnosis): control loops and indicators, alarms of all priorities, **interlock status of the shown equipment**; it may be merged into level 2 or 4. | B (6.3.3) |
| HM-14 | Level 4 is diagnostics and all available system information (faceplates, popups, procedures, shutdown, interlock and permissive detail); not intended for control, though point detail may allow it. | B (6.3.4) |

## Product mapping
A usual mapping (proposal): level 1 fleet or site overview; level 2 unit or process synoptic; level 3 equipment or loop faceplate with interlocks; level 4 tag detail, quality code, history, alarm record and audit. The project mapping goes in `SPECIFICS.md`.

Cross-links: layout and navigation in `ui-ux-pillars`; colour rules in `references/ergonomics-colour-conventions.md` and `references/visual-system.md`; state tables in `references/equipment-state-tables.md`; evidence upgrades in `references/evidence-ledger.md`.
