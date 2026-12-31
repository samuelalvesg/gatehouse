---
name: graph-mapping
description: Maps dependencies and blast radius (callers, dependents) of a symbol. Reads the generated graph report first, then confirms each claim with grep. Use before modifying code that other code may depend on.
---

> Before acting, read `SPECIFICS.md` in this skill's folder if it exists. It holds this repository's exact paths, commands and rules. Start your answer with one line: `SPECIFICS: read` or `SPECIFICS: absent`.

# Objective
Answer with concrete evidence: **What breaks or changes if I modify X?** Without scanning the whole repository.

# Procedure
1. **Target**: the symbol, file or endpoint.
2. **Map first**: read the generated graph report of the repository (path in SPECIFICS) by section; never whole. Use it to pick the neighbourhood and the first hops. Never open the raw `graph.json` (tens of MB).
3. **Check freshness**: the report header carries its date. The graphs are built from the committed `HEAD`, so uncommitted edits and new untracked files are invisible to them; confirm those with `grep` only. If the target changed since then (`git log --since=<date> -- <path>`), regenerate with the generator named in SPECIFICS, or mark the claim "not re-checked".
4. **Confirm with grep** (the claim of use comes only from here). Search commands per language are in SPECIFICS; in general, grep the symbol's name across the sources, and check registrations (DI containers, routers, event handlers) that do not show as a direct call.
5. **Classify edges**: direct caller, transitive caller (max 2 hops), covering test, DI/config, external contract (app, webhook, public API). Mark boundary crossings: module, tenant, backend-frontend, submodule.
6. **Stop** once the blast radius is bounded.

# Output (at most 30 lines)
```
TARGET: <symbol>
DIRECT: path:line ...
TRANSITIVE: ...
COVERING TESTS: ...
EXTERNAL CONTRACT: yes/no (details)
RISK: low|medium|high + rationale
NOT VERIFIED: ...
```

# Rules
- Put the output block in the pull request body, or in the handoff when there is no pull request yet (rule `dependency-map`): the graph is not committed, so the block is the record.
- Report only observed facts. Dynamic reflection or convention-based DI without a test is `NOT VERIFIED`.
- The graph suggests where to look; it does not prove a dependency. Only `grep` or a resolved index (if the project has one; see SPECIFICS) confirms one.
- Do not install graph tools without the user's request.

# Known limits (measured on one build; recheck after a regeneration)
- Qualified calls such as `module::Type::method` may be missed.
- Some languages show interface relations but few calls.
- Protocol and manifest files may yield no symbols.
- Above a few thousand nodes the HTML view is aggregated.
