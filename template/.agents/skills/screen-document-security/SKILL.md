---
name: screen-document-security
description: "Checklist and procedure for any code that parses, stores, renders or generates operator screen documents (structured JSON, embedded SVG, text, bindings, actions), including documents written by an AI. Use when you touch a screen format, an SVG importer, a renderer, a binding or action field, or an editor that saves screens."
---

> Before acting, read `SPECIFICS.md` in this skill's folder if it exists. It holds this repository's exact paths, commands and rules. Start your answer with one line: `SPECIFICS: read` or `SPECIFICS: absent`.

# Screen document security

A screen document is untrusted input that ends up in a terminal, a DOM, a vector painter and a log. The goal: nothing in it can run code, write to a device, hide a safety cue or break a sink.

## Procedure

1. **Order of work on every document:** size and depth gate on bytes, parse, validate against a closed schema, sanitise strings, canonicalise, then hash or sign. Hash the canonical bytes, never the input bytes.
2. **Allow-list, never deny-list.** Known kinds, props, SVG elements and attributes, functions. Anything else is dropped with a stable issue code or replaced by a visible placeholder, never passed through.
3. **Encode per sink, not once at entry.** The sink decides the encoding:

| Sink | Rule |
|---|---|
| Terminal | strip or visibly replace ESC, C0, DEL, C1, bidi controls, line and paragraph separators; truncate by width after sanitising |
| DOM | text nodes only; no `innerHTML`-style API; attributes through the DOM API |
| SVG | rebuild a new tree from allow-listed names; never filter the input string; drop script, event attributes, external references, `style`, animation, `foreignObject`, entities |
| UI text widget | strip bidi overrides and C0/C1 |
| Log | escape control characters, cap length, structured fields |
| JSON out | a serializer only; never string concatenation |

4. **Limits and budgets in bytes**, per string, per document, per element, per path point, per binding and per update. Reject duplicate object keys. Bound numbers: no NaN or infinity, finite ranges for transforms and sizes.
5. **Actions are inert by default.** A write-capable object never takes its authority from document properties. The document cannot switch confirmation off; the confirmed-write flow is always used (skill `confirmed-write-review`).
6. **AI-authored documents** arrive as a typed diff, are checked in an AI mode, and need human approval when they add or change an action, a safety cue, a quality or alarm treatment, or a bound tag. AI text is data, never instruction.
7. **Fail closed** for anything that can write or hide a safety cue; **fail soft** (placeholder plus warning, reported to the editor) for the rest. A silently replaced default must be listed.
8. **Reuse the single guard.** One implementation, exposed through every face (Rust, C ABI, wasm, Dart). Never reimplement a rule in a renderer or an adapter; a copy is a defect and a differential test is the interim control.
9. **Importers** (for example SVG with annotations from another tool): sanitise first, then read; labels are inert data; unknown annotations are dropped with a code; never copy code under an incompatible licence.
10. **Identifiers** are not normalised; non-ASCII ids raise a warning, and a write card matches ids byte for byte.

## When you touch X, run Y

| You touch | Do |
|---|---|
| a parser, schema or limit | add a hostile-corpus case and a limit vector (`hostile-corpus-testing`); run fuzz and property tests |
| a renderer or a sink | check the sink row above; add a grep gate for the forbidden API |
| SVG handling | corpus cases for script, handlers, references, entities, depth, point count |
| a binding, action or button | `confirmed-write-review`; AI-mode check |
| an editor or generator | the output goes through the guard before it is stored |
| a dependency | supply-chain gate (advisories, licences, sources) and review of any new XML or SVG crate |
| a log line carrying document text | sanitise with the log context |

Test names state the invariant: `<sink>_<input class>_<expected>`, for example `terminal_osc_string_is_replaced`.

## Output

Per finding: `ID | sink or stage | input class | control | proving test | status`. A control without a test that fails when it is removed is `OPEN`.

## Related skills
- `hostile-corpus-testing`, `fault-injection-testing`: the tests.
- `confirmed-write-review`: anything that can write.
- `threat-modeling`, `owasp-sanitizer`, `web-app-security-audit`: model and general audit.
- `rust-ffi-faces`: shipping the guard to every face.
- `ot-standards-check`: grounding a decision in the literature.
