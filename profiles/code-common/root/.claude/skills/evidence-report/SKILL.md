---
name: evidence-report
description: Generates fact-based evidence reports for code reviews, QA audits and security assessments, where every claim links to concrete lines of code or test executions. Use when a review, audit or assessment must be reported with proof.
---

> Before acting, read `.claude/skills/evidence-report/SPECIFICS.md` if it exists. It holds this repository's exact paths, commands and rules. Start your answer with one line: `SPECIFICS: read` or `SPECIFICS: absent`.
# Evidence Reporting Standards
- Zero unverified assumptions: Every finding must include `file:line`, the observed behavior, and the expected behavior.
- Reproducible steps: Include the exact command or test invocation used to verify the condition.
- Severity classification:
  - **BLOCKER**: Prevents merge/release; data corruption, security vulnerability, contract violation.
  - **CORRECT**: Functional defect, missing test, unhandled edge case.
  - **SUGGESTION**: Style refinement, non-blocking cleanup (maximum 3 suggestions).

# Report Template (<= 40 lines)
```markdown
# Evidence Report: <Task / PR Title>
- **Date**: YYYY-MM-DD
- **Scope**: <Files / Components verified>

## Findings
1. [<SEVERITY>] `<path/to/file>:<line>`
   - **Observed**: <Actual behavior / defect>
   - **Expected**: <Contract / Spec requirement>
   - **Remediation**: <Concrete fix>

## Verification
- Tests executed: `<command>` -> PASS / FAIL

## Verdict
APPROVED | APPROVED WITH NOTES | REJECTED
```
