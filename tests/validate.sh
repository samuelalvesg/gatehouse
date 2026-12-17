#!/usr/bin/env bash
# Validates frontmatter of every agent/skill and that install.sh is idempotent.
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
fail=0
check() { # file, required keys...
  local f="$1"; shift
  [ "$(sed -n 1p "$f")" = "---" ] || { echo "no frontmatter: $f"; fail=1; return; }
  local fm; fm="$(awk 'NR>1 && /^---$/{exit} NR>1{print}' "$f")"
  for k in "$@"; do echo "$fm" | grep -q "^$k:" || { echo "missing $k: $f"; fail=1; }; done
}
# Every enabled plugin "name@marketplace" must name a marketplace declared in
# extraKnownMarketplaces, or a session that only reads the repo cannot install it.
check_settings() {
  python3 - "$1" <<'PY'
import json, sys
d = json.load(open(sys.argv[1]))
known = set(d.get("extraKnownMarketplaces", {}))
bad = [p for p in d.get("enabledPlugins", {}) if "@" not in p or p.split("@", 1)[1] not in known]
for p in bad: print(f"plugin without declared marketplace: {p} ({sys.argv[1]})")
sys.exit(1 if bad else 0)
PY
}
for f in "$root"/template/.claude/agents/*.md; do check "$f" name description tools model; done
for f in "$root"/template/.claude/skills/*/SKILL.md; do check "$f" name description; done
check_settings "$root/template/.claude/settings.json" || fail=1
neg="$(mktemp)"
echo '{"enabledPlugins": {"x@undeclared": true}}' > "$neg"
if check_settings "$neg" >/dev/null; then echo "check_settings accepted an undeclared marketplace"; fail=1; fi
rm -f "$neg"
[ -f "$root/template/.claude/skills/verify-delivery/SKILL.md" ] || { echo "missing skill verify-delivery"; fail=1; }
python3 -B -m unittest -q "$root/tests/test_guard.py" || fail=1
python3 -B -m unittest -q "$root/tests/test_review_repo.py" || fail=1
for f in "$root"/template/.claude/hooks/* "$root"/template/.claude/rules/*; do
  cmp -s "$f" "$root/profiles/code-common/root/.claude/${f#"$root"/template/.claude/}" || { echo "code-common copy differs: $f"; fail=1; }
done
merged="$(mktemp -d)"
python3 "$root/scripts/merge-claude-settings.py" "$merged" && cp "$merged/.claude/settings.json" "$merged/first"
python3 "$root/scripts/merge-claude-settings.py" "$merged" && cmp -s "$merged/first" "$merged/.claude/settings.json" || { echo "settings merge is not idempotent"; fail=1; }
rm -rf "$merged"
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
"$root/install.sh" "$tmp" >/dev/null
echo "keep" > "$tmp/AGENTS.md"
"$root/install.sh" "$tmp" >/dev/null
[ "$(cat "$tmp/AGENTS.md")" = "keep" ] || { echo "install overwrote existing file"; fail=1; }

# SPECIFICS.md belongs to the repository: a forced install keeps it and --check ignores it.
spec_tmp="$(mktemp -d)"
"$root/install.sh" "$spec_tmp" --profile code-repo >/dev/null
spec_file="$(find -L "$spec_tmp/.claude/skills" -name SKILL.md -print -quit | xargs dirname)/SPECIFICS.md"
echo "repo paths" > "$spec_file"
"$root/install.sh" "$spec_tmp" --profile code-repo --force >/dev/null
[ "$(cat "$spec_file")" = "repo paths" ] || { echo "forced install overwrote SPECIFICS.md"; fail=1; }
"$root/install.sh" "$spec_tmp" --profile code-repo --check >/dev/null || { echo "--check reported SPECIFICS.md"; fail=1; }
rm -rf "$spec_tmp"
# A source that ships SPECIFICS.md must be refused.
bad_src="$(mktemp -d)"; cp -a "$root/." "$bad_src/" 2>/dev/null || true
echo "x" > "$bad_src/template/.agents/skills/grill-me/SPECIFICS.md"
if "$bad_src/install.sh" "$(mktemp -d)" >/dev/null 2>&1; then echo "install accepted a SPECIFICS.md in template/"; fail=1; fi
rm -rf "$bad_src"

# Profiles: a fresh install must
# pass --check, hold valid agents/skills/JSON, and --check must notice drift.
for lf in "$root"/profiles/*/LAYERS; do
  prof="$(basename "$(dirname "$lf")")"
  t="$(mktemp -d)"
  "$root/install.sh" "$t" --profile "$prof" >/dev/null
  "$root/install.sh" "$t" --profile "$prof" --check >/dev/null || { echo "profile $prof: fresh install fails --check"; fail=1; }
  for f in "$t"/.claude/agents/*.md "$t"/.agents/agents/*.md; do [ -f "$f" ] && check "$f" name description tools model; done
  for f in "$t"/.claude/skills/*/SKILL.md "$t"/.agents/skills/*/SKILL.md; do [ -f "$f" ] && check "$f" name description; done
  for j in "$t"/.claude/settings.json "$t"/.mcp.json; do
    [ -f "$j" ] || continue
    python3 -c "import json,sys; json.load(open(sys.argv[1]))" "$j" || { echo "profile $prof: invalid JSON $j"; fail=1; }
  done
  [ -f "$t/.claude/settings.json" ] && { check_settings "$t/.claude/settings.json" || fail=1; }
  victim="$(find -L "$t/.claude/skills" -name SKILL.md -print -quit)"
  echo "drift" >> "$victim"
  if "$root/install.sh" "$t" --profile "$prof" --check >/dev/null; then echo "profile $prof: --check missed a changed file"; fail=1; fi
  "$root/install.sh" "$t" --profile "$prof" --force >/dev/null
  rm -f "$victim"
  "$root/install.sh" "$t" --profile "$prof" --check >/dev/null && { echo "profile $prof: --check missed a deleted file"; fail=1; } || true
  "$root/install.sh" "$t" --profile "$prof" --force >/dev/null
  d="$(dirname "$(find -L "$t/.claude/skills" -name SKILL.md -print -quit)")"
  mkdir -p "$d/../zz-extra-skill" && echo "---" > "$d/../zz-extra-skill/SKILL.md"
  if "$root/install.sh" "$t" --profile "$prof" --check >/dev/null; then echo "profile $prof: --check missed an unknown skill"; fail=1; fi
  rm -rf "$t"
done

# The Dart layers are copies of template/ files: agents differ only by the
# TEAM.md pointer, skills are byte-identical (verify-delivery is per repo).
for f in "$root"/profiles/dart-base/root/.claude/agents/*.md; do
  n="$(basename "$f")"
  sed 's#following `AGENTS.md`#following `.claude/TEAM.md`#; s#standard handoff format in `AGENTS.md`#standard handoff format in `.claude/TEAM.md`#' \
    "$root/template/.agents/agents/$n" | cmp -s - "$f" || { echo "dart-base agent drifted from template: $n"; fail=1; }
done
for layer in dart-base flutter-ui; do
  for d in "$root"/profiles/$layer/root/.claude/skills/*/; do
    n="$(basename "$d")"
    [ "$n" = "verify-delivery" ] && continue
    diff -r "$d" "$root/template/.agents/skills/$n" >/dev/null 2>&1 || { echo "$layer skill drifted from template: $n"; fail=1; }
  done
done
# Skills: structure of every skill (frontmatter, links, scripts, placeholders) and the validator's own tests.
python3 "$root/template/scripts/skills/validate_skills.py" --root "$root/template" >/dev/null || { echo "validate_skills: errors in template skills"; fail=1; }
# Unit tests of every script folder, and the Node tests of the security audit validators.
for d in "$root"/template/scripts/*/; do
  ls "$d"test_*.py >/dev/null 2>&1 || continue
  n="$(basename "$d")"
  (cd "$root/template" && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s "scripts/$n" -p 'test_*.py' >/dev/null 2>&1) || { echo "unit tests failed: template/scripts/$n"; fail=1; }
done
if command -v node >/dev/null; then
  node --test "$root"/extras/security-audit/*.test.cjs >/dev/null 2>&1 || { echo "node tests failed: extras/security-audit"; fail=1; }
else
  echo "NOT RUN: node missing (extras/security-audit tests)"; fail=1
fi
# Literature and patterns registry: every pattern cites a registered source and has a valid status.
python3 "$root/scripts/docs/check_registry.py" "$root" >/dev/null || { echo "check_registry: errors in docs/LITERATURE.md or docs/PATTERNS.md"; fail=1; }
# Evaluation cases: structure only; the runs themselves are recorded in evals/README.md.
python3 "$root/scripts/docs/check_evals.py" "$root" >/dev/null || { echo "check_evals: errors in evals/*.json"; fail=1; }
exit $fail
