#!/usr/bin/env python3
"""Read-only review of a repository's agent configuration: rules, SPECIFICS.md, skills,
agents, hooks, settings and entry files.

Usage: review-repo.py <repo> [--strict]. Lists what a person or agent should look at;
with --strict exits 1 when there is any finding.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
MAX_ENTRY_LINES = 200
FRAGMENTS = re.compile(r"second pass|kept from the previous", re.IGNORECASE)
REFERENCE = re.compile(r"`([\w.\-]+(?:/[\w.\-]+)+/?)`|\]\(([^)#:]+)(?:#[^)]*)?\)")


def read(path):
    return path.read_text(encoding="utf-8", errors="replace")


def rule_lines(text):
    return {line.strip() for line in text.splitlines() if len(line.strip()) > 40}


def generic_lines():
    lines = set()
    for path in (ROOT / "template/.claude/rules").glob("*.md"):
        lines |= rule_lines(read(path))
    return lines


def broken_references(repo, path):
    for match in REFERENCE.finditer(read(path)):
        ref = (match.group(1) or match.group(2)).strip()
        first = ref.split("/")[0]
        if "YYYY" in ref or any((base / first).is_dir() and not any((base / first).iterdir())
                                for base in (repo, path.parent)):
            continue  # a placeholder, or a submodule that is not checked out
        # Only references that clearly point inside the repository are judged.
        bases = [base for base in (repo, path.parent) if (base / first).exists()]
        if bases and not any((base / ref).exists() for base in bases):
            yield ref


def review_document(repo, path, generic):
    text = read(path)
    for ref in sorted(set(broken_references(repo, path))):
        yield f"path does not exist: {ref}"
    if FRAGMENTS.search(text):
        yield "leftover merge fragment"
    copied = rule_lines(text) & generic
    if copied:
        yield f"{len(copied)} line(s) repeat a generic rule"


def core_versions(pattern):
    versions = {}
    for path in list(ROOT.glob(f"template/.agents/{pattern}")) + list(ROOT.glob(f"profiles/*/root/.claude/{pattern}")):
        key = path.relative_to(path.parents[1] if path.name == "SKILL.md" else path.parent)
        versions.setdefault(str(key), set()).add(read(path))
    return versions


def review_shared(repo):
    """Skills, agents and hooks: drift from gatehouse, and paths that no longer exist."""
    groups = [("skills/*/SKILL.md", 2), ("agents/*.md", 1), ("hooks/*", 1)]
    for pattern, depth in groups:
        core = core_versions(pattern)
        for path in sorted((repo / ".claude").glob(pattern)):
            if not path.is_file():
                continue
            name = path.relative_to(repo)
            key = "/".join(path.parts[-depth:])
            if key not in core:
                yield f"{name}: not in gatehouse (local, or a candidate to promote)"
            elif read(path) not in core[key]:
                yield f"{name}: differs from gatehouse"
            if path.suffix == ".md":
                text = read(path)
                if not (text.startswith("---") and "\ndescription:" in text):
                    yield f"{name}: no frontmatter description"
                if key not in core:
                    for ref in sorted(set(broken_references(repo, path))):
                        yield f"{name}: path does not exist: {ref}"
    for path in sorted((ROOT / "template/.claude/hooks").iterdir()):
        if path.is_file() and not (repo / ".claude/hooks" / path.name).exists():
            yield f".claude/hooks/{path.name}: missing"


def review(repo):
    findings = []
    generic = generic_lines()
    rules = sorted((repo / ".claude/rules").rglob("*.md"))
    specifics = sorted(repo.glob(".claude/skills/*/SPECIFICS.md"))
    for path in rules + specifics:
        name = path.relative_to(repo)
        # An installed generic rule is allowed to repeat itself.
        base = ROOT / "template/.claude/rules" / path.name
        own = set() if base.exists() and read(base) == read(path) else generic
        findings += [f"{name}: {issue}" for issue in review_document(repo, path, own)]
    for path in specifics:
        if not (path.parent / "SKILL.md").exists():
            findings.append(f"{path.relative_to(repo)}: no SKILL.md beside it")
    findings += review_shared(repo)
    linked = {path.resolve() for path in rules}
    for path in sorted((repo / ".agents/rules").glob("*.md")):
        if path.resolve() not in linked:
            findings.append(f"{path.relative_to(repo)}: not loaded by Claude Code (link it in .claude/rules)")
    for entry in ("CLAUDE.md", "AGENTS.md"):
        if (repo / entry).exists():
            for ref in sorted(set(broken_references(repo, repo / entry))):
                findings.append(f"{entry}: path does not exist: {ref}")
            count = len(read(repo / entry).splitlines())
            if count > MAX_ENTRY_LINES:
                findings.append(f"{entry}: {count} lines, above {MAX_ENTRY_LINES}")
    settings_file = repo / ".claude/settings.json"
    settings = json.loads(read(settings_file)) if settings_file.exists() else {}
    if not settings.get("hooks"):
        findings.append(".claude/settings.json: no hooks")
    if not settings.get("permissions", {}).get("deny"):
        findings.append(".claude/settings.json: no deny rules")
    return findings


def main():
    args = [a for a in sys.argv[1:] if a != "--strict"]
    if len(args) != 1 or not pathlib.Path(args[0]).is_dir():
        sys.exit("usage: review-repo.py <repo> [--strict]")
    findings = review(pathlib.Path(args[0]).resolve())
    print("\n".join(findings + [f"{len(findings)} finding(s)"]))
    sys.exit(1 if findings and "--strict" in sys.argv else 0)


if __name__ == "__main__":
    main()
