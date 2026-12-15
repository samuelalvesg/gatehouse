# Provenance

- type: copy
- source: https://github.com/cloudflare/security-audit-skill
- commit: c1c8a8c
- date: 2026-11-13
- license: MIT (Cloudflare); LICENSE file ships with the skill
- changes: verbatim copy except the derived sections added to AI-AND-LLM.md and ATTACK-CLASSES.md listed below; an upstream resync must keep those sections (per the author's declaration, 2026-11-24)
- last_checked: 2026-11-26 (classification only; upstream not re-compared in this check)

## Derived defensive criteria from Claude-BugHunter (2026-12-02)

Shared fields for the entries below:

- type: derived
- source: https://github.com/elementalsouls/Claude-BugHunter
- commit: d7fd6ce39697d6b7f1c2aa777eb3d732e3908be4
- source_skills: hunt-cicd, hunt-jwt-crypto, hunt-file-upload, hunt-llm-ai, hunt-sqli, hunt-nosqli, hunt-deserialization
- license: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/; content by Sachin Sharma (elementalsouls), CC BY 4.0, per the repo's LICENSE-CONTENT: "Attribution 4.0 International"); code MIT (LICENSE: "MIT License", Copyright (c) 2026 Sachin Sharma)
- attribution_notice: NOTICE of the source repo, quoted exactly: "This repository is dual-licensed: code under the MIT License (see LICENSE), and documentation/skill content under CC BY 4.0 (see LICENSE-CONTENT)." Also: "References and recipes for installing upstream community skills, which retain their original licenses (typically MIT). See docs/credits.md for attribution."
- attribution_credits: docs/credits.md of the source repo states that the hunt-* skills are "the author's work, with content derived from publicly disclosed bug-bounty reports" (quoted from the credits file, not from the NOTICE).
- changes: only the defensive review criteria were kept. Payloads, bypass tables, exploit steps, reconnaissance commands, bounty-report references and CVE walkthroughs were not copied. Written in English. Each file was reworded as review checks with a "good looks like" line. For hunt-sqli and hunt-nosqli only the root-cause and defence-relevant text was used; their payload, WAF bypass, UNION and scenario sections were read by heading and not used.
- date: 2026-12-02
- last_checked: 2026-12-02 (derived; upstream not re-compared after this date)

- file: CI-PIPELINE-REVIEW.md
  - derived_from: hunt-cicd
  - type: derived
  - commit: d7fd6ce39697d6b7f1c2aa777eb3d732e3908be4
  - last_checked: 2026-12-02

- file: JWT-AND-TOKENS.md
  - derived_from: hunt-jwt-crypto
  - type: derived
  - commit: d7fd6ce39697d6b7f1c2aa777eb3d732e3908be4
  - last_checked: 2026-12-02

- file: FILE-UPLOAD.md
  - derived_from: hunt-file-upload
  - type: derived
  - commit: d7fd6ce39697d6b7f1c2aa777eb3d732e3908be4
  - last_checked: 2026-12-02

- file: AI-AND-LLM.md (section "Indirect prompt injection and tool permissions")
  - derived_from: hunt-llm-ai
  - type: derived
  - commit: d7fd6ce39697d6b7f1c2aa777eb3d732e3908be4
  - last_checked: 2026-12-02

- file: ATTACK-CLASSES.md (section "Injection review criteria" and "Deserialization review criteria")
  - derived_from: hunt-sqli, hunt-nosqli, hunt-deserialization
  - type: derived
  - commit: d7fd6ce39697d6b7f1c2aa777eb3d732e3908be4
  - last_checked: 2026-12-02
