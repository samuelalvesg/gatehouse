#!/usr/bin/env bash
# SessionStart: puts the branch, the pending changes and the handoff in context.
cd "${CLAUDE_PROJECT_DIR:-.}" 2>/dev/null || exit 0
git status -sb 2>/dev/null | head -15
f=.claude/SESSION_HANDOFF.md
if [ -f "$f" ]; then
  echo "--- $f (intent, not fact: recheck before acting) ---"
  head -40 "$f"
fi
exit 0
