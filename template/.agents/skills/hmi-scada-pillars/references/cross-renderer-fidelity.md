# Pillar 8: Cross-renderer fidelity

Principle (level C, engineering judgement; no standard covers it): one screen description, one token set, N renderers. An operator who moves from the web console to the terminal must read the same state the same way. The project file names (tokens file, fidelity crate, gallery) are in `SPECIFICS.md`.

| Id | Rule (testable) | Ev. |
|---|---|---|
| FX-1 | Colours, type sizes, spacing, state roles, glyphs and words come from **one** tokens file; no renderer hard-codes a colour, size or state word. Test: grep renderers for literal colours and sizes. | C |
| FX-2 | The set of states and their marker and word is identical across renderers; a state a renderer cannot draw degrades to its marker and word, never to nothing. | C |
| FX-3 | Layout comes from the same grid/placement data; a node has a minimum size in every renderer, and a renderer that cannot fit it says so instead of clipping silently. | C |
| FX-4 | Number format, units and rounding come from the shared model, not each renderer. The same value shows the same digits. | C |
| FX-5 | Differences between renderers are listed in a table with the reason and an owner decision flag; an unlisted difference is a finding. | C |
| FX-6 | A visual check compares renderers side by side on the same fixture (gallery), including the six states (normal, alarm, stale, bad, no data, disabled) and a worst-case text length. | C |
| FX-7 | A tokens check runs in the quality gate: contrast in each mode, text floor, distinct ASCII markers, node fits. A tokens change without that check green is a finding. | C |
| FX-8 | Terminal tiers (Unicode, simple/ASCII) are tested for width and alignment; glyphs of ambiguous width are avoided or tested. | C |
| FX-9 | Hostile or oversized input (very long tag, many nodes, odd characters) is clipped with a visible mark in every renderer and never injects control sequences into a terminal. See `screen-document-security`. | B/C |
