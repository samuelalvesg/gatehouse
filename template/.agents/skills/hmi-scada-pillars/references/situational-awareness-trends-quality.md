# Pillar 5: Situational awareness, trends, quality, units and time

Sources read 2026-12-23:
- Endsley three-level model (perception, comprehension, projection): secondary summaries (National Academies chapter, arXiv 2112.10354, arXiv 1904.04010); the original is Endsley 1995, *Human Factors* 37(1) (not opened). Level B. Critics note the levels are ascending, not strictly sequential.
- Tufte sparklines: Tufte's own notebook page (`edwardtufte.com/notebook/sparkline-theory-and-practice-edward-tufte/`), search result text only, level B. Data-ink ratio: source not found this session, so no rule cites it as a number.
- ASM Consortium *Effective Operator Display Design*: **member-confidential**; a slide deck fetched during research carried a confidentiality notice and was not used. Only public press descriptions (guideline count 64 in the 2nd edition; light backgrounds) were seen. Hollifield *High Performance HMI Handbook*: not read; no rule here cites it.
- OPC UA Part 4 section 7.38.1 *StatusCode* (public, read in full for the layout): 32 bits, severity in bits 31-30: 00 Good, 01 Uncertain, 10 Bad, 11 reserved (treat as Bad); bottom 16 bits are flags; clients must check the StatusCode before using a value; Bad results must never be used; Uncertain results are handled with care. Level A. (One search snippet of another version described uncertain differently; check the version the server implements.)

| Id | Rule (testable) | Ev. |
|---|---|---|
| SA-1 | Perception: abnormal items are findable in under a few seconds on level 1 without reading numbers (position, shape, marker). Comprehension: each abnormal item shows what and where. Projection: trend or rate-of-change is one action away from the value. | B |
| SA-2 | Every shown value has a quality state derived from the source: good, uncertain, bad, stale, no data. Mapping from OPC UA severity (00/01/10) is explicit; whether Uncertain is shown as its own state or as Bad is a recorded decision. | A |
| SA-3 | Stale, bad or missing values are never hidden, never zero, never in the normal style. They show the last value (if any) dimmed with a marker plus word, and its age. | A/C |
| SA-4 | Staleness is computed from the *source* timestamp and an expected update period, not from the arrival time. A silent feed becomes stale on its own. | C |
| SA-5 | A clock status is visible: time source, offset or "unsynchronised"; UI time is stated (UTC or local with zone). Timestamps show source time; arrival time is secondary. | C |
| SA-6 | Units: every number has a unit in a fixed place; unit never changes silently; numeric format (decimals, thousands separator) is per tag and consistent between screens, trend and exports. Decimal separator follows the locale only if stated. | B |
| SA-7 | Trend: time axis labelled with range and zone; y-axis shows unit and either a fixed range with limits drawn or an explicit auto range; gaps (no data) are drawn as gaps, never interpolated; alarm limits and set point are drawn. | B/C |
| SA-8 | Sparkline: word-sized, one series, no axes or decoration, last value marked, same time window for sparklines in one list. It supports a glance; the decision value is still the number. | B |
| SA-9 | Few series per trend (default at most 4 to 6 pens), distinct by line style as well as colour. | C |
| SA-10 | Data-ink economy: remove gridlines, borders and fills that carry no information. | B |
| SA-11 | Update rate: values refresh at a rate the operator can read (no digit flicker); a change highlight is brief and not a flash. | C |
| SA-12 | A live/paused/replay indicator is always visible on a trend; historical view is clearly marked as historical. | C |

Cross-links: data model and timestamps in `iot-automation-design`; chart colour palettes in the `dataviz` skill when charts are produced outside the app.
