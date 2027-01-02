---
name: ot-standards-check
description: "Grounds a security, alarm, operator-interface, audit or AI-agent design decision in published standards and guidance without overclaiming: evidence levels, wording, safety-versus-security conflicts and sign-off. Use when a security, alarm, HMI, audit or AI-agent design decision must be grounded in ISA/IEC/NIST/OWASP literature, or when a document says 'compliant with' or cites a clause."
---

> Before acting, read `SPECIFICS.md` in this skill's folder if it exists. It holds this repository's exact paths, commands and rules. Start your answer with one line: `SPECIFICS: read` or `SPECIFICS: absent`.

# OT standards check

Answer "what do the standards and the literature say about this decision" and state how sure we are. The catalogue of sources is in [references/sources.md](references/sources.md) (what each is for, public or paywalled, which design question it informs, how to cite it, where the full text is).

## Procedure

1. **State the decision** in one sentence and its domain: screens, writes, audit, alarms, AI authoring, network, development process.
2. **Pick sources** from the catalogue for that domain. For alarms, collection, gateways, historians or operator interface, also run the area checklist in [references/areas-alarms-collection-gateways-historians.md](references/areas-alarms-collection-gateways-historians.md). Prefer public documents; use a paywalled one only for what its public summary, a freely readable part or the owner's licensed copy supports.
3. **Assign an evidence level to every claim:**
   - **A**: read in the source text in this session; quote or paraphrase with the section.
   - **B**: from a public summary, a secondary source or a free abstract; the text was not read.
   - **C**: inference or practice by analogy; no source states it.
4. **Cite without overclaiming.** Say "aligned with" or "informed by", never "compliant with" or "certified". Cite a clause number only at level A. Never invent or recall a clause number, a requirement id or a date; if unsure, cite the document and say "clause not verified".
5. **Mark the gap**: what the standard asks that the design does not yet do, as an open item with an owner.
6. **Name the sign-off.** A conformity claim, a safety integrity level, a risk acceptance and an alarm philosophy belong to the licensed professional, the plant owner or an assessor; the output says so.

## Safety versus security conflicts

Treat these as decisions for a person, written down, never silently settled by code:
- **Fail closed vs availability:** a write path fails closed; a read or display path degrades with a visible marker. An operator must never lose sight of the process because a security check failed.
- **Confirmation vs emergency action:** a confirmation step must not block an emergency or safety path; where a bypass ("break-glass") exists it is audited, time-limited and owned by the site.
- **Lockout vs recoverability:** account lockout or rate limits must not lock out the only operator in an abnormal situation.
- **Logging vs privacy and size:** audit detail against personal data and storage.
- **Patching vs validated state:** change control for a validated system.
A functional safety function is never made to depend on this software path alone.

## Output

`claim | source | level A/B/C | wording used | gap or open item | who signs off`. Anything at level C is labelled as the author's judgment.

## Related skills
- `threat-modeling`, `owasp-sanitizer`, `web-app-security-audit`: the checks the standards motivate.
- `confirmed-write-review`, `screen-document-security`, `iot-automation-design`.
- `evidence-report`: report format; `humanizer`: wording.
- Gap tables and requirement ids per area: the study named in `SPECIFICS.md`, if the project has one.
