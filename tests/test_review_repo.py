import importlib.util
import pathlib
import tempfile
import unittest

SCRIPT = pathlib.Path(__file__).resolve().parent.parent / "scripts/review-repo.py"
spec = importlib.util.spec_from_file_location("review_repo", SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class ReviewTest(unittest.TestCase):
    def test_findings(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = pathlib.Path(tmp)
            (repo / "src").mkdir()
            (repo / "src/a.py").write_text("")
            (repo / ".claude/rules").mkdir(parents=True)
            (repo / ".claude/rules/x.md").write_text("See `src/a.py` and `src/gone.py`. Second pass.\n")
            (repo / ".agents/rules").mkdir(parents=True)
            (repo / ".agents/rules/y.md").write_text("y\n")
            (repo / ".claude/agents").mkdir()
            (repo / ".claude/agents/local-only.md").write_text("no frontmatter\n")
            found = "\n".join(module.review(repo))
            self.assertIn("path does not exist: src/gone.py", found)
            self.assertNotIn("src/a.py", found)
            self.assertIn("leftover merge fragment", found)
            self.assertIn("y.md: not loaded", found)
            self.assertIn("no hooks", found)
            self.assertIn("local-only.md: not in gatehouse", found)
            self.assertIn("local-only.md: no frontmatter description", found)
            self.assertIn("guard.py: missing", found)


if __name__ == "__main__":
    unittest.main()
