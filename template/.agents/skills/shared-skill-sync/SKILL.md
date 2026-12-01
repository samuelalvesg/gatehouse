---
name: shared-skill-sync
description: Syncs a gatehouse shared skill into a consumer repository on a branch (core SKILL.md and references from origin/main, the project SPECIFICS.md kept, and drift against other copies reported). Use when a shared skill must be copied, updated or compared in a project repository.
---

> Before acting, read `SPECIFICS.md` in this skill's folder if it exists. It holds this repository's exact paths, commands and rules. Start your answer with one line: `SPECIFICS: read` or `SPECIFICS: absent`.

# Shared skill sync

## Steps
1. Take the skill from `origin/main` of the central repository (`<central-clone>`, a local clone of gatehouse), not from a local `main` that may be stale.
2. Create a branch in the target repository from its default branch; do not change other branches or worktrees.
3. Keep the project `SPECIFICS.md`; move project rules there first if the skill has them.
4. Copy `SKILL.md` and `references/*` from the central path `template/.agents/skills/<name>/` on `origin/main` (profile copies: `profiles/<layer>/root/.claude/skills/<name>/`); do not edit the core in the target.
5. Check parity: for each `SKILL.md` and `references/*` file, `git -C <central-clone> show origin/main:<path> | cmp - <target file>` must succeed. Exclude the project `SPECIFICS.md`.
6. Commit locally; push and open a PR only on approval.

## Drift
- For each differing file, report the newest central commit that touched it (`git -C <central-clone> log -1 --format=%H origin/main -- <path>`), and whether the target copy equals an earlier central blob (`git -C <central-clone> log --format=%H origin/main -- <path>`, compared with `cmp`).

## Output
Steps done, parity per file as PASS or FAIL, and drift as a list.
