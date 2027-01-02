---
name: iec-60617-symbols
description: "Checks graphical symbols in electrical and control diagrams against the rules of IEC 60617 and the project's legend (rest state, contact direction, function marks, actuators, timed contacts, coil and auxiliary terminal marks) and keeps the project's own symbol catalogue: each symbol drawn once, versioned and recorded. Use when adding a symbol to the library, reviewing a sheet, or receiving a drawing in ANSI style. Not for: P&ID instrument bubbles and letters (use isa-5-1-instrument-tags), designations (use iec-81346-tagging), sheet layout and cross-references (use iec-61082-diagrams)."
---

> Before acting, read `SPECIFICS.md` in this skill's folder if it exists. It holds this repository's exact paths, commands and rules. Start your answer with one line: `SPECIFICS: read` or `SPECIFICS: absent`.

# Symbols (IEC 60617)

The electrician reads the symbol before the text. A normally open contact drawn like an ANSI capacitor costs an afternoon on site.

Evidence tags: `[secondary]` comes from the adapted skill, not from a licensed copy of the standard; `[assumed]` is practice or inference.

## Standard

- IEC 60617 is an online database kept by IEC, with paid access `[secondary]`. Version to confirm in the repository's standards table. National equivalents not confirmed.
- Check a symbol in a licensed copy. Never copy, trace or import the IEC database, its artwork or its tables into the repository.

## The catalogue rule

Symbols are the project's own drawings "in the style of" the standard, not copies of it.

1. Draw each symbol **once** (by hand, or proposed by AI and approved by a person) and keep it in the symbol library as data.
2. Version it as `item@rev`; every project, sheet and screen reuses that version. A change is a new revision, never an edit in place.
3. Each entry records: who drew it, the standard and symbol code it follows (names and codes only), the edition read, and who checked it against a licensed copy.
4. An entry with no licensed check is marked **unchecked** and may not be cited as following the standard.
5. Recreating a symbol per project, or importing a third-party block set without its licence and a check, is a defect.

## Inputs

- Device list with poles, terminals and auxiliary contacts.
- Client style: IEC or ANSI. Pick one for the whole set.
- Terminal markings from the manufacturer's catalogue.

## Step by step

1. **Rest state**: draw every device unpowered and unactuated, or write the assumed state on the sheet (door closed, tank empty) `[secondary]`.
2. **Contact direction**: the moving part travels the same way across the whole set; normally open and normally closed stay distinguishable at a glance.
3. **Function marks on the contact** `[secondary]`: circuit breaker, disconnector, contactor and switch-fuse each carry their own mark; use the library symbol, never a bare contact.
4. **Actuators** (thermal, magnetic, push-button, latching mushroom) link to the contact by a dashed line `[secondary]`.
5. **Timed contacts** show the direction of the delay (on energising or on de-energising) `[secondary]`.
6. **Terminal marks**: coil terminals A1 and A2, with polarity where a diode or LED is fitted; auxiliary contacts numbered so the second digit gives the function, for example 1-2 normally closed and 3-4 normally open, overload relay 95-96 and 97-98 `[secondary]`. These markings come from the switchgear standards rather than IEC 60617 itself `[assumed]`; confirm the source in the standards table.
7. **Blocks**: a rectangle with labelled terminals is acceptable for drives and controllers. Any symbol not in the library needs a legend entry.
8. **Scale**: all symbols share one grid, so terminals land on wires.

## Example (reading a motor circuit breaker)

- Three poles with the breaker mark and isolation: it breaks short-circuit current and isolates.
- Thermal and magnetic elements on each pole.
- Auxiliary contacts 13-14 (normally open) and 21-22 (normally closed) on the same dashed linkage.
- In the control circuit, 13-14 appears on another sheet with a cross-reference: the designation repeats, the terminal does not.

## Site traps

- Emergency stop drawn as an ordinary push-button: latching and positive opening have their own marks.
- Level contact drawn with the tank full and no note.
- Functional earth and protective earth symbols swapped.
- A block at another scale, so its terminal misses the wire.

## Reject if

- `IEC60617-R1` The set mixes IEC and ANSI styles.
- `IEC60617-R2` A symbol in use is missing from the legend.
- `IEC60617-R3` A contact is drawn actuated with no note of the state.
- `IEC60617-R4` Terminal numbers differ from the manufacturer's catalogue.
- `IEC60617-R5` A symbol is used that is not a library entry at a fixed `item@rev`.
- `IEC60617-R6` A library entry lacks author, standard and symbol code, edition read or checker; or it is unchecked and cited as conforming.
- `IEC60617-R7` Artwork, tables or files from the IEC database appear in the repository.
- `IEC60617-R8` A part shows more contacts of a kind than it has.

## Backends

This skill names no repository paths. The repository's `SPECIFICS.md` names the symbol library and its record format, the drawing backend (for example vauedge `pg-sheets`, or the CADCraft MCP run as `cadcraft-cli mcp --headless` with a confined folder, inserting library blocks with their attributes), and where the rule checker for the `IEC60617-R*` ids lives. A checker can test pins and contact counts; shape and rest state still need a look at the rendered sheet.

## Output

`rule id | sheet or library entry | finding | evidence tag | fix`. Say which rules were not checked.

## Needs a person

An electrician who did not draw the set reads a sheet aloud and explains the circuit. If they get it wrong, the symbol or the layout is poor. Library entries are checked by a person holding a licensed copy.

## Related skills

- `iec-61082-diagrams`: how symbols sit in a sheet set.
- `sheet-review`: the reader's view of a generated sheet.
