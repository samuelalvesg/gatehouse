# Provenance

- type: derived
- source: https://github.com/anthropics/knowledge-work-plugins (upstream path `engineering/skills/incident-response/SKILL.md`)
- license: Apache-2.0 (© Anthropic)
- commit: NOT VERIFIED (not recorded when the skill was copied; see `template/.claude/NOTICE.md`)
- copied: NOT VERIFIED
- changes: rewritten and adapted; no connectors to external services; sections added on 2026-11-24 to cover the upstream structure (text written here)
- last_checked: 2026-11-24 (upstream HEAD 5e504ae; word overlap with the upstream file 0.12-0.20, consistent with a rewrite; copy commit still not recorded)
- coverage (2026-11-24): upstream sections: usage, modes, how it works, tips (tool-specific connectors section). covered: severity, timeline, 5 whys, communication, went well/poorly, lessons, action items. Not carried over on purpose: modes and connector sections: they describe the source tool, not the method.
- changes (2026-11-30): description rewritten to state when to use the skill (third person, trigger phrase); body unchanged.
- changes (2026-12-18): frontmatter `disable-model-invocation: true` (runs only by `/incident-postmortem`; its description leaves the skill listing of every session).
