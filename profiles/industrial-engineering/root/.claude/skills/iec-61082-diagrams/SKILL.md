---
name: iec-61082-diagrams
description: "Organises a set of electrical and control diagrams following IEC 61082-1: document kinds, sheet order, column grid, sheet.column cross-references between coils and contacts, off-sheet connections, wire numbers and per-sheet revisions. Use when planning the sheet list, generating or reviewing multi-sheet drawings, or when readers get lost between sheets. Not for: symbol shapes (use iec-60617-symbols), designations (use iec-81346-tagging), instrument tags on a P&ID (use isa-5-1-instrument-tags), or the general look of a sheet (use sheet-review)."
---

> Before acting, read `SPECIFICS.md` in this skill's folder if it exists. It holds this repository's exact paths, commands and rules. Start your answer with one line: `SPECIFICS: read` or `SPECIFICS: absent`.

# Diagram sets that can be followed (IEC 61082)

The test: starting from a contact, find the coil that moves it in under ten seconds, using only the printed sheets.

Evidence tags: `[secondary]` comes from the adapted skill, not from a licensed copy of the standard; `[assumed]` is practice or inference.

## Standard

- IEC 61082-1, reported as edition 3 of 2014 `[secondary]`. Edition to confirm in the repository's standards table. National adoption not confirmed.
- Symbols follow IEC 60617 and designations IEC 81346 `[secondary]`; see the related skills.

## Inputs

- List of circuits, controls and controller points.
- Paper size, frame and minimum text height (the repository's drafting rules).
- Reading order agreed with the panel builder.

## Step by step

1. **One document kind, one question**: overview or single-line, circuit, layout, terminal, cable, parts list. Do not mix them on one sheet.
2. **Set order**: cover, index, legend, overview, power, control, controller I/O, terminals, panel layout, field, parts list `[assumed]` (common practice; agree it with the builder).
3. **Flow**: top to bottom and left to right; supply at the top, return at the bottom.
4. **Grid**: number the columns (or use a lettered grid) so any point has an address; a reference reads `sheet.column`, for example `21.4`.
5. **Coil and contacts cross-referenced both ways.** Under each coil, list its contacts with kind, terminals and `sheet.column`; next to each contact, the `sheet.column` of its coil.
6. **Off-sheet connections** carry a name and the destination at both ends.
7. **One wire, one number**, kept up to a device terminal. One number never names two potentials.
8. **Column function text**: a short label per column says what it does ("Starts mill").
9. **Revision per sheet** with date, description and author; mark the changed area on the sheet.
10. **Generated references only.** Cross-references and the index come from the model, never typed by hand, so inserting a sheet cannot leave them stale `[assumed]`.

## Example (following the mill start)

| Question | Where the answer is |
|---|---|
| What gives the start command? | controller output, interface relay |
| What energises the contactor coil? | relay contact on the contactor sheet |
| What else blocks it? | safety relay and motor breaker contacts |
| Where is the power circuit? | starters sheet |
| How does the controller know it runs? | contactor auxiliary contact to an input, with its wire number |

Five questions, five jumps; each jump needs a printed reference.

## Site traps

- Hand-typed references that went stale when a sheet was inserted.
- Wires crossing without a dot, or four-way junctions. Use a dot at a connection and avoid four-way crossings.
- A PDF revised in the office while the old paper stays in the panel.
- A crowded sheet to save paper. Split by function.

## Reject if

- `IEC61082-R1` A contact does not state where its coil is, or a coil does not list its contacts.
- `IEC61082-R2` A wire or signal leaves a sheet with no destination, or its partner on the other sheet is missing.
- `IEC61082-R3` The index does not match the sheets delivered.
- `IEC61082-R4` One wire number is used on two different potentials.
- `IEC61082-R5` A cross-reference points to a sheet or column where the target is not.
- `IEC61082-R6` A sheet changed without a revision entry or a marked area.
- `IEC61082-R7` Two document kinds are mixed on one sheet without a reason written on it.

## Backends

This skill names no repository paths. The repository's `SPECIFICS.md` names the drawing backend (for example vauedge `pg-sheets`, which generates sheets and references from the process graph, or the CADCraft MCP run as `cadcraft-cli mcp --headless` with a confined folder, used to render, read back and publish one PDF), and where the rule checker for the `IEC61082-R*` ids lives. After moving a contact or signal to another sheet, render both sheets and look at them.

## Output

`rule id | sheet.column | finding | evidence tag | fix`. Say which rules were not checked.

## Needs a person

The panel builder reviews the set before cutting cable. On site, one person marks what changed and sends it back for the as-built.

## Related skills

- `iec-60617-symbols`, `iec-81346-tagging`: what goes on the sheet.
- `sheet-review`: whether a generated sheet reads well.
- `io-point-model`: controller I/O sheets.
