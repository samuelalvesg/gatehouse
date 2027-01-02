# Checklists by area: alarms, collection, gateways, historians, operator interface

One page. Use after the procedure in `SKILL.md`; each line is a question to answer with an evidence level (A/B/C) and a gap. Sources and cite-as wording are in [sources.md](sources.md). Gap tables and requirement ids live in the project study named in `SPECIFICS.md`. Standards are paywalled unless noted: say "summary read" and never cite a clause number that was not read.

## Alarms (ISA-18.2 / IEC 62682, EEMUA 191, NAMUR NA 102)
- Is there a stated lifecycle (philosophy, rationalisation, monitoring, change control)? Philosophy and rationalisation belong to the site.
- Which states exist: unacknowledged, acknowledged, returned unacknowledged, shelved, suppressed by design, out of service?
- Is every acknowledge, shelve, suppress and out-of-service action tied to a credential, a reason, an expiry (shelve) and an audit record? Actor never from the request body.
- Are limits, deadband, delays and priorities under change control, and can an AI author change them without a person approving?
- Chatter control (deadband, on-delay, off-delay); what happens on bad quality or lost communication (alarm class or silence)?
- KPIs computed: alarm rate per operator per 10 minutes (EEMUA 191 orders of magnitude: about 1 steady, flood above 10 per 10 minutes), stale alarms, chattering, top offenders, time shelved. Figures are secondary-source, level B.
- Event time and ordering: which timestamp does an alarm event carry?
- Safety alarms: never only through this software.

## Data collection (OPC UA IEC 62541, Modbus, MQTT/Sparkplug, ISA-95)
- Quality: severity bits kept; sub-status and limit bits kept or consciously dropped; one mapping to the product's states plus "no value yet" and "stale" (OPC UA Part 4 StatusCode page, level A for the bit layout).
- Timestamps: source, server and gateway time named; the wire says which one a value carries.
- Subscriptions: sampling interval, deadband (absolute or percent), queue size, discard policy; overflow visible, not silent.
- Source loss produces a Bad value, not silence; reconnect with backoff.
- Modbus has no authentication or encryption in the base protocol (level B): compensate by zone, conduit and write gates; TLS variant is a decision.
- Sparkplug: only if a customer needs it; a birth message does not backfill missed samples (secondary source).
- Metadata: unit, range, scale, enum labels, hierarchy path (ISA-95 style naming) available to every client.
- Backpressure never drops; at-least-once with idempotent receivers.

## Gateways (IEC 62443, NIST SP 800-82r3, time, remote access)
- Zones and conduits written down for the deployment, with a target level set by the owner or an assessor (62443-3-2 idea, level B).
- Each conduit authenticated and encrypted, or the exception stated; defaults secure (auth on, loopback bind).
- Individual identity and least privilege (62443 identification, use control; NIST 800-53 AC and AU families, read before citing control ids).
- Protocol translation: can a client write turn into an unauthenticated field write? List the gates (token, allow-list, limits, rate, confirmation, read-back).
- Store-and-forward: cursor, dedup key, disk-full and retention behaviour stated.
- Clock: source named, authenticated where possible (NTS per RFC 8915; PTP security annex has open key management), status exposed, steps recorded.
- Remote access path threat-modelled; one-way (diode) option stated as present or absent; NIST 800-82r3 abstract does not mention it.
- Patching, signed updates, SBOM; supplier lifecycle (62443-4-1) is a supplier assessment, not a repository claim.

## Historians (OPC UA Part 11, compression, integrity, data integrity)
- Value, quality and time stored as received; quality not collapsed on the way out.
- Lossy reduction (deadband, interval) recorded with the configuration version that applied it.
- Gaps, late data and backfill marked; ordering after reconnect stated; wall-clock steps cannot reorder history.
- Aggregates use named semantics (OPC UA Part 13 names), with counts and good counts; paging and bounding values for trends.
- Retention stated, purges audited, backup verified and a restore tried.
- History is append-only or edits are explicit, attributable operations; say which.
- Tamper evidence for history is separate from the audit chain; state whether it exists.
- ALCOA+ or 21 CFR Part 11 are customer quality decisions: never claimed (FDA data integrity Q&A is a public summary source).

## Operator interface (ISA-101, ISO 11064-5, EEMUA 201, ISA-18.2 presentation)
- Is there a written philosophy and style guide before screens are built (ISA-101 approach)?
- Colour is never the only carrier of state; alarm colours reserved; quality, staleness and communication loss visible on every value.
- Alarm summary reachable at all times with priority, state and acknowledge.
- Operator actions confirmed out of band with before value, limits and drift; confirmation limits against fatigue.
- Authentication and authorisation per operator; break-glass audited, time-limited, site-owned; lockout cannot strand the only operator.
- Shift handover shows shelved, overridden and pending items.
- Time and clock status shown. Room ergonomics (ISO 11064) are site design.

## Functional safety boundary (IEC 61508 / 61511 / ISA-84)
- The software is outside any safety function and makes no integrity claim; a trip or interlock never depends on it; a confirmation or security refusal never sits in an emergency path; safety devices are not on the write allow-list; display degrades with a marker. A licensed functional safety professional signs off.
