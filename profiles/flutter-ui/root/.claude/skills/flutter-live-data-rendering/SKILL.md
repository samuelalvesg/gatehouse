---
name: flutter-live-data-rendering
description: "Rules for Flutter screens that redraw from live data many times a second (level meters, waveforms, playheads, live charts, dozens of channel strips): listen in the smallest widget, repaint without build(), one shared clock that stops when idle, one notifier per item, no allocation in paint(), cheap stand-ins until touched, throttled writes while dragging, nothing hidden still working, and a side-by-side CPU and RAM measurement. Use when building or reviewing such a screen, or when one uses too much CPU or memory or stutters."
---

> Before acting, read `SPECIFICS.md` in this skill's folder if it exists. It holds this repository's exact paths, commands and rules. Start your answer with one line: `SPECIFICS: read` or `SPECIFICS: absent`.

# The rule

Count what one data tick costs: how many `build()`, layout and `paint()` calls it causes. A tick should repaint only the items whose value changed, and call no `build()` at all.

# Rules

1. **Listen in the smallest widget.** Only the widget that draws the value listens to the stream (the meter column, not the strip, not the screen). Parents pass an identity (a channel or track id), never the values. Scoping to each strip is not enough when every item changes on every tick: it saves the chrome around the strips, not the strips.
2. **Repaint without `build()`.** A live meter or playhead is a `StatelessWidget` with `CustomPaint(painter: P(repaint: listenable))`; the painter reads the current value when it paints. No `setState`, `Consumer` or `ref.watch` per tick. The state library does not matter: Riverpod, Provider, Bloc or a bare `ChangeNotifier` cost the same with the same widget shape.
3. **One clock, one notifier per item.** One `Ticker` drives the motion of every item (peak decay, smoothing, playhead), stops itself when nothing is moving, and starts again with the next data. Each item has its own `ChangeNotifier`, so a change on one item repaints only that item. Not one ticker per item (dozens of clocks running every frame, even when nothing moves), and not one notifier for all items: a shared notifier repaints every item on any change, and in the measured case that first try came out worse than the old one-ticker-per-widget code it replaced. The right shape is one ticker for all, one notifier per item.
4. **Motion state changes over time.** Peak hold and decay change the stored value step by step with the elapsed time. Keeping an all-time maximum and computing the decay from a formula breaks the hold after the first big peak. Test with synthetic timestamps, plus one test that really waits.
5. **No allocation in `paint()`.** `Paint`, `Gradient`, `Path` and `TextPainter` objects are cached: `static final` for fixed colours, a cache keyed by the rounded size for gradients, and a rebuild only when the theme changes for theme colours. On the web (JS and wasm) a high allocation rate shows as memory growing until the garbage collector runs. Lists built per frame count too: build them once, or work only on the visible range.
6. **Cheap until touched.** In a list of many controls, each control draws a cheap stand-in (a line and a mark) and becomes the real interactive widget on a tap. It collapses after a few idle seconds, never during a gesture.
7. **Throttle writes while dragging.** A drag sends at most one write per about 30 ms and always sends the final value on release. Otherwise every write and its echo from the other side rebuild the screen at gesture speed, and the meters stutter.
8. **Nothing hidden keeps working.** A screen the user left is disposed (tabs through `AnimatedSwitcher` with a key per tab), or its stream subscriptions pause. A route pushed on top stops the tickers below it (they become offstage) but not their stream listeners: a covered screen with a `Consumer` on a live stream keeps rebuilding at the data rate.
9. **A data layer made for many updates.** Keep state in a map updated in place with O(1) lookup. The stream emits one event per changed key, not the whole state, and the UI subscribes per key (a provider family), so a control rebuilds only when its own key changes.
10. **Nothing heavy on the UI isolate.** A synchronous native call (FFI) or CPU-bound Dart on the UI isolate blocks drawing and can make the system report the app as not responding; an FFI call cannot even be interrupted until it returns. A synchronous call made every frame only reads a ready buffer; anything else is async or runs in another isolate.
11. **Draw no faster than needed.** Check the producer's rate against what the eye needs before optimising paint; a meter rarely needs more than 20 to 30 updates a second.

# Measure, before and after, side by side

- Profile or release build, never debug.
- Run two builds at once against the same data source: the old commit (a `git worktree`) and the new one. Take several samples of instantaneous CPU per process (`top -bn1` on the PID). `ps %cpu` is the average since the process started and misleads when the processes are of different ages.
- Isolate the variable: pause the data source (`kill -STOP` on its process, or stop the fake clock) and check that CPU falls. If it stays high with no data, the cost is somewhere else.
- Record CPU and memory together and report the trade. Narrow listeners can trade memory for CPU (one measured case: 48 meter listeners took CPU from 80–90 % to 40–70 % and memory up by 70–80 MB).
- On the web, use the browser's task manager. When forcing a garbage collection brings memory down, the cause is the allocation rate, not a leak (one measured case: caching `Paint` and `Gradient` took peaks from 570 MB to 220 MB).

# Not the fix

- Changing the state library.
- One single canvas repainted whole on every frame, taken as the goal by itself: one measured web app built that way used more CPU than the Flutter app it was compared with. Merging painters is an option only after the rules above, and only when measured.
- Frame-scheduling libraries that move work out of the critical frame: they reschedule work, they do not remove it.

# Output (≤10 lines)

`SCREEN | build/paint calls per tick before → after | CPU before → after | memory before → after | method | trade-off | guard test`
