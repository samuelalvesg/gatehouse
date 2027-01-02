---
name: isa-5-1-instrument-tags
description: "Forms and checks instrument and loop tags on a P&ID following ANSI/ISA-5.1: letter order, modifiers, loop numbers, bubbles, signal lines and the legend for free letters. Use when creating or reviewing a P&ID, an instrument index, an I/O list or the instrument objects of a supervisory namespace. Not for: motors, contactors, panels, terminals or locations (use iec-81346-tagging); drawing symbols of electrical devices (use iec-60617-symbols)."
---

> Before acting, read `SPECIFICS.md` in this skill's folder if it exists. It holds this repository's exact paths, commands and rules. Start your answer with one line: `SPECIFICS: read` or `SPECIFICS: absent`.

# Instrument tags (ISA-5.1)

The first letter names what is measured; the letters after it say what the instrument does with it. Swap them and "TL" could be a temperature or a level, and nobody on site can tell.

Evidence tags used below: `[secondary]` comes from a secondary source (the adapted skill) and was not checked against a licensed copy of the standard; `[assumed]` is practice or inference. Do not raise either to `[verified]` without reading the standard and citing document, clause and date.

## Standard

- ANSI/ISA-5.1, current edition reported as 2024, with many running plants still on the 2009 edition `[secondary]`. Edition to confirm in the repository's standards table; symbols and letter tables changed between editions `[secondary]`.
- Ask which edition the client uses before the first tag. A running plant's own convention wins over the current edition.

## Inputs

- P&ID or process description with lines and vessels.
- Loop list: measured variable, range, unit, whether the loop controls or only indicates, final element.
- The plant's numbering rule and, in a revamp, the list of existing tags.

## Step by step

1. **First letter = measured or initiating variable** `[secondary]`: for example F flow, L level, P pressure, T temperature, A analysis, S speed, W weight, Z position, H hand (manual). Use the edition's own table for the rest.
2. **Variable modifier right after the first letter**, if any `[secondary]`: for example D differential, Q totalise, S safety.
3. **Function letters** after that `[secondary]`: E element, I indicate, T transmit, C control, S switch, V valve, Y relay/compute/convert, A alarm.
4. **Level qualifiers last**: H, HH, L, LL close the tag (`LSLL`, `TSH`) `[secondary]`.
5. **One number per loop.** Element, transmitter, controller and valve of one loop share it (`LE-101`, `LT-101`, `LIC-101`, `LV-101`). Numbering by equipment (all instruments on tank 101 get 101) also works if the legend sheet states the rule `[assumed]`.
6. **Bubble shows where the function lives** `[secondary]`: plain circle for field-mounted; a line across it for the main panel or operator location; circle inside a square for a shared display or control system. Follow the edition the client uses.
7. **Line types** `[secondary]`: process lines heavy and solid, electric signals dashed, pneumatic with double strokes, data links with small circles.
8. **Free letters** (user's choice letters, and X for unclassified) get a legend entry with their meaning on the symbol sheet.
9. **One tag everywhere.** The same string reaches the instrument index, terminal, controller channel, HMI object, historian point and nameplate. The supervisory namespace keeps the tag as a field and the object's stable id separately, so a retag never breaks history `[assumed]`.

## Example (brewery, reading check)

| Tag | Reading | Note |
|---|---|---|
| `LIT-101` | level indicating transmitter | fine |
| `TSH-101` | temperature switch, high | fine |
| `LSL-101` | level switch, low | fine |
| `XV-201` | X has no fixed meaning | needs a legend line |

## Site traps

- `TIT` on one sheet and `TT` on another for the same device. The `I` belongs only when the device has a local display.
- `PSH` confused with `PAH`: one is a physical switch, the other is an alarm raised on the screen.
- Thermowells, orifice plates and manifolds drawn without a tag, so nobody buys them.
- Range in the index differs from the range scaled in the controller: the instrument is right and the screen is wrong.

## Reject if

- `ISA51-R1` Two instruments carry the same tag.
- `ISA51-R2` A free letter or X is used with no legend entry.
- `ISA51-R3` A loop shown as controlling has no final element.
- `ISA51-R4` The P&ID and the instrument index list different instruments or counts.
- `ISA51-R5` Letter order breaks the edition in use (function letter before the variable, qualifier not last).
- `ISA51-R6` The same tag differs in spelling between P&ID, index, controller, HMI or nameplate.
- `ISA51-R7` Range or unit differs between index, controller scaling and HMI.

## Backends

This skill names no repository paths. The repository's `SPECIFICS.md` names the drawing backend (for example the vauedge `pg-sheets` generator, or the CADCraft MCP run as `cadcraft-cli mcp --headless` with a confined read and write folder), where tags are read back from a drawing, and where the rule checker that implements the `ISA51-R*` ids lives. Without `SPECIFICS.md`, review by reading the sheets and the index, and say which rules were checked by hand.

## Output

`rule id | sheet or object | tag | finding | evidence tag | fix`. Say which rules were not checked.

## Needs a person

Process and operations review the P&ID line by line before release. During installation, someone compares tag, range and fluid against each nameplate.

## Related skills

- `iec-81346-tagging`: equipment, location and terminal designations, and how they map to instrument tags.
- `io-point-model`: the controller channel behind each tag.
- `iot-automation-design`: how the tag travels as data (quality, timestamps, units).
