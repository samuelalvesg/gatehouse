---
name: agent-config-review
description: Reviews a repository's whole agent configuration (rules, SPECIFICS.md, skills, agents, hooks, settings, CLAUDE.md and AGENTS.md) against the code and the current decisions. Use when asked to review the agent setup, rules or specifics, after a decision changes, or after a skill sync.
disable-model-invocation: true
---

# Agent configuration review

Everything a repository owns goes stale, and copies of the shared parts drift. Review one repository at a time.

1. Run the mechanical check: `python3 <gatehouse>/scripts/review-repo.py <repo>` (read-only).
2. Go through each area. The script finds paths and drift; truth needs a search or a command.

| Area | Look for |
|---|---|
| `.claude/rules/` | still true, scoped with `paths` when it applies to some files only, no repeat of generic rules |
| `SPECIFICS.md` | commands run, paths exist, nothing already in the skill core |
| Skills and agents | differences from gatehouse are intended; unused ones; local ones worth promoting |
| Hooks and settings | present, not blocking legitimate work, no stale allow rule, no secret |
| `CLAUDE.md`, `AGENTS.md` | short; detail moved to rules or skills; no decision stated twice |
| Memory and handoff | notes that the code or a newer decision contradicts |

3. Classify each entry:

| Verdict | When | Action |
|---|---|---|
| keep | true and only this repository needs it | none |
| fix | stale path, command, name or number | correct it |
| remove | repeats a generic rule or the skill core, or no longer applies | delete it |
| promote | true for any repository | propose it to gatehouse, without private names |
| add | a decision in force that nothing records | write it, with its source |

4. A decision that changed wins over the older text. Do not invent one: list open questions.
5. Report the table per area, what was checked and what was not. Edit only after the owner agrees.
