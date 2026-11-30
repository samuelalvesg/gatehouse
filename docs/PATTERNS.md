# Patterns registry

Patterns that the skills should follow, each tied to its sources in [LITERATURE.md](LITERATURE.md) and to the skill where it applies.

**Status**:
- `adopted`: written in the skill now. The skill may still need a correction; see the `Note` below the table.
- `partial`: written in some of the places it applies to.
- `proposed`: agreed as a gap, not yet written.
- `internal`: a decision of this project, not from literature.

| ID | Pattern | Sources | Applies to | Status |
|---|---|---|---|---|
| P01 | Design the phone (compact) layout first; wider layouts add panes and never change what a screen does | L18, L03 | `ui-ux-pillars` §1, `flutter-design-system` rule 3 | adopted |
| P02 | Choose layout by the width the widget gets, not orientation or device type | L03 | `ui-ux-pillars` §1 | adopted |
| P03 | Pane count by breakpoint: compact 1; medium 1 (2 only for low-density content); expanded 1–2; large 1–2; extra-large 1–3. List-detail at expanded and above | L03 | `ui-ux-pillars` §1 | adopted (corrected) |
| P04 | Route drives the main pane; side panes are UI state (provider), not routes | internal (Symmetris backlog item, 2026-10-03) | `ui-ux-pillars` §1 | adopted |
| P05 | One widget tree across breakpoints: show or hide, never swap `Row` and `Column` branches | internal (`EquipesShell` lesson) | `ui-ux-pillars` §1, `flutter-design-system` rule 3 | adopted |
| P06 | Never show the same live content in two panes | internal | `ui-ux-pillars` §1 | adopted |
| P07 | Check each screen against Nielsen's ten heuristics, marked PASS, FAIL or NOT VERIFIED | L01 | `ui-ux-pillars` §7, `ui-handoff-spec` | adopted |
| P08 | Status feedback by time: under 1 s optional; from 1 s progress; from 10 s progress with an estimate or cancel | L04 | `ui-ux-pillars` §4 | adopted |
| P09 | Accessibility checked against WCAG 2.2 AA criteria, with level A items marked as A; platform target stated separately | L02 | `a11y-audit` | adopted (corrected) |
| P10 | Five users per research round, then iterate; one round is not proof of completeness | L05, L06 | `ui-handoff-spec` | adopted |
| P11 | Utility and desirability checked before design, with reaction cards after build | L07, L08, L09 | `ux-desirability-utility` | adopted |
| P12 | Performance budget set before building; mobile-only test profile first | L10, L11 | `ui-ux-pillars` §8 | adopted |
| P13 | Skill description says what the skill does and when to use it, in the third person, under 1,024 characters | L15 | every `SKILL.md`; validator warning not yet written | adopted (validator warnings at zero) |
| P14 | Each change to a skill is measured on fixed cases before and after (evaluation first: three scenarios and a baseline), not judged by reading | L15, L14 | skills with a behaviour contract (design, security, review) | proposed (cases written in `evals/`; not run by owner decision on 2026-11-30, cost) |
| P15 | Long skills: keep the hard rules and the procedure near the top, and put long reference material in separate files | L12, L15 | skills over 150 lines (`humanizer`, `security-audit`, `find-skills`) | proposed |
| P16 | Pair each "never" with what to do instead ("write in flowing prose paragraphs", not "do not use markdown") | L17 | the 10 skills with "Never" or "Do not" lines | partial (own skills reviewed, safety limits kept; derived and inspired skills unchanged) |
| P17 | Use tags to separate instructions, examples and data when a skill injects data | L16 | skills that receive external text | proposed (effect on Markdown skills not verified) |
| P18 | Reasoning steps are written as a procedure; their gain on small local models is not assumed | L13 | `local-llama-bridge`, `root-cause-debug` | proposed (small-model gain not verified) |
| P19 | Across breakpoints, decide five things for each view: reveal, divide, resize, reposition, swap; keep 40–60 characters per line | L03 | `ui-ux-pillars` §1 | adopted |
| P20 | Match the specificity of a skill to how fragile the task is: text guidance for variable tasks, exact scripts for fragile ones | L15 | every skill that runs a sequence (`verify-delivery`, `backlog-items`) | proposed |
| P21 | Fragile operations use validate, fix, repeat loops: a validator runs before the next step, and its errors name the fix | L15 | skills that change files or state (`backlog-items`, `localization-check`) | proposed |
| P22 | Give one default and one escape hatch, not a list of options | L15 | design and tooling skills that list alternatives | proposed |
| P23 | Keep examples relevant and varied (3–5), wrapped so they are not mistaken for instructions | L17, L16 | skills with output formats (`ux-copy-ptbr`, `bdd-spec-writer`) | partial (examples in `a11y-audit`, `ui-handoff-spec`, `ux-copy-ptbr`; other output formats pending) |
| P24 | Skill files reference other files one level deep from SKILL.md; files over 100 lines start with a table of contents | L15 | skills with references (`docling`, `flutter-security`) | adopted (validator rule; docling and flutter-security fixed) |
| P25 | Explain the reason behind each rule, so the model can generalise it | L17 | every rule list with bare "never" | partial (own skills reviewed, safety limits kept; derived and inspired skills unchanged) |
| P26 | Shared state is the backlog item and the handoff, not the chat; the receiver reads `DECISIONS` before acting | L19, L20 | `template/AGENTS.md`, `README.md`, `TEAM.md`, architect agent | adopted |
| P27 | One agent by default; specialists only for a named trigger, recorded in the handoff; QA and reviewer keep separate contexts | L19, L21 | `template/AGENTS.md` (recommendation, not enforced) | adopted (as a recommendation) |
| P28 | Measure cost per item (tokens, tool calls, time) before changing the default; a missing count is NOT VERIFIED, not zero | L19, L22 | `CALLS:` line in RETURN; `template/scripts/agents/token_cost.py` | partial (tool and `CALLS:` line exist; no execution records yet) |

**Corrections applied (2026-11-30):** P03 now gives two panes at large and three at extra-large (M3); P09 marks 3.3.1 and 3.3.7 as level A.
