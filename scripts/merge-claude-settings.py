#!/usr/bin/env python3
"""Adds the template hooks and deny rules to a repository's .claude/settings.json.

Usage: merge-claude-settings.py <repo>. Existing entries are kept; running twice changes nothing.
"""
import json
import pathlib
import sys


def main():
    root = pathlib.Path(__file__).resolve().parent.parent
    base = json.loads((root / "template/.claude/settings.json").read_text())
    target = pathlib.Path(sys.argv[1]) / ".claude/settings.json"
    settings = json.loads(target.read_text()) if target.exists() else {}
    deny = settings.setdefault("permissions", {}).setdefault("deny", [])
    deny.extend(rule for rule in base["permissions"]["deny"] if rule not in deny)
    hooks = settings.setdefault("hooks", {})
    for event, groups in base["hooks"].items():
        current = hooks.setdefault(event, [])
        current.extend(group for group in groups if group not in current)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(settings, indent=2) + "\n")


if __name__ == "__main__":
    main()
