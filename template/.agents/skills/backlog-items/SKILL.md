---
name: backlog-items
description: Model and rules for a file-per-item backlog (one file per item, a Status field, an index table). Use when creating, finishing or changing the status of a backlog item.
---

# Backlog items

One item is one file under `docs/backlog/<epic>/<slug>.md`. Its metadata line holds the status. The index in `docs/BACKLOG.md` holds one row per open item, and each row repeats the status.

## Rules

- **Change the status field, not the position.** Finishing an item updates its status; the item stays where it is, so links and history survive.
- **Done means 100%.** Mark `✅ Done` only when every checkbox is `- [x]`; partial progress stays `🟡 Partial`, because a proportion hides what is still open.
- **The index is the open queue.** A done item does not appear in the index table.
- **Status and index agree.** The status in a row equals the status in the file.
- **Regenerate reports with their script.** Reports are output; a hand edit is overwritten on the next run and drifts from the items.
- **Leave classification to the owner.** Triage proposes; the owner decides, because a label from a model is not a decision.

## Metadata line

```
> **Epic:** `core` · **ID:** `42` · **Status:** 🟡 Partial · **Registered:** 2026-01-01
```

## Procedure

1. Create an item: `python3 scripts/backlog/new_item.py --epic core --title "Short title"`.
2. Change its status: `python3 scripts/backlog/set_status.py <slug> --status "🟡 Partial"`. The script refuses `✅ Done` while checkboxes are open.
3. Check the result: `python3 scripts/backlog/check_backlog.py`. Exit 0 means clean.
4. Refresh the done view: `python3 scripts/backlog/report_done.py` writes `docs/DONE.md`.

Migrating an old single-file backlog: `split_backlog.py --source <old.md> --epic <name>` is a dry run that reports any line it would lose. Add `--write` only when the dry run reports none.

If the scripts cannot run, edit both places by hand and say so as "not verified by script".
