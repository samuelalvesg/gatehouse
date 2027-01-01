<!-- check-doc-paths: ignore-file -->
# Provenance: Elephant-Goldfish Model (EGM)

- source: https://github.com/google/elephant-goldfish-model
- ref: `v0.2.0`, commit `95a088f4348798a1e0053d026d27d9b4b81ec613`
- license: Apache-2.0, copyright Google LLC (see `LICENSE` in this folder)
- upstream note: not an officially supported Google product
- vendored by: `scripts/egm/sync_egm.py` (base `.agents`)
- kind: derived work (Apache-2.0 section 4b: modified files are listed below)

## Mechanical changes (every copied text file)

- `${CLAUDE_PLUGIN_ROOT}/skills/` became `.agents/skills/`; any other `${CLAUDE_PLUGIN_ROOT}` became `.agents/egm`.
- Namespaced agent types `egm:egm-*` became `egm-*` (project agents have no plugin namespace).
- In skills, links `../../resources/`, `../../docs/`, `../../agents/`, `../../TESTING.md` point into `../../egm/`.
- In `egm/docs/`, links `../skills/` became `../../skills/`.
- In `egm-draft/SKILL.md`, the example link `[design draft](/absolute/project/design_draft.md)` is split in two code spans, so the repository link check does not read it as a link.
- Claude adapters moved from `.claude-plugin/agents/<persona>.md` to `agents/<name>.md`.
- Markdown files under `egm/` without frontmatter start with `<!-- check-doc-paths: ignore-file -->`, because they cite upstream paths.
- Not copied: tests, site, tools, scripts, host manifests other than Claude, OpenSpec CLI (optional upstream).

## Files with a `gatehouse-local` line inserted after the frontmatter

The line sends the reader to `egm/LOCAL.md`, which holds every semantic change.

- `skills/egm-bootstrap/SKILL.md`
- `skills/egm-brainstorm/SKILL.md`
- `skills/egm-draft/SKILL.md`
- `skills/egm-drift-report/SKILL.md`
- `skills/egm-lite/SKILL.md`
- `skills/egm-resolve/SKILL.md`
- `skills/egm-review/SKILL.md`
- `skills/egm-review-loop/SKILL.md`
- `agents/egm-bootstrap-orchestrator.md (from .claude-plugin/agents/bootstrap_orchestrator.md)`
- `agents/egm-codebase-details.md (from .claude-plugin/agents/codebase_details.md)`
- `agents/egm-comprehension.md (from .claude-plugin/agents/comprehension.md)`
- `agents/egm-design.md (from .claude-plugin/agents/design_critic.md)`
- `agents/egm-implementation-readiness.md (from .claude-plugin/agents/implementation_readiness.md)`
- `agents/egm-inventive-catalyst.md (from .claude-plugin/agents/inventive_catalyst.md)`
- `agents/egm-structural.md (from .claude-plugin/agents/structural.md)`
- `agents/egm-style.md (from .claude-plugin/agents/style.md)`
- `agents/egm-synthesizer.md (from .claude-plugin/agents/synthesizer.md)`
- `agents/egm-zoom-out.md (from .claude-plugin/agents/zoom_out.md)`
- `egm/agents/bootstrap_orchestrator.md`
- `egm/agents/codebase_details.md`
- `egm/agents/comprehension.md`
- `egm/agents/design_critic.md`
- `egm/agents/implementation_readiness.md`
- `egm/agents/inventive_catalyst.md`
- `egm/agents/structural.md`
- `egm/agents/style.md`
- `egm/agents/synthesizer.md`
- `egm/agents/zoom_out.md`
