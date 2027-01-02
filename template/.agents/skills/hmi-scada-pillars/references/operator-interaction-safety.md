# Pillar 6: Operator interaction safety

Sources: ISA-101.01 TOC section 7 *User interaction* (level A for existence; content paywalled and not read). Principles come from Nielsen's heuristics (3 user control, 5 error prevention; see `ui-ux-pillars`), the NIST SP 800-82 / 800-53 and IEC 62443 families (access control, audit, least privilege; **not re-read this session**, level B/C, cite by family only: `ot-standards-check` owns clause-level checks), and engineering judgement. ISA-84 / IEC 61511: a safety function never depends on this HMI path alone (iot-automation-design states the same).

| Id | Rule (testable) | Ev. |
|---|---|---|
| OI-1 | A process-changing action is a separate, named command. It never fires from a single tap on a read view, a drag, a keyboard shortcut without focus, or a double-click by accident. | C |
| OI-2 | Confirmation card shows: target (tag, equipment, site), **one** value change per card, current value, new value, difference and unit, who asked and why, expiry time. | C |
| OI-3 | No default-yes: the safe choice (Cancel) has the default focus; Enter does not confirm; the confirm button names the action ("Open valve V-101"), not "OK". | C |
| OI-4 | Confirmation expires; an expired card cannot be confirmed and says so. The expiry time and remaining time are visible. | C |
| OI-5 | The new value is range-checked against engineering limits before the card is shown; out-of-range is refused with the limit stated. | C |
| OI-6 | The confirmation shows the current quality of the target; a command on a stale or bad target is blocked or needs a stronger step. | C |
| OI-7 | Two-person or elevated step for high-consequence writes is configurable; the second confirmer cannot be the requester. | B (least privilege, separation of duty: NIST family) |
| OI-8 | Undo vs audit: an executed command cannot be silently undone; "reverse" is a new command with its own confirmation. Every request, confirm, reject, expiry and result is audited with actor, time and reason. | C/B |
| OI-9 | An AI or automation proposal is shown as a proposal with its source, never auto-executed, and is visually different from an operator command. | C |
| OI-10 | Shift handover: notes, shelved alarms, overrides, pending confirmations and out-of-service items are listed on one handover view that the incoming operator acknowledges. | B |
| OI-11 | Break-glass: an emergency override path exists only where policy allows it, is rare, loud, time-boxed and audited; it is not a shortcut. | C |
| OI-12 | Mobile and remote: read-only by default; writes need a stronger step and are disabled on a view without a verified session; small screens keep target sizes and show the same quality markers; remote latency is shown so the operator knows the age of the data. | C |
| OI-13 | Feedback after a command distinguishes sent, accepted by the device, and effect observed in the process value. "Sent" is never shown as "done". | C |
| OI-14 | Every error message says what happened, what state the process is in now, and the next safe step. | B (Nielsen 9) |

Cross-links: copy in `ux-copy-ptbr`; tool contracts in `tool-contract-design`; write path review in `confirmed-write-review`.
