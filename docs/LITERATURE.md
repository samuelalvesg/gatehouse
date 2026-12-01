# Literature registry

Sources behind the patterns in [PATTERNS.md](PATTERNS.md). Each item has a stable ID (`L01`...). Cite the ID in a skill or a pattern, never a bare claim.

**Verified** column:
- `opened`: the full text or official page was read in the session (browser, 2026-11-30 unless noted).
- `snippet`: only a search result or abstract was read.
- `memory`: written from prior knowledge, not checked. Do not quote until verified (see the pending list below).

| ID | Source | Link | What we take from it | Verified |
|---|---|---|---|---|
| L01 | Nielsen Norman Group, *10 Usability Heuristics for User Interface Design* (1994, updated) | https://www.nngroup.com/articles/ten-usability-heuristics/ | Ten broad heuristics used in heuristic evaluation | snippet (names); wording memory |
| L02 | W3C, *What's New in WCAG 2.2* (WAI) and WCAG 2.2 Recommendation (5 Oct 2023) | https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/ | Levels: 2.4.11 Focus Not Obscured (Minimum), 2.5.7 Dragging Movements, 2.5.8 Target Size (Minimum), 3.3.8 Accessible Authentication (Minimum) are **AA**; 3.2.6 Consistent Help and 3.3.7 Redundant Entry are **A**. The full criteria text was not read | opened (new-in-22 page); criteria text memory |
| L03 | Material Design 3, *Breakpoints* (formerly window size classes) | https://m3.material.io/foundations/layout/breakpoints/overview | Five breakpoints: compact under 600 dp; medium 600–839; expanded 840–1199; large 1200–1599; extra-large 1600+. Panes: compact 1; medium 1 (2 only for low-density content); expanded 1–2; large 1–2; extra-large 1–3. Five questions when moving across breakpoints: reveal, divide, resize, reposition, swap. Keep 40–60 characters per line | opened |
| L04 | Nielsen, *Usability Engineering* (1993), response-time limits (based on Miller, 1968) | (book) | 0.1 s feels instant, 1 s keeps the flow, 10 s is the attention limit | memory |
| L05 | Nielsen & Landauer (1993), the five-user model | https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/ | Five users find many problems; the 85% figure assumes a 31% per-user detection rate | snippet |
| L06 | Faulkner (2003), 60-participant sample study, reported in Fox (2015) | https://www.fcsm.gov/assets/files/docs/C2_Fox_2015FCSM.pdf | Five-person samples vary widely (worst group about 55% of problems) | snippet |
| L07 | Morville, *User Experience Honeycomb* (2004) | https://semanticstudios.com/user_experience_design/ (secondary) | Seven facets: useful, usable, desirable, findable, accessible, credible, valuable | snippet (secondary) |
| L08 | Norman, *Emotional Design* (2004) | https://en.wikipedia.org/wiki/Emotional_design (secondary) | Three levels: visceral, behavioural, reflective | snippet (secondary) |
| L09 | Benedek & Miner (2002), Microsoft Product Reaction Cards | (paper) | A word list users choose from to describe a product's reaction | memory |
| L10 | Cetic.br, *TIC Domicílios 2024*, main results | https://cetic.br/media/analises/tic_domicilios_2024_principais_resultados.pdf | About 60% of internet users connect only by phone; 86% in the lowest-income class (press summary) | snippet |
| L11 | Google, *Web Vitals* (pt-BR page) | https://web.dev/articles/vitals?hl=pt-br | Good thresholds: LCP up to 2.5 s; INP up to 200 ms; CLS up to 0.1 | opened |
| L12 | Liu et al. (2023), *Lost in the Middle: How Language Models Use Long Contexts* | https://arxiv.org/abs/2307.03172 | Information in the middle of a long context is used less; performance is U-shaped | snippet (abstract) |
| L13 | Wei et al. (2022), *Chain-of-Thought Prompting Elicits Reasoning in Large Language Models* | https://arxiv.org/abs/2201.11903 | Step-by-step reasoning helps large models on reasoning tasks; gains on small models not shown | snippet (abstract) |
| L14 | Sclar et al. (2023), *Quantifying Language Models' Sensitivity to Spurious Features in Prompt Design* | https://arxiv.org/abs/2310.11324 | Formatting changes alone move accuracy by up to 76 points in few-shot settings (LLaMA-2-13B) | snippet (abstract) |
| L15 | Anthropic, *Skill authoring best practices* | https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices | Description: third person, what plus when, max 1,024 characters; name: max 64, lowercase, no reserved words (`anthropic`, `claude`). Body under 500 lines. References one level deep; table of contents above 100 lines. Concise, only context Claude lacks. Match freedom to fragility (high, medium, low). Validate-fix-repeat loops. Evaluation first: three scenarios and a baseline before writing; test on every model used (Haiku, Sonnet, Opus). Avoid time-sensitive text and too many options; give one default with an escape hatch | opened |
| L16 | Anthropic, *Use XML tags* (prompting) | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/use-xml-tags | Tags separate instructions, examples and data in a prompt | snippet |
| L17 | Anthropic, *Prompting best practices*, section "Be clear and direct" | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#be-clear-and-direct | "Tell Claude what to do instead of what not to do": "Your response should be composed of smoothly flowing prose paragraphs" instead of "Do not use markdown". Also: explain the reason for a rule; use 3–5 examples in `<example>` tags; long data at the top, query at the end (up to 30% better on multi-document inputs); quote the relevant parts first. The page is model-specific: each model has its own guide | opened |
| L18 | Wroblewski (2011), *Mobile First* | (book) | Design the smallest screen first, then add | memory |
| L19 | Anthropic, *How we built our multi-agent research system* (13 Jun 2025) | https://www.anthropic.com/research/multi-agent-research-system | Subagent brief needs objective, output format, tools and boundaries; multi-agent uses about 15× the tokens of chat; a poor fit for shared-context or dependency-heavy work, including most coding; token use explained 80% of variance; state saved to memory and passed as references | opened |
| L20 | Cognition, *Don't Build Multi-Agents* (2025) and *Multi-Agents: What's Actually Working* (2026) | https://cognition.ai/blog/dont-build-multi-agents | Share context; parallel agents make conflicting implicit decisions; single-threaded writes | snippet |
| L21 | Google Research, *Towards a Science of Scaling Agent Systems* (arXiv 2512.08296) | https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/ | Multi-agent variants degraded sequential tasks by 39–70% on non-software benchmarks; independent agents amplified errors 17.2× | snippet |
| L22 | Ollama, *Generate a completion* (API docs) | https://docs.ollama.com/api/generate | `prompt_eval_count`, `eval_count`, `total_duration` (nanoseconds) on the final response with `stream: false` | snippet |
| L23 | Material Design 3, component specs: dialogs, bottom sheets, side sheets, search, menus | https://m3.material.io/components/dialogs/specs | Widths in dp: basic dialog 280–560; bottom sheet up to 640; side sheet up to 400; search bar and docked view 360–720; baseline menu 112–280. Sibling pages under `/components/<name>/specs` | opened |
| L24 | Material Design 3, component guidelines: text fields, buttons, dialogs, snackbar, app bars | https://m3.material.io/components/text-fields/guidelines | Text fields and buttons do not stretch across large windows; full-screen dialogs are for compact only; snackbars scale with the text on medium and up; the app bar spans the window; a search field in it fills up to 312 dp, then half of the rest | opened |
| L25 | Android Developers, *Adaptive app quality, Tier 2* and *Adapt layout* | https://developer.android.com/docs/quality-guidelines/adaptive-app-quality/tier-2 | Bottom sheets, buttons and text fields are not full width on large screens; set a maximum width on content and components (https://developer.android.com/design/ui/mobile/guides/layout-and-content/adapt-layout) | opened |
| L26 | Flutter `material_ui` 1.11.0, package source | https://pub.dev/packages/material_ui/versions/1.11.0 | Default widths of dialogs, sheets, pickers, search bar, menus and snackbar; file and line are cited in `ui-ux-pillars` §1 | opened (local package source) |
| L27 | W3C, *Understanding SC 1.4.8 Visual Presentation* (AAA) | https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html | Text blocks no wider than 80 characters (40 for CJK) | opened |
| L28 | Nielsen Norman Group, *Website Forms Usability* | https://www.nngroup.com/articles/web-form-design/ | Text field size should be close to the expected input | opened (the sentence cited) |
| L29 | Apple, *Human Interface Guidelines*: Layout, Text fields | https://developer.apple.com/design/human-interface-guidelines/layout | Layout guides restrict text width for readability; stacked fields use consistent widths (sibling page `text-fields`). No maximum in points found in the paragraphs searched | opened (page data, matching paragraphs only) |
| L30 | Material Design 3, *Date pickers* guidelines | https://m3.material.io/components/date-pickers/guidelines | Full-screen modal picker recommended on compact; docked picker works best on medium and expanded; pickers are not scaled up with the breakpoint. Low height is not addressed | opened |

## Pending verification (memory items)

Do not quote these until they are checked. Each line says how to check.

| ID | Item | How to verify |
|---|---|---|
| L01 | Exact wording of the ten heuristics | Open the NN/g page (link above) with the browser and copy the headings |
| L02 | Full criteria text for 2.4.11, 2.5.7, 2.5.8, 3.3.8, 3.3.7 and 2.3.1 | Open the WCAG 2.2 "Understanding" pages for each criterion |
| L04 | Response-time limits (0.1 s, 1 s, 10 s) | Find a source that quotes Nielsen 1993 or Card et al.; the book itself is not online |
| L09 | Benedek & Miner (2002) reaction cards | Open the paper or a summary by the authors |
| L18 | Wroblewski, *Mobile First* | Publisher page or a quotation of the book's thesis |

Snippet-only items (L05, L06, L07, L08, L10, L12, L13, L14, L16) need their full text before any number is quoted. L10 needs the official report, not the press summary.
