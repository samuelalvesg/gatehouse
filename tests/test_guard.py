import importlib.util
import json
import pathlib
import subprocess
import sys
import unittest

GUARD = pathlib.Path(__file__).resolve().parent.parent / "template/.claude/hooks/guard.py"
spec = importlib.util.spec_from_file_location("guard", GUARD)
guard = importlib.util.module_from_spec(spec)
spec.loader.exec_module(guard)

DENIED = [
    "git push --force", "git push -f origin x", "git push -uf origin x", "git push origin +main",
    "cd a && git -C b push --force", "ls\ngit reset --hard HEAD~1", "A=1 git reset --hard",
    'git commit -m "x\n\nCo-Authored-By: a <a@b>"',
    "git commit -m \"$(cat <<'EOF'\nx\nCo-Authored-By: a\nEOF\n)\"",
]
ALLOWED = [
    "git push", "git push --force-with-lease", "git push -u origin feat/x", "git reset HEAD a",
    'echo "git push --force"', 'grep -r "reset --hard" .', 'git commit -m "docs: no push -f"',
    "cat > a.md <<'EOF'\ngit push --force\nEOF", "git log --format=%h", "rm -f build/x",
]


class GuardTest(unittest.TestCase):
    def test_denied_commands(self):
        for command in DENIED:
            self.assertIsNotNone(guard.check_command(command), command)

    def test_allowed_commands(self):
        for command in ALLOWED:
            self.assertIsNone(guard.check_command(command), command)

    def test_paths(self):
        for path in ["/r/.env", "/r/deploy/.env.production", "/r/pki/private/key.pem"]:
            self.assertIsNotNone(guard.check_path(path), path)
        for path in ["/r/.env.example", "/r/src/env.rs", "/r/pki/own/cert.der"]:
            self.assertIsNone(guard.check_path(path), path)

    def test_hook_output(self):
        event = {"tool_name": "Bash", "tool_input": {"command": "git push -f"}}
        result = subprocess.run([sys.executable, str(GUARD)], input=json.dumps(event),
                                capture_output=True, text=True, check=True)
        self.assertEqual("deny", json.loads(result.stdout)["hookSpecificOutput"]["permissionDecision"])


if __name__ == "__main__":
    unittest.main()
