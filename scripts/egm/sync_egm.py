#!/usr/bin/env python3
"""Vendor the Elephant-Goldfish Model (EGM) into gatehouse, with local changes marked.

EGM (https://github.com/google/elephant-goldfish-model, Apache-2.0, Google LLC)
ships as a plugin. Gatehouse repos load skills and agents from the repository
itself, so this script copies the plugin's runtime files into two places and
rewrites the plugin paths:

  template/.agents/            base ".agents" (template; .claude links to it)
  profiles/egm/root/.claude/   base ".claude" (the "egm" profile layer)

Layout under each base B:
  B/skills/egm*/      the nine EGM skills, all files
  B/agents/egm-*.md   the Claude adapters (read-only reviewers, model: inherit)
  B/egm/agents/       the canonical reviewer personas
  B/egm/resources/    document standards and format resolver
  B/egm/docs/         host notes the skills read (claude, codex, harnesses)
  B/egm/LOCAL.md      gatehouse rules that win over EGM (from scripts/egm/LOCAL.md)
  B/egm/PROVENANCE.md source, tag, commit and every change this script makes

Do not edit the vendored files by hand: change scripts/egm/LOCAL.md or this
script, then run it again. Standard library only.

Usage:
  python3 scripts/egm/sync_egm.py --upstream /path/to/elephant-goldfish-model --ref v0.2.0
  python3 scripts/egm/sync_egm.py --upstream ... --ref v0.2.0 --check   # exit 1 if output would change
"""

from __future__ import annotations

import argparse
import filecmp
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import date
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
LOCAL_SRC = Path(__file__).with_name("LOCAL.md")
TARGETS = {
    ".agents": REPO / "template" / ".agents",
    ".claude": REPO / "profiles" / "egm" / "root" / ".claude",
}
DOCS = ("claude.md", "codex.md", "harnesses.md", "getting_started.md")
TEXT_SUFFIXES = {".md", ".yaml", ".yml", ".json", ".toml", ".txt"}
MARK = "gatehouse-local"
PATH_MARK = "<!-- check-doc-paths: ignore-file -->"


def frontmatter_end(text: str) -> int:
    """Index just after the closing '---' line of a frontmatter block, or 0."""
    if not text.startswith("---\n"):
        return 0
    end = text.find("\n---\n", 4)
    return 0 if end == -1 else end + 5


def insert_local_line(text: str, line: str) -> str:
    cut = frontmatter_end(text)
    return text[:cut] + "\n" + line + "\n" + text[cut:]


def rewrite_common(text: str, base: str) -> str:
    text = text.replace("${CLAUDE_PLUGIN_ROOT}/skills/", f"{base}/skills/")
    text = text.replace("${CLAUDE_PLUGIN_ROOT}/", f"{base}/egm/")
    text = text.replace("${CLAUDE_PLUGIN_ROOT}", f"{base}/egm")
    text = re.sub(r"\begm:(egm-[a-z-]+)", r"\1", text)
    return text


def rewrite_skill(text: str, base: str) -> str:
    text = rewrite_common(text, base)
    # A Markdown link used as an example breaks the gatehouse link check; keep it as code.
    text = text.replace("`[design draft](/absolute/project/design_draft.md)`", "`[design draft]` + `(/absolute/project/design_draft.md)`")
    for part in ("resources/", "docs/", "agents/", "TESTING.md", "plugin.json", "LICENSE"):
        text = text.replace(f"../../{part}", f"../../egm/{part}")
    return text


def rewrite_egm_doc(text: str, base: str) -> str:
    text = rewrite_common(text, base)
    return text.replace("](../skills/", "](../../skills/")


def copy_text(src: Path, dst: Path, fn, base: str) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    if src.suffix in TEXT_SUFFIXES:
        dst.write_text(fn(src.read_text(encoding="utf-8"), base), encoding="utf-8")
    else:
        shutil.copy2(src, dst)


def adapter_name(path: Path) -> str:
    m = re.search(r"^name:\s*(\S+)", path.read_text(encoding="utf-8"), re.M)
    if not m:
        sys.exit(f"adapter without name: {path}")
    return m.group(1)


def build(up: Path, out: Path, base: str, ref: str, commit: str) -> list[str]:
    changed: list[str] = []
    local_skill = (f"<!-- {MARK}: inserted by scripts/egm/sync_egm.py -->\n"
                   f"> **Gatehouse:** read [LOCAL.md](../../egm/LOCAL.md) before the steps below. "
                   f"Where it differs from this file, LOCAL.md wins.")
    local_text = (f"<!-- {MARK}: inserted by scripts/egm/sync_egm.py -->\n"
                  f"> **Gatehouse:** read `{base}/egm/LOCAL.md` before acting. "
                  f"Where it differs from this file, LOCAL.md wins.")

    for skill in sorted(p for p in (up / "skills").iterdir() if p.is_dir()):
        for src in sorted(p for p in skill.rglob("*") if p.is_file()):
            rel = src.relative_to(up / "skills")
            dst = out / "skills" / rel
            copy_text(src, dst, rewrite_skill, base)
            if src.name == "SKILL.md":
                dst.write_text(insert_local_line(dst.read_text(encoding="utf-8"), local_skill), encoding="utf-8")
                changed.append(f"skills/{rel}")

    for src in sorted((up / ".claude-plugin" / "agents").glob("*.md")):
        dst = out / "agents" / f"{adapter_name(src)}.md"
        copy_text(src, dst, rewrite_common, base)
        dst.write_text(insert_local_line(dst.read_text(encoding="utf-8"), local_text), encoding="utf-8")
        changed.append(f"agents/{dst.name} (from .claude-plugin/agents/{src.name})")

    for src in sorted((up / "agents").glob("*.md")):
        dst = out / "egm" / "agents" / src.name
        copy_text(src, dst, rewrite_common, base)
        dst.write_text(insert_local_line(dst.read_text(encoding="utf-8"), local_text), encoding="utf-8")
        changed.append(f"egm/agents/{src.name}")

    for src in sorted(p for p in (up / "resources").rglob("*") if p.is_file()):
        copy_text(src, out / "egm" / "resources" / src.relative_to(up / "resources"), rewrite_common, base)
    for name in DOCS:
        if (up / "docs" / name).is_file():
            copy_text(up / "docs" / name, out / "egm" / "docs" / name, rewrite_egm_doc, base)
    for name in ("TESTING.md", "LICENSE", "plugin.json"):
        if (up / name).is_file():
            copy_text(up / name, out / "egm" / name, rewrite_egm_doc, base)

    shutil.copy2(LOCAL_SRC, out / "egm" / "LOCAL.md")
    (out / "egm" / "PROVENANCE.md").write_text(provenance(ref, commit, base, changed), encoding="utf-8")
    # Upstream docs cite upstream paths (docs/designs, ../README.md); a repository path checker must skip them.
    for md in sorted((out / "egm").rglob("*.md")):
        text = md.read_text(encoding="utf-8")
        if not text.startswith("---\n") and not text.startswith(PATH_MARK):
            md.write_text(f"{PATH_MARK}\n{text}", encoding="utf-8")
    return changed


def provenance(ref: str, commit: str, base: str, changed: list[str]) -> str:
    lines = [
        "# Provenance: Elephant-Goldfish Model (EGM)",
        "",
        "- source: https://github.com/google/elephant-goldfish-model",
        f"- ref: `{ref}`, commit `{commit}`",
        "- license: Apache-2.0, copyright Google LLC (see `LICENSE` in this folder)",
        "- upstream note: not an officially supported Google product",
        f"- vendored by: `scripts/egm/sync_egm.py` (base `{base}`)",
        "- kind: derived work (Apache-2.0 section 4b: modified files are listed below)",
        "",
        "## Mechanical changes (every copied text file)",
        "",
        f"- `${{CLAUDE_PLUGIN_ROOT}}/skills/` became `{base}/skills/`; any other `${{CLAUDE_PLUGIN_ROOT}}` became `{base}/egm`.",
        "- Namespaced agent types `egm:egm-*` became `egm-*` (project agents have no plugin namespace).",
        "- In skills, links `../../resources/`, `../../docs/`, `../../agents/`, `../../TESTING.md` point into `../../egm/`.",
        "- In `egm/docs/`, links `../skills/` became `../../skills/`.",
        "- In `egm-draft/SKILL.md`, the example link `[design draft](/absolute/project/design_draft.md)` is split in two code spans, so the repository link check does not read it as a link.",
        "- Claude adapters moved from `.claude-plugin/agents/<persona>.md` to `agents/<name>.md`.",
        "- Markdown files under `egm/` without frontmatter start with `<!-- check-doc-paths: ignore-file -->`, because they cite upstream paths.",
        "- Not copied: tests, site, tools, scripts, host manifests other than Claude, OpenSpec CLI (optional upstream).",
        "",
        f"## Files with a `{MARK}` line inserted after the frontmatter",
        "",
        "The line sends the reader to `egm/LOCAL.md`, which holds every semantic change.",
        "",
    ]
    lines += [f"- `{c}`" for c in changed]
    return "\n".join(lines) + "\n"


def same_tree(a: Path, b: Path) -> bool:
    cmp = filecmp.dircmp(a, b)
    if cmp.left_only or cmp.right_only or cmp.diff_files or cmp.funny_files:
        return False
    return all(same_tree(a / d, b / d) for d in cmp.common_dirs)


def egm_paths(root: Path) -> list[Path]:
    out = [root / "egm"]
    out += sorted((root / "skills").glob("egm*")) if (root / "skills").is_dir() else []
    out += sorted((root / "agents").glob("egm-*.md")) if (root / "agents").is_dir() else []
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--upstream", required=True, type=Path)
    ap.add_argument("--ref", required=True)
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    up = args.upstream.resolve()
    commit = subprocess.run(["git", "-C", str(up), "rev-parse", "HEAD"], capture_output=True, text=True,
                            check=True).stdout.strip()
    tag = subprocess.run(["git", "-C", str(up), "rev-parse", f"{args.ref}^{{commit}}"], capture_output=True,
                         text=True).stdout.strip()
    if tag != commit:
        sys.exit(f"upstream HEAD {commit} is not {args.ref} ({tag or 'ref not found'}): check out the tag first")

    diff = False
    for base, dest in TARGETS.items():
        with tempfile.TemporaryDirectory() as tmp:
            stage = Path(tmp)
            build(up, stage, base, args.ref, commit)
            for p in egm_paths(stage):
                target = dest / p.relative_to(stage)
                if args.check:
                    same = (same_tree(p, target) if p.is_dir() and target.is_dir()
                            else target.is_file() and filecmp.cmp(p, target, shallow=False))
                    if not same:
                        print(f"differs: {target.relative_to(REPO)}")
                        diff = True
                    continue
                if target.is_dir():
                    shutil.rmtree(target)
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.move(str(p), str(target))
    return 1 if diff else 0


if __name__ == "__main__":
    sys.exit(main())
