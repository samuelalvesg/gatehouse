# Equipment state tables and review checklist

Use with pillars 3, 4 and 9. Shape and word come first, colour is a third channel. Roles resolve through the two palettes (`isa101` grey first, `plant` hue by role); hex values are in the data file named in `SPECIFICS.md`. Evidence: C unless marked; the reserved-colour and redundancy rules are B (ISA-101.01 5.2.1.2, from a summary). Full tables with the example that uses them: the project spec named in `SPECIFICS.md`.

## Valve (on/off): triangles = (command, feedback); filled = open
| State | Shape | Word | Role |
|---|---|---|---|
| Open | filled, filled | OPEN | `on` (plant) / `text` (isa101) |
| Closed | hollow, hollow, bar centre | CLOSED | `off` |
| Opening | filled, hollow, `~` | OPENING | `transit` (amber) |
| Closing | hollow, filled, `~` | CLOSING | `transit` |
| Fault (mismatch past travel time, both or neither limit) | as read, `!`, heavy outline | FAULT | `fault` (red) |
| Unknown | dashed, `?` | UNKNOWN | `unknown` |
| Bad quality | dashed, `?`, `x` | BAD | `bad` (magenta) |
| Stale | last state dimmed, `~` | state + `~` | `stale` |
ASCII pair: open `>=<`, closed `]X[`, opening `>~[`, closing `]~<`, fault `>![`; tier 1 `►─◄ >│< ►~< >~◄ ►!<`.

## Control valve
Bow-tie with dome, fill height = position %. In control `47.5 % AUTO` (`on`/`text`); manual badge `M` (`info`); deviation (command differs from position beyond a limit for a delay) `DEV cmd x %` with `!` (`fault`); bad: dashed `x` (`bad`).

## Pump and motor
| State | Shape | Word | Role |
|---|---|---|---|
| Running | filled circle | RUN | `on` / `text` |
| Stopped | hollow circle | STOP | `off` |
| Standby (stopped, armed, auto) | hollow circle | SB | `off` |
| Fault / tripped | hollow circle + fault triangle, heavy outline | TRIP | `fault` |
| Unknown / bad | dashed circle `?` / `x` | UNKNOWN / BAD | `unknown` / `bad` |
Mode badge always: `A` auto, `M` manual, `L` local (`info` for M and L). Terminal: `●` or `*` run, `○` or `o` stop, `▲` or `!` trip.

## Tank and level
Fill height = level %; limit ticks `HH H L LL` outline when idle, priority role plus digit when crossed; value with unit; no gradient; bad quality = dashed outline, no fill, `x`.

## Instrument value
Good: `3.2 bar`. Alarm: triangle with digit (blinks if unacknowledged). Stale: dimmed, `~`, age. Uncertain: hollow triangle (amber family). Bad with last value: `7.21 pH x` and age; bad without value: `-- pH x`, never `0`. Manual, forced, simulated: letter badge `M F S` (`info`). Unit adjacent, decimals per tag, tabular figures. Display is not an input: setpoints use a separate edit widget and the confirmed-write flow.

## Line
Process heavy, arrow only with live flow (removed when stale); signal thin dashed. Valve state is told by the valve, not by recolouring the pipe.

## Alarm marker
P1 red solid triangle in ring `1`; P2 amber solid `2`; P3 cyan-blue hollow `3`; P4 grey small hollow `4`; instrument fault magenta `x`. Unacknowledged blinks about 1 Hz (fill/outline), acknowledged steady, return-to-normal hollow with RTN; shelved, suppressed, out of service are listed and counted, not drawn.

## Review checklist (new, run per screen)
1. Every state of every symbol has shape, word and role; a greyscale screenshot still shows each state (CL-3). 2. No reserved hue on a normal object, decoration or static gradient (CL-2, CL-6). 3. P1, P2, P3 told by digit and shape (CL-4). 4. Hex values from the palette file; contrast measured on the render in light and dark (CL-10). 5. Valve pairs follow command/feedback; transit times out to FAULT (SY-13). 6. Stale, bad, unknown differ from good and from each other; bad never shows `0` (SA-3). 7. Unacknowledged alarms blink about 1 Hz, never above 3 per second, and never vanish; acknowledged are steady (AL-15). 8. Each alarmed object shows its own marker next to the equipment (AL-18). 9. Level 3 faceplates show interlock status; Level 1 offers no setpoint control (HM-11, HM-13). 10. All scenarios in the scenario file render as expected in every renderer and tier (FX). 11. A usability test of the colours with the real operators is recorded, or marked `NOT VERIFIED` (CL-5). 12. The regional red/green convention is written in the style guide (CL-11).
