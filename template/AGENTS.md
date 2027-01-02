# AGENTS.md - Brief for AI agents

The single canonical file for any agent (Claude Code, Cursor, Aider…).
`CLAUDE.md` points here. Detailed facts live in the linked files, not here.

## What the project is
<one sentence: what it is, stack, who uses it>

## Repository map
| Folder | Content |
|---|---|
| `<folder>` | <...> |

## Where to read before changing something
| Task | Read first |
|---|---|
| <task> | <link> |

## Critical conventions
- **Tests in every implementation**: every code PR has unit and integration tests for the change; a bug fix has a regression test. Reuse the existing helpers.
- **Language**: code, comments and test names are in English. Documents you create or touch are in English; a legacy document that you do not touch stays in its language until you edit it, then it is converted to English. Identifiers, variables, configuration keys and values, environment variables, commit messages and PR titles and descriptions are in English too. Text shown to the user follows <project language>. Code you touch is converted to English in the same change, keeping public names working (configuration alias, deprecated proto field, schema migration, old environment variable read with a warning); files the change does not touch wait for the slice-audit conversion (`vertical-slice-review`, with Haiku translating).
- **Comments**: only the non-obvious **why**. Never history ("it used to be X") and never what the name already says; that belongs in `git blame` and in the commit.
- **Reuse instead of duplicating.** A finding or debt goes to the **backlog**, not to the chat.
- **Documentation**: a claim about the code's state only with `grep` or reading in this session; otherwise "not verified". Numbers in documents come from a script.
- **Number of PRs**: as few as possible. Gather related changes into one PR, as a **draft**; mark it ready only at the end. CI runs only when a PR is marked ready for review. The user does the merge.
- **Git**: commit and push only when the user asks; never directly on the main branch; never `--force` or `reset --hard` on someone else's branch.
- **AI tools in the product** (when the product has an assistant or AI tools): every tool declares its risk: Low (reads), Reversible (writes that can be undone) or External (reaches people or systems outside the product). Reversible and External tools produce a draft that a person with permission approves in the app before anything is written or sent, and they are never offered to runs without a person (bots, schedules, workflows triggered by events). The spec of a new tool states its risk; no tool has a default.
- **Developer tools in the app** (overlays, debug panels, on-screen logs, test switches): they show by themselves only in debug builds. In a release build their settings group stays hidden until the user taps the version number in the About screen seven times; a short message counts down from the fourth tap and confirms at the seventh; the unlock is kept on the device and can be locked again. Every developer setting is off by default and changes nothing for the user while off. Tests: the group is hidden in release, seven taps unlock it, and it locks again.

## Agent team (`.agents/agents/`, `.agents/skills/`)
Pipeline: `@spec-analyst` → `@architect` → `@developer` (one copy per stack) → `@qa-engineer` → `@reviewer`.
By trigger: `@secops-engineer` (security, dependencies, release), `@sre-database` (migration, query, telemetry), `@refactoring-architect` (debt, separate diff), `@copywriter-humanizer` (writing and humanized review of documents, PRs, issues and UI text).

- **One owner at a time.** Only `@architect` and `@spec-analyst` change spec and contract; only developers change production code; only `@qa-engineer` changes acceptance tests; `@reviewer` and `@secops-engineer` only read.
- **Shared state.** The handoff and the backlog item are the only shared state. The receiver reads the item's `## Spec` and the handoff's `DECISIONS` before acting, and does not inherit chat context. Protocol keywords and fields are in English, because agents parse them (≤25 lines):
```
HANDOFF @de → @para
ITEM: <caminho do item de backlog>
SCOPE: <arquivos/módulos que PODEM mudar>
OUT: <o que NÃO mexer>
CONTRACT: <rota/DTO/evento, antes → depois>
SCENARIOS: <ids da spec que o QA vai testar>
RISKS: <migration? contrato? multi-tenant?>
DECISIONS: <decisões já tomadas, cada uma com ADR ou id da spec>
OPEN: <perguntas para o usuário ou para o próximo agente>
PLATFORMS: <cliente multiplataforma: matriz por alvo + stubs, skill platform-compat; senão n/a>
ORDER: <quem primeiro>
ENVIRONMENT: <shell? ferramentas que faltam>
```
- **Return** (keywords in English, as agents parse them): `RETURN @de → @para | STATUS: OK|BLOCKED|DIVERGENT` + DONE / NOT RUN / PENDING + `CALLS: tools=<n> tokens=<n|NOT VERIFIED> source=<ollama|harness|manual>`. Outside SCOPE or a divergent spec → `BLOCKED` to `@architect`; never expand the scope alone.
- **Prefer one agent.** This is a recommendation until two weeks of `CALLS` data exist. Bring in a specialist only for a trigger (contract change, security, migration, cross-layer scope); the handoff records the trigger or "none (single agent)". QA and reviewer keep separate contexts, because independent verification is a valid reason to split.
- In Claude Code: the `Agent` tool with `subagent_type: <name>` and the literal handoff as the prompt (the subagent does not inherit the conversation). Without subagents: open `.claude/agents/<name>.md` and switch role by writing `[ROLE: @name]`.

**Test levels:** developer agents implement, write tests and commit, and run no tests (`VERIFY` block with `NOT RUN`); the full gate runs once per integration (L2) and on the final head before ready (L3), by the main session or QA - see the Gate levels section of `verify-delivery` and the always-loaded rule `gate-cadence`, which also lists the coordinator's skill for each moment of a round.

**Hard limits (no agent does these alone):** merge or a PR marked ready without green tests; touching credentials, `.env` or production; deleting what it did not create; sending data to an external service; weakening, skipping or deleting a test to make it pass.

## Useful commands
<build / test / lint>
