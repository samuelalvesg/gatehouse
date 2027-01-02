---
name: iec-81346-tagging
description: "Creates and checks reference designations for equipment, locations and terminals following the IEC 81346 series (function, location and product aspects, class letters, terminal suffix), so the P&ID, the electrical sheets, the labels and the supervisory tags share one identity. Use before drawing the first sheet, when numbering a new panel, when merging two suppliers' projects, or when mapping designations into a supervisory namespace. Not for: process instrument and loop tags on a P&ID such as LIT-101 (use isa-5-1-instrument-tags); symbol shapes (use iec-60617-symbols)."
---

> Before acting, read `SPECIFICS.md` in this skill's folder if it exists. It holds this repository's exact paths, commands and rules. Start your answer with one line: `SPECIFICS: read` or `SPECIFICS: absent`.

# Reference designations (IEC 81346)

A designation says what a part does, where it is and which system it belongs to. A designation that encodes the brand or the shelf position changes at the first purchase.

Evidence tags: `[secondary]` comes from the adapted skill, not from a licensed copy of the standard; `[assumed]` is practice or inference.

## Standard

- IEC 81346-1 (rules) and IEC 81346-2 (classes of objects), reported as the 2022 and 2019 editions `[secondary]`. Editions to confirm in the repository's standards table. National adoption not confirmed.
- A running plant's existing convention beats the standard. Ask before renaming anything.

## Inputs

- List of systems, locations and equipment.
- The convention the client already uses, if any.
- Expected expansion, so numbering ranges do not start full.

## Step by step

1. **Three aspects, three prefixes** `[secondary]`: `=` function or system, `+` location, `-` product. Example: `=A1+P1-Q3`.
2. **Terminal after a colon** `[secondary]`: `-Q3:A1`.
3. **Class letter by the part's task in the circuit**, not by its look `[secondary]`. Common classes: B sensing, F protecting, G generating, K processing signals, M mechanical drive, P presenting, Q switching energy, S manual command, T converting, W conducting, X connecting. Use the edition's table for anything else.
4. **Decide full standard or house convention**, and write the decision on the legend sheet. A house convention that only looks like 81346 must not claim it.
5. **Number by circuit.** Load 4 has `-QM4`, `-K4`, `-W4`: whoever finds one finds the others.
6. **One designation, one physical part.** Contacts of the same part repeat the designation with different terminals.
7. **Reserve ranges by area** (100 brewhouse, 200 fermentation) and leave gaps.
8. **One identity everywhere.** The same designation is on the diagram, the label, the bill of materials, the controller program and the HMI object. In a supervisory namespace, the designation is an attribute of the object and the object keeps a stable id, so renaming does not break history or links `[assumed]`.
9. **Map instruments once.** Where an ISA tag and a product designation name the same device (a transmitter in the panel), record the pair in one place; the ISA tag is the functional name, the 81346 designation says where it is and how it connects `[assumed]`.

## Example (house convention vs class letter)

| Part | House tag | Likely class in IEC 81346-2 `[secondary]` |
|---|---|---|
| Motor circuit breaker | `QM4` | F or Q, by its main task |
| Contactor | `K4` | Q |
| Drive | `INV2` | T |
| Auxiliary relay | `KA1` | K |
| 24 V DC supply | `PS-01` | T |

A house convention does not claim conformity. A client who asks for the standard is asking for a full rename.

## Site traps

- `K1` in the new panel and `K1` in the old panel of the same line: the location aspect `+` is missing.
- Label stuck on the duct cover: replace the cover, lose the designation.
- Renumbering after assembly. Skip a number rather than touch what is already labelled.
- Is `INV5` the fifth drive or the drive of circuit 5? Write the rule down.

## Reject if

- `IEC81346-R1` The sheet claims IEC 81346 and uses letters from an older or house scheme.
- `IEC81346-R2` Two parts share a designation, or one part has two.
- `IEC81346-R3` The designation on the diagram differs from the label, the bill of materials, the program or the HMI.
- `IEC81346-R4` No sheet states the numbering rule.
- `IEC81346-R5` The same designation repeats in two locations without a `+` location aspect.
- `IEC81346-R6` A terminal reference does not match a terminal the part has.

## Backends

This skill names no repository paths. The repository's `SPECIFICS.md` names the drawing backend (for example vauedge `pg-sheets`, which can carry the designation in each insert's extended data, or the CADCraft MCP run as `cadcraft-cli mcp --headless` with a confined folder, read back with its entity query), where the namespace maps designations to stable ids, and where the rule checker for the `IEC81346-R*` ids lives.

## Output

`rule id | sheet or object | designation | finding | evidence tag | fix`. Say which rules were not checked.

## Needs a person

The client approves the convention before the first sheet. At delivery, someone walks the panel with the diagram and checks label by label.

## Related skills

- `isa-5-1-instrument-tags`: instrument and loop tags.
- `iec-61082-diagrams`: where designations appear in cross-references.
- `io-point-model`: designations of the channels and terminals behind each point.
