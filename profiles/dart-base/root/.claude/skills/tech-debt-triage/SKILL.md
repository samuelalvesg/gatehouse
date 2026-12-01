---
name: tech-debt-triage
description: Analyzes, categorizes and prioritizes technical debt, legacy code and architectural inconsistencies into actionable backlog tasks with a risk and reward balance. Use when planning debt reduction or auditing legacy code.
---

> Before acting, read `.claude/skills/tech-debt-triage/SPECIFICS.md` if it exists. It holds this repository's exact paths, commands and rules. Start your answer with one line: `SPECIFICS: read` or `SPECIFICS: absent`.
# Debt Categories
1. **Architecture & Design**: Broken boundaries, cyclic dependencies, missing abstractions.
2. **Code Quality**: Duplicated logic, monolithic methods, missing type safety.
3. **Testing**: Flaky tests, slow test suites, missing edge case regression tests.
4. **Dependencies**: Deprecated libraries, unpatched CVEs, outdated major versions.
5. **Documentation**: Stale specifications, missing setup guides, undocumented contracts.

# Triage Matrix
| Impact \ Effort | Low Effort | High Effort |
|---|---|---|
| **High Impact** | Quick Win (Immediate) | Major Project (Plan Sprint) |
| **Low Impact** | Opportunistic (During touch) | Low Priority / Defer |

# Output Format
`ID | Category | File / Module | Impact (High/Med/Low) | Effort (Low/Med/High) | Remediation Plan`

# Additional guidance
- First check `the known-issues file` and the technical-audits backlog folder: not a "new discovery" if already there.
- Score: `Priority = (Impact + Risk) × (6 − Effort)`, each 1–5; measure by command (`wc -l`, `grep -c`, `dotnet list package --vulnerable`), do not eyeball.
- File as an item in the technical-audits backlog folder + a line in the the backlog index index. One refactoring per diff (`code-smell-eliminator`). Executors: `@refactoring-architect` (code), `@sre-database` (database/infra), `@secops-engineer` (dependencies). Output ≤20 lines: `ITEM | category | I | R | E | priority | evidence | phase`.
