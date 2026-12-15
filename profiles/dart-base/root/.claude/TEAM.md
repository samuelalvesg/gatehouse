# Agent team

How the agents in `.claude/agents/` work together in this repository. The
project's own rules (language, commit and PR conventions, style) live in its
`AGENTS.md` or `CONTRIBUTING.md`; where they differ from this file, they win.

## Pipeline

`@spec-analyst` → `@architect` → `@developer` → `@qa-engineer` → `@reviewer`.

By trigger only, not on every diff: `@secops-engineer` (security, dependencies,
release), `@refactoring-architect` (debt, in a diff separate from features),
`@copywriter-humanizer` (docs, PRs, issues, UI text).

- One owner at a time. Only `@architect` and `@spec-analyst` change specs and
  contracts; only `@developer` changes production code; only `@qa-engineer`
  changes acceptance tests; `@reviewer` and `@secops-engineer` only read.
- The handoff and the backlog item are the only shared state between agents (25 lines at most). Agents do not inherit chat context.

```
HANDOFF @from → @to
ITEM: <backlog item or issue>
SCOPE: <files/modules that MAY change>
OUT: <what must NOT be touched>
CONTRACT: <public API, before → after>
SCENARIOS: <spec scenario ids the QA will test>
RISKS: <public API break? generated code? new dependency?>
DECISIONS: <decisions already taken, each with its ADR or spec id>
OPEN: <questions for the user or the next agent>
PLATFORMS: <multi-platform client: matrix per target + stubs, skill platform-compat; else n/a>
ORDER: <who goes first>
ENVIRONMENT: <shell? tools that are missing?>
```

- Return: `RETURN @from → @to | STATUS: OK|BLOCKED|DIVERGENT` followed by
  DONE (done) / NOT RUN (not run, with the reason) / PENDING (open).
  Outside the SCOPE, or a spec that diverges → `BLOCKED` to `@architect`;
  never expand the scope alone.
- In Claude Code, call the `Agent` tool with `subagent_type: <name>` and the
  handoff verbatim as the prompt (a subagent does not inherit the
  conversation). Without subagents, open `.claude/agents/<name>.md` and switch
  role by writing `[ROLE: @name]`.

## Delivery gate

Skill `verify-delivery` holds this repository's real commands. A missing tool
or a command that did not run is reported as `NOT RUN: <reason>`, never
as green.

## Hard limits (no agent does these alone)

- Merge, or mark a PR ready, without green tests.
- Touch credentials, secrets, `.env` or anything in production.
- Delete what it did not create; send data to an external service.
- Weaken, skip or delete a test to make it pass.
- Commit or push unless the user asked; push to the main branch; force-push.
