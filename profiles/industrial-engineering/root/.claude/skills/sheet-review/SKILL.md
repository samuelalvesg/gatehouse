---
name: sheet-review
description: "Reviews a generated or hand-drawn drawing sheet the way an experienced designer would: contact counts against the real part, protection for every motor and drive, ladder-ordered control, open questions kept as questions, overview before detail, continuation notes, complete terminal and panel views, data on the single-line, and a clean, uncrowded presentation. Use when planning, generating or reviewing any sheet of an electrical, automation, panel or field set, including sheets produced by an agent or a drawing backend. Not for: standard-specific checks (use iec-61082-diagrams, iec-60617-symbols, iec-81346-tagging or isa-5-1-instrument-tags for those rules)."
---

> Before acting, read `SPECIFICS.md` in this skill's folder if it exists. It holds this repository's exact paths, commands and rules. Start your answer with one line: `SPECIFICS: read` or `SPECIFICS: absent`.

# Sheet review

A backend draws fast; these criteria say whether the result is a good drawing. They come from a designer's real corrections, reviewing sheet by sheet.

Evidence tags: every criterion is design practice reported by the adapted skill and counts as `[assumed]`; none claims a clause of a standard.

## Standard

No single standard. This skill applies practice on top of the standard-specific skills listed under "Not for" in the description.

## Inputs

- The rendered sheet (image or PDF page), never only the source data: layout faults show only in the picture.
- The parts list with each part's real contacts and terminals.
- The open-questions list for the project.

## Step by step

**Check like a designer**
1. **Count the contacts.** What the drawing uses must fit what the part has; a four-contact relay cannot show fourteen.
2. **Ask for the protection.** Every motor and every drive shows its own protective device.
3. **Control reads as ladder**, top to bottom, from the protection to the coil; loose blocks hide the sequence.
4. **A doubt is a question, not a guess.** It goes on the open-questions list with what changes under each answer.

**Draw for whoever builds**
5. **Overview before detail**: first the sheet that shows the whole, then the detail sheets.
6. **Say where it continues**: each circuit that goes on to another sheet names the sheet in a small note.
7. **One terminal strip per sheet**, drawn as the real part with origin, destination and cable.
8. **Complete panel views**: door outside, door inside, mounting plate, sides and cable entry; drilling alone is not enough.
9. **Single-line with data on the circuit**: current, protection, cable, length and voltage drop.

**Present**
10. **Use the space**: more sheets, less crowding; leave room so a longer name fits without redrawing.
11. **Lists alike**: same row height and columns in every list, one list per sheet.
12. **No repetition**: one legend, one index; the title block already carries the project data.
13. **Colour only where it helps**: black text on white by default.
14. **Quiet notes**: supporting text never competes with the circuit; arrows and text centred in their cell.

## Site traps

- A sheet that passes every automatic check and is still unreadable: review the picture.
- A continuation note that names a sheet renumbered since.
- A long tag that overflows its cell after a rename.

## Reject if

- `SHEET-R1` A part shows more contacts than it has.
- `SHEET-R2` A motor or drive has no protective device of its own.
- `SHEET-R3` An open question was resolved by a guess with no entry on the questions list.
- `SHEET-R4` A circuit continues on another sheet with no note naming it.
- `SHEET-R5` A terminal strip lacks origin, destination or cable.
- `SHEET-R6` Text overlaps, overflows its cell or leaves the drawing area.
- `SHEET-R7` The legend or index appears more than once.

## Backends

This skill names no repository paths. The repository's `SPECIFICS.md` says how to get the rendered sheet (for example a render from vauedge `pg-sheets`, or the CADCraft MCP run as `cadcraft-cli mcp --headless` with a confined folder and its render tool), where the parts list and the questions list live, and which `SHEET-R*` ids a checker already covers.

## Output

`rule id or criterion number | sheet | place | finding | fix`. List which criteria were checked only by eye.

## Needs a person

A builder who did not draw the set reads it before cutting cable. Criteria 8 to 14 are judgement; a person accepts them.

## Related skills

- `iec-61082-diagrams`, `iec-60617-symbols`, `iec-81346-tagging`, `isa-5-1-instrument-tags`: the rule checks.
- `io-point-model`: controller I/O sheets.
