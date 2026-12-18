---
name: backlog-items
description: "Models and maintains a file-per-item backlog: one file per item with a metadata line, a status set by the Definition of Done, a spec section and an index table. Use when registering or finishing an item, changing its status, writing a spec inside a backlog file, or migrating a single-file backlog."
---

> Before acting, read `SPECIFICS.md` in this skill's folder if it exists. It holds this repository's exact paths, commands and rules. Start your answer with one line: `SPECIFICS: read` or `SPECIFICS: absent`.

# Backlog items

One item is one file under `docs/backlog/<epic>/<slug>.md`. Its metadata line holds the status. The index in `docs/BACKLOG.md` holds one row per open item, and each row repeats the status.

## Rules

- **One file per item**, inside the folder of its epic. Put a single item in an existing epic.
- **Change the status field, not the position.** Finishing an item updates its status; the item and its body stay in the same file, so links and history survive.
- **Done follows the Definition of Done.** Mark `✅ Done` only when every checkbox is `- [x]` and the body shows how the delivery can be verified. Checked boxes alone are not proof, and a percentage hides what is still open. Partial progress stays `🟡 Partial`.
- **The index is the open queue.** A done item has no row in the index table, and every open item has one.
- **Status and index agree.** The status in a row equals the status in the file.
- **Regenerate reports with their script.** A hand edit is overwritten on the next run and drifts from the items.
- **Leave decisions and classification to the owner.** Mark an undecided point as undecided; triage proposes and the owner decides.
- **Identity is the pair (epic, id).** A cross-reference resolves inside the same epic; a reference to a missing id stays as plain text.

## Metadata line

```
> **Epic:** `core` · **ID:** `42` · **Status:** 🟡 Partial · **Registered:** 2026-01-01
```

Allowed statuses: `📝 Registered`, `🟡 In progress`, `🟡 Partial`, `✅ Done`, `⛔ Dropped`.

## Item body

Context (the problem, facts only), open decisions, subitems as checkboxes with their done criteria, and references. A spec goes under `## Spec`, with `SHALL` for requirements and `WHEN/THEN` for scenarios, validated with skill `openspec-validation`. A client-facing spec also has the `Platforms` table (skill `platform-compat`, section 1).

## Procedure

1. Search for an existing item and extend it when one covers the subject.
2. Create an item: `python3 scripts/backlog/new_item.py --epic core --title "Short title"`, then fill in the body sections. `docs/BACKLOG.md` needs the table header; the script adds the row.
3. Before changing a status, re-read the body against its checklist. Then run `python3 scripts/backlog/set_status.py <slug> --status "🟡 Partial"`. The script refuses `✅ Done` while checkboxes are open. It keeps the index in step: `✅ Done` removes the row, and reopening adds it back.
4. Check the result: `python3 scripts/backlog/check_backlog.py`. Exit 0 means clean; fix what it names and run it again.
5. Refresh the done view: `python3 scripts/backlog/report_done.py` writes `docs/DONE.md`.

Migrating a single-file backlog: `python3 scripts/backlog/split_backlog.py --source <old.md> --epic <name>` is a dry run that reports any line it would lose. Add `--write` only when the dry run reports none.

If the scripts cannot run, edit both places by hand and report "not verified by script". A repository whose labels, file names, statuses or scripts differ from the defaults above lists them in SPECIFICS, and those win.

## Related Topics

- Spec validation: `openspec-validation`.
- Review findings that become items: `vertical-slice-review`.
