---
name: hostile-corpus-testing
description: "How to build and maintain a shared corpus of hostile inputs replayed by every implementation of a parser or sanitiser, with exact expected outputs, seeded fuzzing, property tests and differential tests. Use when a sanitiser, parser or limit is added or changed, when a bug is found in input handling, or when two implementations of the same rule must agree."
---

> Before acting, read `SPECIFICS.md` in this skill's folder if it exists. It holds this repository's exact paths, commands and rules. Start your answer with one line: `SPECIFICS: read` or `SPECIFICS: absent`.

# Hostile corpus testing

A corpus is data, not code: the same cases run in every language and every face, so one rule has one proof. It complements `fault-injection-testing` (techniques) with a shared, versioned set of cases.

## Case format (one file per group)

```json
{ "format": 1, "name": "<group>", "proves": "<one line>", "threat": ["<id>"],
  "cases": [ { "id": "<kebab-id>", "fn": "<function>", "ctx": "<context or mode>",
               "input": "<literal>" ,
               "expect": { "output": "<exact string>", "ok": true, "issue_codes": ["<code>"] } } ] }
```

- `input` is a literal, or `input_gen` (for example `repeat unit, count`): the runner generates large inputs, they are never stored.
- `expect` is an exact string or a code list. "Does not crash" alone is not an expectation.
- Every case is also checked for **determinism** (run twice, same bytes) and **idempotence** (`f(f(x)) == f(x)`).
- A case may name the implementations it runs on while another implementation is being retired.
- A manifest lists every file with its hash; the runner fails on a file that is not in it, and on a hash mismatch.

## Procedure

1. **Add the case before the fix.** A bug found in input handling gets a corpus case that fails first (regression rule), then the fix, then the case stays.
2. **Group by threat**, not by function, so a threat row points to its cases.
3. **Invariants as properties**: output contains no forbidden character class; output reparses; output length is bounded; clamps hold; `parse(canonical(parse(x))) == parse(x)`; the hash is stable across key order.
4. **Fuzz**: one target per entry point; oracle is no panic, no hang beyond the budget, invariants hold; seed with the goldens and the corpus; short seeded run on every change, long run weekly and before a release; keep the grown corpus as an artifact.
5. **Differential**: two implementations of one rule replay the same corpus and compare canonical output; the test disappears when one implementation is replaced by a call to the other, and becomes "the face returns the facade bytes".
6. **Cover the classes**: control and bidi characters, single-byte C1, overlong and invalid UTF-8, multi-byte length limits, huge or deep inputs, duplicate keys, numeric extremes, entity expansion, external references, homoglyph ids.
7. **Report** what ran: seeds, durations and counts, or `NOT RUN`.

## Related skills
- `fault-injection-testing`: techniques and tools.
- `test-strategy`: where the corpus sits in the test levels.
- `test-mutation-audit`: check that removing a control fails a case.
- `screen-document-security`: the controls the corpus proves.
