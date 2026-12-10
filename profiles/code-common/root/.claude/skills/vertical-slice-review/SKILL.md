---
name: vertical-slice-review
description: Procedure for reviewing one end-to-end feature slice (client to database and back, plus the failure path of every hop) across the repositories or layers it touches. Use for a full-project audit and for any review where the defect may live between layers (data loss, silent failure, tenant isolation).
---

> Before acting, read `SPECIFICS.md` in this skill's folder if it exists. It holds this repository's exact paths, commands and rules. Start your answer with one line: `SPECIFICS: read` or `SPECIFICS: absent`.

# Vertical slice review

One slice at a time, followed through every hop and every failure path. This skill is the procedure; the project's backlog or tracker holds the queue of slices.

## What a slice is
One feature followed through every hop: screen or client -> state or provider -> network call (HTTP, gRPC, WebSocket) -> handler -> service -> repository -> migration -> queue or event -> consumer -> test. Not a layer ("all controllers"). The slice is closed when every hop was read **with its failure path**.

## Steps
1. Write the scope first: the hop list with `file:line` entry points (from a dependency map or search, verified now), the repositories touched, and what is out of scope. No review yet.
2. Read every hop and answer the failure questions below for each one.
3. Run the security checklist (`owasp-sanitizer`) on the same hops: secrets, auth, tenant isolation, input size and rate limits.
4. Audit the tests of the slice (`test-mutation-audit`): list the hops with no test on the failure path.
5. Fixes are **never** in the review diff: one change per repository, regression test first.

## Failure questions (answer each per hop, "not applicable" is an answer)
- Disk or I/O error: does the code stop, degrade or continue as if it worked? Is it logged above debug level?
- Auth error (expired token, wrong credentials, TLS refusal): is it classified as the caller's fault, the data's fault or temporary? A 4xx treated as "bad row" loses data.
- Timeout and partial failure: is the cursor, ack or commit advanced before the work is durable?
- Missing tenant, missing role, null context: does it fail closed?
- Same message twice, or out of order: is it idempotent?
- Limits: size, rate, time. Can hostile or huge input exhaust memory, disk or a lock?
- Does an error vanish (empty catch, debug-only log, swallowed result, ignored status code)?
- Does a test exercise this path, or only the happy path?

## Rules for the review
- Read-only unless the role says otherwise. Do not push, merge, or edit another reviewer's scope.
- Every finding has `file:line`, the observed behavior, the expected behavior and the evidence level (`OBSERVED` = read or ran it; `HYPOTHESIS` = not verified). Say what was **not** run.
- Re-check against the code in this session; never copy a status claim from another document. Check the project's known-issues list before calling something new.
- Numbers in the report come from a command, written next to the number.
- Severity: BLOCKER (data loss, security, silent failure) / CORRECT / SUGGESTION (max 3).
- Group findings by root cause; do not list the same defect once per hop.
- Do not weaken, skip or delete a test.

## Subagent prompt template (a subagent does not inherit the conversation)
```
Slice <name>. Role: <reviewer|security|qa>. Read-only.
Files: <the slice file list>; read only these, plus the files they call.
Read first: the project's code rules and known-issues list, skills <names>.
Answer the failure questions of vertical-slice-review for every hop.
Report: verdict, findings with severity, file:line, evidence level, what was NOT run.
```

## Output and closing
- Findings go to the project's backlog, one item per root cause, never only to the chat. The chat gets the verdict, the decisions needed and the links.
- Close the slice only with zero open BLOCKERs; list each blocked hop with its item id.
- When interrupting mid-slice, record the slice, the hop reached, the findings so far and what was not run.

## Publishing a PR review
- One review per PR, with the findings as inline comments on the line they concern, not a general comment.
- A line outside the diff hunks is refused: check the line in the head file first.
- Mark a file as viewed only if it was actually read, not skimmed.
- Post only after the author or the owner of the review approves the text. Never mark a PR as ready, approve or merge.
