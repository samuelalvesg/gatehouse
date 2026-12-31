# Dependency map

The generated code graph (skill `graph-mapping`; paths and the command in its `SPECIFICS.md`) is a step, not a suggestion. Each use leaves a record, because the graph output itself is not committed.

- **Start of a round or gate:** regenerate the graph from the gate branch's `HEAD` before the first work branch starts. The round report records the graph's date and the commit it was built from. Where the graph cannot be built (tool missing, sibling repository not cloned), the report says `graph: not verified` and why.
- **A change to code that other code depends on** (a shared package, a public type, a proto or schema, a function with callers outside its module): run `graph-mapping` before editing and put its output block (`TARGET`, `DIRECT`, `TRANSITIVE`, `COVERING TESTS`, `EXTERNAL CONTRACT`, `RISK`, `NOT VERIFIED`) in the pull request body, or in the handoff when no pull request exists yet.
- **Reviews of documents (EGM):** give reviewers the graph report sections for the packages the document touches as review context.
- A block whose graph is older than the target's last change says so in `NOT VERIFIED`; the claims in it still come from `grep`, never from the graph alone.
