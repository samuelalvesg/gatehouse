#!/usr/bin/env python3
"""Structure of evals/*.json. Standard library only.

Each file: {"skill": <name>, "scenarios": [...]}. Each scenario has the keys
skills, query, files, expected_behavior. Errors (exit 1): a missing key, a skill
that is not a folder under template/.agents/skills, fewer than three scenarios,
or an empty expected_behavior list.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

KEYS = {"skills", "query", "files", "expected_behavior"}


def main(root: Path = Path(".")) -> int:
    errors: list[str] = []
    skills_dir = root / "template" / ".agents" / "skills"
    files = sorted((root / "evals").glob("*.json"))
    for path in files:
        data = json.loads(path.read_text(encoding="utf-8"))
        skill = data.get("skill", "")
        if not (skills_dir / skill / "SKILL.md").is_file():
            errors.append(f"{path.name}: skill '{skill}' does not exist")
        scenarios = data.get("scenarios", [])
        if len(scenarios) < 3:
            errors.append(f"{path.name}: {len(scenarios)} scenario(s), at least 3 required")
        for i, sc in enumerate(scenarios, 1):
            missing = KEYS - set(sc)
            if missing:
                errors.append(f"{path.name} scenario {i}: missing {sorted(missing)}")
            elif not sc["expected_behavior"]:
                errors.append(f"{path.name} scenario {i}: expected_behavior is empty")
            elif not all((skills_dir / s / "SKILL.md").is_file() for s in sc["skills"]):
                errors.append(f"{path.name} scenario {i}: names a skill that does not exist")
    for e in errors:
        print("ERROR", e)
    print(f"{len(files)} evaluation file(s), {len(errors)} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")))
