#!/usr/bin/env python3
"""Consistency of docs/LITERATURE.md and docs/PATTERNS.md. Standard library only.

Only the table before the first "## " heading is checked; later tables (such as the pending list) are notes.

Errors (exit 1): duplicate IDs; a pattern cites a literature ID that does not exist;
a pattern status outside the allowed set; a literature row without a link, unless its status is
explicitly NOT VERIFIED (a pending source, not a claim).
Warnings (exit 0): a literature item no pattern cites.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

STATUSES = {"adopted", "partial", "proposed", "internal"}
ROW = re.compile(r"^\|\s*([LP]\d{2,})\s*\|(.*)\|\s*$", re.M)


def rows(path: Path) -> dict[str, list[str]]:
    out: dict[str, list[str]] = {}
    main_table = path.read_text(encoding="utf-8").split("\n## ", 1)[0]
    for m in ROW.finditer(main_table):
        cells = [c.strip() for c in m.group(2).split("|")]
        if m.group(1) in out:
            raise SystemExit(f"duplicate id {m.group(1)} in {path.name}")
        out[m.group(1)] = cells
    return out


def main(root: Path = Path(".")) -> int:
    lit = rows(root / "docs" / "LITERATURE.md")
    pat = rows(root / "docs" / "PATTERNS.md")
    errors, warnings = [], []
    for pid, cells in lit.items():
        pending = bool(cells) and "NOT VERIFIED" in cells[-1]
        if not pending and not re.search(r"https?://|\(book\)|\(paper\)", cells[1] if len(cells) > 1 else ""):
            errors.append(f"{pid}: no link or reference")
    cited: set[str] = set()
    for pid, cells in pat.items():
        if len(cells) < 4:
            errors.append(f"{pid}: row has too few columns")
            continue
        refs = set(re.findall(r"\bL\d{2,}\b", cells[1]))
        for ref in refs:
            if ref not in lit:
                errors.append(f"{pid}: cites {ref}, which is not in LITERATURE.md")
        cited |= refs
        status = cells[3].split()[0].rstrip(",(") if cells[3] else ""
        if status not in STATUSES:
            errors.append(f"{pid}: status '{cells[3]}' is not one of {sorted(STATUSES)}")
    for lid in sorted(set(lit) - cited):
        warnings.append(f"{lid}: no pattern cites it")
    for w in warnings:
        print("WARN ", w)
    for e in errors:
        print("ERROR", e)
    print(f"{len(lit)} literature items, {len(pat)} patterns, {len(errors)} error(s), {len(warnings)} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    if sys.argv[1:] and sys.argv[1] in ("-h", "--help"):
        print(__doc__ + "\nUsage: python3 scripts/docs/check_registry.py [root]")
        sys.exit(0)
    sys.exit(main(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")))
