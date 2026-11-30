#!/usr/bin/env python3
"""Structural validation of every skill under .agents/skills/. Standard library only.

Errors (exit 1):
  - an unquoted frontmatter value containing ': ' or ' #' (strict YAML)
  - frontmatter missing, or name different from the folder name
  - description missing or outside 30-1024 characters
  - no section heading in the body
  - a local Markdown link that does not resolve inside the repository (in SKILL.md or any reference file)
  - a backticked scripts/ path that does not exist
  - an unfilled template placeholder outside code blocks (for example "<Comandos de entrega...>")
  - a name listed in SKILLS-INDEX.md that has no folder

  - name longer than 64 characters, not lowercase letters, digits and hyphens, or containing a reserved word (claude, anthropic)
  - description containing XML-style tags

Warnings (exit 0):
  - a skill folder that SKILLS-INDEX.md does not mention
  - a body longer than 500 lines (Anthropic's guidance for SKILL.md)
  - a description without a trigger ("Use when ...") or written in the first or second person
  - a reference file over 100 lines without a table of contents
  - a reference file that links to a sibling reference which SKILL.md does not link directly (a chain can give a partial read)
  - Portuguese wording in SKILL.md (locales/ files are exempt; the repository writes skills in English)

Usage:
  python3 scripts/skills/validate_skills.py [--root .]
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

FENCE = re.compile(r"^(`{3,}|~{3,})")
TEMPLATE_BLOCK = re.compile(r"<([a-z][a-z-]*-template)>.*?</\1>", re.S)
HEADING = re.compile(r"^#{1,6}\s+\S", re.M)
LINK = re.compile(r"\]\((?!https?://|mailto:|#)([^)\s]+)\)")
BACKTICK_SCRIPT = re.compile(r"`(scripts/[A-Za-z0-9_./-]+)`")
PLACEHOLDER = re.compile(r"<[A-ZÀ-Ý][^<>\n]*\s[^<>\n]*>")
INDEX_NAME = re.compile(r"`([a-z0-9]+(?:-[a-z0-9]+)*)`")
PT_WORDS = re.compile(r"\b(?:não|você|para o|com o|uma|são|também)\b", re.I)
NAME = re.compile(r"^[a-z0-9-]{1,64}$")
RESERVED = ("claude", "anthropic")
TAG = re.compile(r"</?[A-Za-z][^>]*>")
TRIGGER = re.compile(r"\buse (?:when|before|after|for|this|to)\b", re.I)
PERSON = re.compile(r"^(?:I|You|We)\b|\b(?:I can|you can|you will|I will|we can)\b", re.M)
MD_LINK = re.compile(r"\]\(([^)\s#]+\.md)\)")
REF_LINK = re.compile(r"\]\(((?!https?://|mailto:|#)[^)\s]+)\)")
MAX_LINES = 500
REFERENCE_MAX_LINES = 100


def split_frontmatter(text: str) -> tuple[dict[str, str] | None, str]:
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---", 4)
    if end == -1:
        return None, text
    meta: dict[str, str] = {}
    key = None
    for line in text[4:end].splitlines():
        if key and (line.startswith(" ") or line.startswith("\t")):
            meta[key] = (meta[key] + " " + line.strip()).strip()
        elif ":" in line and not line.startswith(" "):
            key, _, value = line.partition(":")
            key = key.strip()
            meta[key] = value.strip().lstrip(">|-").strip()
    meta = {k: v[1:-1] if len(v) > 1 and v[0] == v[-1] and v[0] in "\"'" else v for k, v in meta.items()}
    return meta, text[end + 4 :]


def unquoted_yaml_problems(text: str) -> list[str]:
    """Top-level values that a strict YAML parser rejects or cuts: ': ' or ' #' in an unquoted scalar."""
    end = text.find("\n---", 4)
    out = []
    for line in text[4:end].splitlines():
        key, sep, value = line.partition(":")
        value = value.strip()
        if sep and not line.startswith((" ", "\t")) and value and value[0] not in "\"'|>[{":
            if ": " in value or " #" in value or value.endswith(":"):
                out.append(key)
    return out


def outside_code(body: str) -> str:
    """Drop fenced code. A closing fence must use the same character and at least as many."""
    kept, opener = [], ""
    for line in body.splitlines():
        stripped = line.strip()
        fence = FENCE.match(stripped)
        if fence:
            run = fence.group(1)
            if not opener:
                opener = run
            elif run[0] == opener[0] and len(run) >= len(opener) and stripped == run:
                opener = ""
            continue
        if not opener:
            kept.append(line)
    return "\n".join(kept)


def without_template_blocks(text: str) -> str:
    """Placeholders inside a <name-template> ... </name-template> block are the template itself."""
    return TEMPLATE_BLOCK.sub("", text)


def validate_skill(skill_dir: Path, root: Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    path = skill_dir / "SKILL.md"
    name = skill_dir.name
    text = path.read_text(encoding="utf-8")
    meta, body = split_frontmatter(text)
    if meta is None:
        return [f"{name}: no frontmatter"], warnings
    for key in unquoted_yaml_problems(text):
        errors.append(f"{name}: frontmatter '{key}' needs quotes (invalid or truncated in strict YAML)")
    if meta.get("name") != name:
        errors.append(f"{name}: frontmatter name is '{meta.get('name', '')}', folder is '{name}'")
    if not NAME.match(name):
        errors.append(f"{name}: name must be 1-64 lowercase letters, digits or hyphens")
    if any(word in name for word in RESERVED):
        errors.append(f"{name}: name contains a reserved word ({', '.join(RESERVED)})")
    description = meta.get("description", "")
    if not 30 <= len(description) <= 1024:
        errors.append(f"{name}: description has {len(description)} characters (expected 30-1024)")
    if TAG.search(description):
        errors.append(f"{name}: description contains XML-style tags")
    if description and not TRIGGER.search(description):
        warnings.append(f"{name}: description has no trigger (add 'Use when ...')")
    if PERSON.search(description):
        warnings.append(f"{name}: description is in the first or second person (write in the third person)")
    if not HEADING.search(body):
        errors.append(f"{name}: no section heading in the body")
    prose = outside_code(body)
    for match in LINK.finditer(prose):
        target = match.group(1).split("#")[0]
        if target and not (skill_dir / target).exists():
            errors.append(f"{name}: link to missing file '{target}'")
    for match in BACKTICK_SCRIPT.finditer(prose):
        script = match.group(1)
        if "/out/" in script or script.endswith("/out"):
            continue
        if not (root / "template" / script).exists() and not (root / script).exists():
            errors.append(f"{name}: cites missing script '{script}'")
    for match in PLACEHOLDER.finditer(without_template_blocks(prose)):
        errors.append(f"{name}: unfilled placeholder {match.group(0)[:60]!r}")
    lines = body.count("\n")
    if lines > MAX_LINES:
        warnings.append(f"{name}: body has {lines} lines (more than {MAX_LINES})")
    if PT_WORDS.search(prose):
        warnings.append(f"{name}: Portuguese wording in SKILL.md (move it to locales/ if it is user-facing text)")
    ref_errors, ref_warnings = validate_references(skill_dir)
    errors += [f"{name}: {e}" for e in ref_errors]
    warnings += [f"{name}: {w}" for w in ref_warnings]
    return errors, warnings


def validate_references(skill_dir: Path) -> tuple[list[str], list[str]]:
    """Reference files: links must resolve (error); a long file needs a contents list; a link from a
    reference to a sibling is a warning only when SKILL.md does not link that sibling directly,
    because a reader following a chain would get a partial file."""
    errors: list[str] = []
    warnings: list[str] = []
    skill_text = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
    linked_from_skill = {Path(m.group(1)).name for m in MD_LINK.finditer(skill_text)}
    for ref in sorted(skill_dir.rglob("*.md")):
        if ref.name in ("SKILL.md", "PROVENANCE.md") or ref.parent != skill_dir and ref.parent.name == "locales":
            continue
        text = ref.read_text(encoding="utf-8")
        rel = ref.relative_to(skill_dir)
        if text.count("\n") > REFERENCE_MAX_LINES and not re.search(r"^#+\s*(contents|table of contents)\b", text, re.I | re.M):
            warnings.append(f"{rel} is over {REFERENCE_MAX_LINES} lines and has no table of contents")
        for m in REF_LINK.finditer(text):
            target = m.group(1).split("#")[0]
            if not (ref.parent / target).exists():
                errors.append(f"{rel} links to missing file '{target}'")
            elif target.endswith(".md") and Path(target).name not in linked_from_skill:
                warnings.append(f"{rel} links to '{target}', which SKILL.md does not link (a reader may get a partial file)")
    return errors, warnings


def validate_index(skills_dir: Path, index: Path) -> tuple[list[str], list[str]]:
    """The index is a table by signal, not a full catalogue: a skill it does not list is a warning."""
    if not index.is_file():
        return [f"index missing: {index}"], []
    text = index.read_text(encoding="utf-8")
    folders = {p.name for p in skills_dir.iterdir() if (p / "SKILL.md").is_file()}
    listed = {m for m in INDEX_NAME.findall(text) if m in folders or "-" in m}
    errors = [f"SKILLS-INDEX lists '{n}' but there is no such skill" for n in sorted(listed - folders)]
    unlisted = sorted(folders - listed)
    warnings = [f"{len(unlisted)} skill(s) not mentioned in SKILLS-INDEX: {', '.join(unlisted)}"] if unlisted else []
    return errors, warnings


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=".", help="repository root (default: current directory)")
    args = ap.parse_args(argv)
    root = Path(args.root).resolve()
    skills_dir = root / ".agents" / "skills"
    if not skills_dir.is_dir():
        skills_dir = root / "template" / ".agents" / "skills"
    if not skills_dir.is_dir():
        print("no skills folder found")
        return 1
    errors: list[str] = []
    warnings: list[str] = []
    skills = sorted(p for p in skills_dir.iterdir() if (p / "SKILL.md").is_file())
    for skill in skills:
        e, w = validate_skill(skill, root)
        errors += e
        warnings += w
    index_errors, index_warnings = validate_index(skills_dir, skills_dir.parent / "SKILLS-INDEX.md")
    errors += index_errors
    warnings += index_warnings
    for line in warnings:
        print("WARN ", line)
    for line in errors:
        print("ERROR", line)
    print(f"{len(skills)} skills, {len(errors)} error(s), {len(warnings)} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
