# Gate cadence and the coordinator's skills

Always loaded. The full gate is the slowest step of a round. This rule says when it runs and which skill the coordinator (the main session) uses at each moment. No hook enforces it, so before any gate run, say its level (L2, L3 or a rerun of a failed step) and why.

- Developer agents, and the skills they load, run no tests, analyzers or check scripts. `VERIFY` lists each command as `NOT RUN: gate runs at L2`.
- The full gate (skill `verify-delivery`, L2) runs once per integration, on the branch where the agents' branches were merged, by the main session or `@qa-engineer`. Never per slice, commit, merge, agent return or review.
- A red step: fix it, then rerun only that step or that test (the gate script's step, `cargo test -p <crate> <name>`, `flutter test <file>`). A final full L2 only when the fixes touched files outside the failing step.
- L3, before a PR is marked ready: reuse the L2 block when the head SHA is unchanged; run L2 again only if something else was pushed after it.
- A test that fails once and passes with no code change is flaky: record it (skill `test-reliability`) and do not rerun the whole gate for it.
- QA and the reviewer cite the L2 block and do not rerun the gate; a developer's `NOT RUN` is expected, not a finding.
- Cheap steps first: format and lint run before the long test steps, so a format error does not cost a full test run.

## Which skill the coordinator uses, and when

| Moment | Skill |
|---|---|
| Start of a round or a gate | `graph-mapping` (rule `dependency-map`) |
| A plan or a round goal changes | `egm-drift-report`, then `egm-review` or `egm-lite` as the EGM `LOCAL.md` §2 says |
| Dispatching agents | the handoff format in `AGENTS.md`; one agent unless there is a trigger |
| The agents' branches are merged | `verify-delivery`, L2, once |
| A test fails twice with no code change | `test-reliability` |
| Before a PR is marked ready | `verify-delivery`, L3 |
| Close of a round | `egm-drift-report` |
