"""Tests for validate_skills.py. Run: python3 -m unittest discover -s scripts/skills -p 'test_*.py'"""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

import validate_skills as vs

GOOD = """---
name: sample-skill
description: Checks the validator with a valid description. Use when testing the skill validator.
---

# Sample

## Procedure

1. Do the thing.
"""


def make_repo(skill_text: str, name: str = "sample-skill", index: str = "") -> Path:
    root = Path(tempfile.mkdtemp())
    skill = root / ".agents" / "skills" / name
    skill.mkdir(parents=True)
    (skill / "SKILL.md").write_text(skill_text, encoding="utf-8")
    (root / ".agents" / "SKILLS-INDEX.md").write_text(index, encoding="utf-8")
    return root


class ValidateSkillTests(unittest.TestCase):
    def check(self, text: str, name: str = "sample-skill") -> tuple[list[str], list[str]]:
        root = make_repo(text, name)
        return vs.validate_skill(root / ".agents" / "skills" / name, root)

    def test_valid_skill_passes(self):
        errors, warnings = self.check(GOOD)
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

    def test_name_must_match_folder(self):
        errors, _ = self.check(GOOD, name="other-name")
        self.assertTrue(any("frontmatter name" in e for e in errors))

    def test_block_scalar_description_is_read(self):
        text = GOOD.replace(
            "description: Checks the validator with a valid description. Use when testing the skill validator.",
            "description: >\n  Checks the validator with a block scalar description.\n  Use when testing the skill validator.",
        )
        errors, warnings = self.check(text)
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

    def test_unquoted_colon_in_description_is_an_error(self):
        errors, _ = self.check(GOOD.replace("Checks the validator", "Checks: the validator"))
        self.assertTrue(any("needs quotes" in e for e in errors))

    def test_quoted_colon_in_description_is_fine(self):
        text = GOOD.replace("description: Checks the validator with a valid description. Use when testing the skill validator.",
                            'description: "Checks: the validator. Use when testing the skill validator."')
        errors, warnings = self.check(text)
        self.assertEqual((errors, warnings), ([], []))

    def test_name_with_reserved_word_is_an_error(self):
        errors, _ = self.check(GOOD.replace("name: sample-skill", "name: claude-helper"), name="claude-helper")
        self.assertTrue(any("reserved word" in e for e in errors))

    def test_name_with_uppercase_is_an_error(self):
        errors, _ = self.check(GOOD.replace("name: sample-skill", "name: Sample_Skill"), name="Sample_Skill")
        self.assertTrue(any("lowercase" in e for e in errors))

    def test_description_with_tags_is_an_error(self):
        errors, _ = self.check(GOOD.replace("Use when testing", "<b>Use</b> when testing"))
        self.assertTrue(any("XML-style tags" in e for e in errors))

    def test_description_without_trigger_is_a_warning(self):
        _, warnings = self.check(GOOD.replace("Use when testing the skill validator.", "Validates the sample."))
        self.assertTrue(any("no trigger" in w for w in warnings))

    def test_description_in_first_person_is_a_warning(self):
        _, warnings = self.check(GOOD.replace("Checks the validator", "I check the validator"))
        self.assertTrue(any("first or second person" in w for w in warnings))

    def test_long_reference_without_toc_is_a_warning(self):
        root = make_repo(GOOD)
        skill = root / ".agents" / "skills" / "sample-skill"
        (skill / "reference.md").write_text("# Ref\n" + "line\n" * 120, encoding="utf-8")
        _, warnings = vs.validate_skill(skill, root)
        self.assertTrue(any("table of contents" in w for w in warnings))

    def test_long_reference_with_toc_is_fine(self):
        root = make_repo(GOOD)
        skill = root / ".agents" / "skills" / "sample-skill"
        (skill / "reference.md").write_text("# Ref\n## Contents\n- A\n" + "line\n" * 120, encoding="utf-8")
        _, warnings = vs.validate_skill(skill, root)
        self.assertFalse(any("table of contents" in w for w in warnings))

    def test_sibling_link_not_linked_from_skill_is_a_warning(self):
        root = make_repo(GOOD)
        skill = root / ".agents" / "skills" / "sample-skill"
        (skill / "a.md").write_text("See [b](b.md).\n", encoding="utf-8")
        (skill / "b.md").write_text("end\n", encoding="utf-8")
        _, warnings = vs.validate_skill(skill, root)
        self.assertTrue(any("partial file" in w for w in warnings))

    def test_sibling_link_also_linked_from_skill_is_fine(self):
        root = make_repo(GOOD + "\nSee [a](a.md) and [b](b.md).\n")
        skill = root / ".agents" / "skills" / "sample-skill"
        (skill / "a.md").write_text("See [b](b.md).\n", encoding="utf-8")
        (skill / "b.md").write_text("end\n", encoding="utf-8")
        _, warnings = vs.validate_skill(skill, root)
        self.assertFalse(any("partial file" in w for w in warnings))

    def test_broken_link_in_reference_is_an_error(self):
        root = make_repo(GOOD)
        skill = root / ".agents" / "skills" / "sample-skill"
        (skill / "a.md").write_text("See [gone](gone.md).\n", encoding="utf-8")
        errors, _ = vs.validate_skill(skill, root)
        self.assertTrue(any("missing file 'gone.md'" in e for e in errors))

    def test_missing_heading_is_an_error(self):
        errors, _ = self.check(GOOD.replace("# Sample", "Sample").replace("## Procedure", "Procedure"))
        self.assertTrue(any("no section heading" in e for e in errors))

    def test_placeholder_outside_code_is_an_error(self):
        errors, _ = self.check(GOOD + "\n# <Comandos de entrega na ordem>\n")
        self.assertTrue(any("unfilled placeholder" in e for e in errors))

    def test_placeholder_inside_code_is_allowed(self):
        errors, _ = self.check(GOOD + "\n```\n# <Ticket title>\n```\n")
        self.assertEqual(errors, [])

    def test_nested_fence_hides_placeholder(self):
        text = GOOD + "\n````markdown\n```\n# <Ticket title>\n```\n````\n"
        errors, _ = self.check(text)
        self.assertEqual(errors, [])

    def test_broken_local_link_is_an_error(self):
        errors, _ = self.check(GOOD + "\nSee [report](REPORT.md).\n")
        self.assertTrue(any("missing file 'REPORT.md'" in e for e in errors))

    def test_missing_script_is_an_error(self):
        errors, _ = self.check(GOOD + "\nRun `scripts/nope/missing.py`.\n")
        self.assertTrue(any("missing script" in e for e in errors))

    def test_index_mentions_missing_skill_is_an_error(self):
        root = make_repo(GOOD, index="| `ghost-skill` | x |\n")
        errors, _ = vs.validate_index(root / ".agents" / "skills", root / ".agents" / "SKILLS-INDEX.md")
        self.assertTrue(any("ghost-skill" in e for e in errors))

    def test_unlisted_skill_is_only_a_warning(self):
        root = make_repo(GOOD, index="| `other` | x |\n")
        errors, warnings = vs.validate_index(root / ".agents" / "skills", root / ".agents" / "SKILLS-INDEX.md")
        self.assertEqual(errors, [])
        self.assertTrue(any("sample-skill" in w for w in warnings))

    def test_template_block_placeholder_is_allowed(self):
        errors, _ = self.check(GOOD + "\n<local-ticket-template>\n# <NN> — <Ticket title>\n</local-ticket-template>\n")
        self.assertEqual(errors, [])


if __name__ == "__main__":
    unittest.main()
