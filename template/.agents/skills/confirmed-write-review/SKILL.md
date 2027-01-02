---
name: confirmed-write-review
description: "Review checklist for any change that can cause a write to a device, a setpoint or a configuration, directly or through an AI or automation client. Use when a change adds or alters a write path, a command, a proposal or approval flow, a write allow-list, an audit record, or a tool an AI client can call."
---

> Before acting, read `SPECIFICS.md` in this skill's folder if it exists. It holds this repository's exact paths, commands and rules. Start your answer with one line: `SPECIFICS: read` or `SPECIFICS: absent`.

# Confirmed write review

A write changes the physical or configured world. The rule: a person confirms each value out of band, sees what changes, and the system records it, and when it cannot record, it does not write. Reads are safe; writes are not (`iot-automation-design`).

## Checklist (each item: PASS, FAIL or NOT VERIFIED, with the code reference)

**Who can write**
1. The AI or automation client holds no write credential and contains no confirm, reject or execute code (a static test fails the build if it does).
2. One credential, one scope: read, propose, operator, write. The client id comes from the credential, never from an argument.
3. The confirm surface takes input from a person, not from a channel a model controls; text produced by a client cannot confirm.
4. No approve-all, no auto-approve, no schedule, no approval by policy, no batch.

**What the person sees (one card per value)**
5. The card shows target, before, after, difference (absolute and percent), unit, raw and engineering value for scaled tags, limits, the reason as quoted data, and warnings.
6. "Before" is re-read at render time with quality and age; drift from the proposal-time value is shown and blocks above a tolerance.
7. Percent of a zero before is "not defined", never infinity. Differences use decimal arithmetic, not binary floats. One function renders the card, checked byte for byte against golden vectors.
8. Confirm names one card and its hash; the card expires; a second confirm is idempotent and starts no second write.

**What is allowed**
9. Allow-list per tag, empty by default, with range, step, rate, interval, drift tolerance. A malformed entry stops the write path (fail closed) and leaves reads running.
10. Limits are enforced at proposal and again at confirm, against the values then in force. NaN, infinity and unrepresentable values are refused.
11. A limit change is itself audited, made by an operator scope, never by propose or read.
12. Tag ids match exactly; non-ASCII ids are refused unless the exact id is configured.

**Executing**
13. The write intent is durable in the audit store before the write is sent; if the audit cannot append, nothing is sent.
14. Only the existing command path is used; no second route to the device.
15. After the device answers, read back and record whether it matches. An unknown outcome (timeout, crash after intent) is its own state, shown to the person, and is **never retried automatically**, including after a restart.
16. An untrusted clock refuses the write unless explicitly configured; expiry uses a monotonic clock.

**Audit**
17. Append-only records with sequence number, previous hash and hash over a canonical, redacted form; no edit or delete operation exists; a verify tool recomputes the chain; head exposed for external anchoring.
18. Records and cards contain no token, password, certificate or field address; free text is sanitised and clipped.
19. Retention removes only a prefix, by an operator action that records an anchor hash.

**Safety**
20. A safety function never depends on this software path alone. An emergency path is never blocked by the confirm flow; a break-glass route is audited and owned by the site (`ot-standards-check`).

## Output

`# | item | PASS/FAIL/NOT VERIFIED | evidence (file:line or test)`. Any FAIL on items 1, 3, 13, 15 blocks the change.

## Related skills
- `iot-automation-design`, `tool-contract-design`: contracts and tool shape.
- `screen-document-security`: write-capable objects in documents.
- `threat-modeling`, `ot-standards-check`, `fault-injection-testing`.
- `evidence-report`: report format.
