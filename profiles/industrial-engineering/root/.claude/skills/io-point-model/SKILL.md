---
name: io-point-model
description: "Models and checks controller I/O points and 4-20 mA loops as one record per point: address and channel, tag, function, origin or destination, wire, interface relay, what 1 and 0 mean, fail-safe contact choice, range and scaling, signal-failure limits, alarms, spares and the sheet where the wire continues. Use when building a point list or I/O sheets, wiring a sensor or transmitter to an analogue input, preparing a controller program, or binding points to supervisory tags. Not for: naming the tags themselves (use isa-5-1-instrument-tags or iec-81346-tagging); the data path after the controller, such as quality, timestamps and protocols (use iot-automation-design)."
---

> Before acting, read `SPECIFICS.md` in this skill's folder if it exists. It holds this repository's exact paths, commands and rules. Start your answer with one line: `SPECIFICS: read` or `SPECIFICS: absent`.

# I/O point model

A point is one record that the sheets, the terminal list, the cable list, the controller program and the supervisory binding all read. An analogue loop is one path: supply, fuse, terminal, instrument, terminal, controller channel.

Evidence tags: `[secondary]` comes from the adapted skills, not from a licensed standard; `[assumed]` is practice or inference.

## Standard

No single standard governs the point list; this is design practice `[assumed]`. The signal-failure limits below are commonly associated with NAMUR NE 43 `[assumed]`; confirm the reference and its edition in the repository's standards table before citing it.

## Inputs

- Instrument index and motor list, with ranges and units.
- Controller card data: channels, current per output, supported wiring.
- Instrument data: 2-, 3- or 4-wire, supply, maximum loop load.

## Step by step

**Every point**
1. **One record per point**: address and channel, tag, function, origin or destination, wire number, terminal, sheet reference. Two signals never share a channel or a wire number.
2. **Fail-safe contact**: choose the contact so 1 is normal and 0 is a fault or a broken wire `[secondary]`.
3. **Say what 1 and 0 mean, in words**, on the sheet and in the record: running, tripped, no water.
4. **Feedback from the real device**: motor running comes from the contactor's auxiliary contact or the drive's status, never from the command output.
5. **Interface relays**: an output that drives a coil goes through an interface relay that protects the card `[secondary]`.
6. **Add up the output current** per card and per supply and compare with their ratings.
7. **Group by function**, not by the order points appeared; keep spares drawn and numbered.
8. **Continue on the sheet**: every point names the sheet where its wire goes on.

**Analogue loops (4-20 mA)**
9. **Wiring kind first**: 2-, 3- or 4-wire changes the whole connection.
10. **One fuse per loop**, so one shorted sensor does not take down the others.
11. **Screened twisted pair**, screen earthed at the panel end only and insulated in the field, unless the site's earthing rule says otherwise `[secondary]`.
12. **Scaling next to the connection**: what 4 mA and 20 mA mean, with the unit; the same range as the instrument index and the HMI.
13. **Alarms written down**: low, high, delay and what the controller does on each.
14. **Process fault is not wire fault**: below about 3.6 mA or above about 21 mA is a signal failure, not a process value `[secondary]`. The point carries a bad or uncertain quality then, never a clamped number.
15. **Loop load**: add up the loop resistance and compare it with what the instrument can drive at the supply voltage.

## Site traps

- Running feedback wired from the command relay: the screen shows "running" with the motor tripped.
- A broken wire that reads as a normal value (0 mA scaled to 0 %, or a normally open contact that means "ok").
- Screen earthed at both ends on a signal cable.
- Spares used on site and never added to the record.

## Reject if

- `IO-R1` Two signals share a channel or a wire number.
- `IO-R2` A point in the list appears on no sheet, or a sheet shows a point the list lacks.
- `IO-R3` Motor running feedback comes from the command, not from the device.
- `IO-R4` A broken wire or lost signal reads as a normal value.
- `IO-R5` Range or unit differs between the sheet, the instrument index, the controller scaling and the HMI.
- `IO-R6` An analogue instrument does not reach its channel, or its fuse does not isolate it.
- `IO-R7` A signal cable's screen is earthed at both ends without a written reason.
- `IO-R8` Output current exceeds the card or supply rating.
- `IO-R9` A point has no written meaning for 1 and 0, or no alarm action where an alarm is listed.

## Backends

This skill names no repository paths. The repository's `SPECIFICS.md` names where point records live (for example the vauedge process graph and namespace, where a point binds to a supervisory tag by stable id), the drawing backend for the I/O sheets (for example vauedge `pg-sheets`, or the CADCraft MCP run as `cadcraft-cli mcp --headless` with a confined folder), and where the rule checker for the `IO-R*` ids lives.

## Output

`rule id | point or channel | finding | evidence tag | fix`. Say which rules were not checked.

## Needs a person

At commissioning, each point is tested end to end: force the field signal, see the value on the controller and on the HMI, break the wire and see the fault. A person signs the loop check sheet.

## Related skills

- `isa-5-1-instrument-tags`, `iec-81346-tagging`: the names on each point.
- `iec-61082-diagrams`: controller I/O sheets and cross-references.
- `iot-automation-design`: quality, timestamps and units after the controller.
