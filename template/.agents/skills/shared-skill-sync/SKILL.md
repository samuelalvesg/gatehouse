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

## Split test
Apply to every sentence when a skill is written, promoted or changed:
1. Does it name a path, package, project, script or command line of one repository, a decision record, an owner's standing order, a tenant or customer, a domain term from that repository's glossary, an agent role only that repository has, or a dated incident there? Then it goes to that repository's `SPECIFICS.md`.
2. Otherwise it goes to `SKILL.md`, written for any repository, with placeholders such as `<app>/lib` or "the repository's migration check".
3. When a generic sentence needs the specific value, `SKILL.md` says where to find it ("path in SPECIFICS") instead of the value.

A skill that exists only in one repository is written already split there, and its core is promoted here; until then that repository's copy is the source.

## Evaluation checklist
Run it each time a skill is created or changed, and record the result in the change description:
- [ ] Every sentence passed the split test; no repository specific is left in `SKILL.md` or `references/*`.
- [ ] `SKILL.md` has the `SPECIFICS.md` pointer line under the front matter, in the wording the other shared skills use.
- [ ] Each consumer that needs a path, command, decision or term has it in its own `SPECIFICS.md`, which adds or overrides (with a reason) and never repeats the core.
- [ ] The skill name is generic; a repository-named variant of a shared skill is merged into the shared one plus `SPECIFICS.md`.
- [ ] Parity: each consumer copy of `SKILL.md` and `references/*` equals the central `origin/main` blob (Steps, 5), or the difference is recorded as pending promotion.
- [ ] The change description lists the consumer repositories that must sync it.

## Output
Steps done, parity per file as PASS or FAIL, and drift as a list.
