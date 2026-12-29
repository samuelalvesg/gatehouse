# Git and pull requests

- Commit or push only when the user asks. Never commit directly on the default branch.
- Never force push or `reset --hard`; after rebasing your own branch use `--force-with-lease`.
- Commit messages are short and direct, with no co-author or AI trailer and no tool footer.
- One pull request per repository. Keep it a draft while work accumulates: drafts skip CI.
- A changed submodule is committed and pushed before the pointer that references it.
- Depend on a git package by tag, never by a branch name.
- Branch names: `<type>/<gate>/<slug>` for work merged through the gate branch `gate/<gate>` (merge with `--no-ff`), `<type>/<slug>` otherwise. A merged pull request deletes the branches it contained (`.github/workflows/delete-merged-branches.yml`); delete any other only with proof of merge.
