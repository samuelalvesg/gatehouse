---
name: incident-postmortem
description: Generates blameless post-mortem analysis of incidents, regressions or production bugs, covering root cause, timeline, contributing factors and preventive measures. Use after an incident, regression or production bug.
disable-model-invocation: true
---

> Before acting, read `SPECIFICS.md` in this skill's folder if it exists. It holds this repository's exact paths, commands and rules. Start your answer with one line: `SPECIFICS: read` or `SPECIFICS: absent`.
# Principles
- Blameless culture: Analyze system flaws, missing safeguards, and process gaps, never individual human error.
- Fact-driven: Base timeline and causal factors strictly on logs, metrics, telemetry, and commit history.
- Actionable outcomes: Every identified contributing factor must produce a preventive task, alert, or automated test.

# Structure
1. **Summary**: Brief description of the incident, impact (downtime, data loss, affected users), and duration.
2. **Timeline (UTC)**: Sequential events from onset to detection, mitigation, and full resolution.
3. **Root Cause Analysis (5 Whys)**: Deep causal chain leading to the underlying systemic failure.
4. **Trigger & Blast Radius**: What specifically triggered the failure and what components were affected.
5. **Detection & Response**: How the incident was identified (automated alerts vs user reports) and effectiveness of playbooks.
6. **Action Items (Preventive Safeguards)**:
   - Type (Test | Monitoring | Architecture | Process) | Action | Owner | Priority

# Output
Standard markdown document saved under `docs/incidents/YYYY-MM-DD-incident-title.md`.

# Response
- Production actions (rollback, data fixes, config changes) belong to the user: propose them, and run one only when asked.
- Revert before fixing, and read the runbook first; a fix goes in after service is restored.

# Communication
- During the incident: one status update per interval, with current status, actions taken, next steps. Facts only; name the owner of each next step.
- After: share the postmortem with everyone affected, and keep the timeline in UTC.
- Never send customer or external communications; draft them for the owner.

# Review
- What went well: detection, response and tools that worked, so they are kept.
- What went poorly: detection gaps, slow handoffs, missing runbook steps.
- Lessons learned: one sentence per lesson, each tied to an action item.

# Severity
- SEV1: service down for everyone. SEV2: a main function degraded. SEV3: a minor function, some users. SEV4: cosmetic.
- Set the severity from impact, not from how alarming the report sounds; change it as facts arrive.
