# CI/CD Pipeline Review

Adapted from Claude-BugHunter (CC BY 4.0), see PROVENANCE.md.

Checklist companion; use with ATTACK-CLASSES.md.

Review criteria for CI/CD configuration (GitHub Actions, GitLab CI, and similar).
Use when a change touches workflow files, runner setup, cloud trust policies or
pipeline secrets. Each check states what good looks like; a finding needs the
workflow file and line that breaks it.

## 1. Untrusted triggers and checkout

- **Check CI-1.1:** workflows triggered by `pull_request_target` or `workflow_run` do not
  check out or execute code from the pull request head.
  **Good looks like:** the privileged job runs only trusted refs (the base branch);
  untrusted code is handled in a separate job with no secrets and a read-only token.

- **Check CI-1.2:** `actions/checkout` in a privileged context does not set `ref` to
  `github.event.pull_request.head.sha` or `head.ref`.
  **Good looks like:** the privileged context never builds or installs from the
  checked-out tree of an untrusted fork.

- **Check CI-1.3:** workflows that run for fork pull requests work without secrets; the
  "send secrets to fork pull requests" setting stays off on private repositories.

- **Check CI-1.4:** a `workflow_run` job does not use artifacts downloaded from an
  untrusted run as trusted input (scripts, configuration, build output).
  **Good looks like:** the artifact is treated as data, validated, and never
  executed or sourced in a privileged job.

## 2. Script injection through event fields

- **Check CI-2.1:** `${{ ... }}` expressions that read attacker-controllable fields
  (PR title, body, branch name, label, commit message, issue text, comment body)
  do not appear inside a `run:` script body.
  **Good looks like:** the value is passed through `env:` and referenced as a
  quoted shell variable (for example `"$PR_TITLE"`), never spliced into the script text.

- **Check CI-2.2:** `actions/github-script` or similar steps do not interpolate event
  fields into JavaScript source.
  **Good looks like:** values are read from `context` or from `process.env` set through `env:`.

- **Check CI-2.3:** untrusted values are not written to `$GITHUB_ENV`, `$GITHUB_OUTPUT` or
  `$GITHUB_PATH`.
  **Good looks like:** values that reach these files are fixed or validated against
  an allowlist, and multi-line values use a random delimiter.

- **Tooling:** a static analyzer such as `actionlint` or `zizmor` run on the
  `.github/workflows/` folder covers this class; a clean run is evidence, not
  proof, so review the sinks by hand as well.

## 3. OIDC trust conditions

- **Check CI-3.1:** a cloud role that trusts GitHub OIDC restricts the `sub` claim to the
  exact repository and, where possible, the branch, environment or workflow
  (for example `repo:ORG/REPO:ref:refs/heads/main` or `repo:ORG/REPO:environment:prod`).
  **Good looks like:** no `StringLike` on `sub` with a broad wildcard such as
  `repo:ORG/*`, and no trust statement that checks only `aud`.

- **Check CI-3.2:** the `aud` claim is pinned to the expected audience.

- **Check CI-3.3:** the workflow requests `id-token: write` only in the job that needs it,
  not at workflow level for every job.

## 4. Secret exposure in logs, artifacts and forks

- **Check CI-4.1:** secrets are not printed, echoed, or written into artifacts, caches or
  step summaries. Debug steps that dump environment variables are absent from
  the default branch.
  **Good looks like:** secrets are used only as `secrets.X` inputs to tools, never
  printed; `::add-mask::` is a backstop, not the control.

- **Check CI-4.2:** `actions/upload-artifact` does not include `.env`, kubeconfig,
  credential files or raw environment dumps.

- **Check CI-4.3:** caches keyed on values an untrusted job can influence are not
  restored by privileged jobs on the default branch.

- **Check CI-4.4:** repository and organisation secrets are scoped to the environments
  that need them, and environments that deploy to production require approval.

## 5. Runners

- **Check CI-5.1:** self-hosted runners are not attached to a public repository or to
  workflows that run for fork pull requests.
  **Good looks like:** ephemeral runners, one job per instance, no long-lived
  credentials on the host.

- **Check CI-5.2:** the runner group and labels limit which repositories can use the runner.

## 6. Pinning and third-party actions

- **Check CI-6.1:** third-party actions are pinned to a full commit SHA, not a mutable tag
  or branch. First-party `actions/*` pins follow the same rule where the project
  policy requires it.

- **Check CI-6.2:** the default `GITHUB_TOKEN` permissions are set to read-only at
  workflow level, with `permissions:` widened per job only when needed.

- **Check CI-6.3:** `pull_request_target` workflows do not run `npm install`, `pip install`
  or `make` on code from the PR.

## Review output

Record each failed check with: file path, line, the check id above, the observed
configuration, and the expected configuration. Mark a check `NOT VERIFIED` when the
repository settings (environments, runner groups, cloud trust policy) live outside
the repository and cannot be read from it.
