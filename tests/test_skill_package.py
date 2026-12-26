"""Structural and content checks for the skill package."""

from __future__ import annotations

import json
import re
import shutil
import tempfile
import tokenize
import unittest
from pathlib import Path

import support

validator = support.load_module(support.VALIDATOR_PATH, "validate_skill_under_test")
CJK_RE = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff]")


def _copy_skill(tmp: str) -> Path:
    target = Path(tmp) / "civil-engineering-humanizer"
    shutil.copytree(
        support.SKILL_DIR,
        target,
        ignore=shutil.ignore_patterns("__pycache__", "*.pyc", "*.pyo"),
    )
    return target


class SkillPackageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.report = validator.validate_skill(support.SKILL_DIR)
        cls.skill_text = (support.SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
        cls.fields, cls.body, cls.frontmatter_issues = validator.parse_frontmatter(cls.skill_text)

    def test_validator_passes_on_repository_skill(self) -> None:
        self.assertEqual(self.report.errors, [])
        self.assertTrue(self.report.passed)
        self.assertEqual(self.report.skill_name, "civil-engineering-humanizer")
        self.assertGreater(self.report.checks_passed, 20)

    def test_frontmatter_is_valid(self) -> None:
        self.assertEqual(self.frontmatter_issues, [])
        self.assertEqual(self.fields.get("name"), "civil-engineering-humanizer")
        description = self.fields.get("description", "")
        self.assertGreater(len(description), 80)
        self.assertLessEqual(len(description), 1024)
        self.assertNotIn("\n", description)
        self.assertIn("civil-engineering", description.lower())
        self.assertIn("AI-style", description)
        self.assertIn("when_to_use", self.fields)
        self.assertIn("argument-hint", self.fields)
        self.assertRegex(self.fields["name"], r"^[a-z0-9-]+$")

    def test_body_is_under_line_limit_and_has_required_sections(self) -> None:
        self.assertLess(len(self.body.splitlines()), 500)
        for heading in (
            "## What this skill changes",
            "## Core standard",
            "## Fact integrity",
            "## Workflow",
            "## Modes",
            "## Hard rules",
            "## Reference routing",
            "## Running the linter",
            "## Output contract",
            "## Final self-check",
        ):
            self.assertIn(heading, self.body)

    def test_skill_states_limits_and_honesty(self) -> None:
        lowered = self.body.lower()
        self.assertIn("not an ai-detector evasion tool", lowered)
        self.assertIn("never invent project data", lowered)
        self.assertIn("100% human", lowered)
        self.assertIn("detectors are unreliable", lowered)
        self.assertIn("shall", self.body)
        self.assertIn("截水帷幕", self.body + (support.SKILL_DIR / "references" / "terminology-zh.md").read_text(encoding="utf-8"))

    def test_all_reference_and_script_files_are_routed(self) -> None:
        mentioned = set(validator._extract_local_paths(self.body))
        expected = {"scripts/style_lint.py"}
        for folder in ("references",):
            for path in sorted((support.SKILL_DIR / folder).iterdir()):
                if path.is_file() and path.suffix in {".md", ".json"}:
                    expected.add(f"{folder}/{path.name}")
        self.assertEqual(expected - mentioned, set())
        for relative in mentioned:
            self.assertTrue((support.SKILL_DIR / relative).is_file(), relative)

    def test_reference_documents_are_substantive(self) -> None:
        expected_sections = {
            "style-rules-zh.md": "## 1.",
            "style-rules-en.md": "## 1.",
            "terminology-zh.md": "## 6.",
            "terminology-en.md": "## 9.",
            "genres-zh.md": "## 1.",
            "genres-en.md": "## 1.",
            "standards.md": "## 1.",
            "sources.md": "## 1.",
        }
        for filename, marker in expected_sections.items():
            text = (support.SKILL_DIR / "references" / filename).read_text(encoding="utf-8")
            self.assertGreater(len(text), 2000, filename)
            self.assertIn(marker, text, filename)

    def test_examples_have_expected_case_ids(self) -> None:
        pattern = re.compile(r"<!--\s*case:\s*([A-Za-z0-9_-]+)\s*-->")
        zh_ids = pattern.findall((support.SKILL_DIR / "references" / "examples-zh.md").read_text(encoding="utf-8"))
        en_ids = pattern.findall((support.SKILL_DIR / "references" / "examples-en.md").read_text(encoding="utf-8"))
        self.assertEqual(zh_ids, [f"zh-{index:02d}" for index in range(1, 12)])
        self.assertEqual(en_ids, [f"en-{index:02d}" for index in range(1, 5)])

    def test_rules_json_has_expected_shape_and_volume(self) -> None:
        data = json.loads(
            (support.SKILL_DIR / "references" / "style_rules.json").read_text(encoding="utf-8")
        )
        for language in ("zh", "en"):
            block = data["languages"][language]
            total = len(block["literal_rules"]) + len(block["regex_rules"])
            self.assertGreaterEqual(total, 40, language)
            for section in ("literal_rules", "regex_rules"):
                for rule in block[section]:
                    self.assertTrue(rule["message"].strip(), rule["id"])
                    self.assertTrue(rule["suggestion"].strip(), rule["id"])
                    self.assertEqual(rule["message"], rule["message"].strip(), rule["id"])
        zh_error_rules = [
            rule["id"]
            for rule in data["languages"]["zh"]["literal_rules"]
            if rule["severity"] == "error"
        ]
        self.assertIn("zh.term.slump", zh_error_rules)

    def test_no_forbidden_docs_or_unresolved_markers(self) -> None:
        files = [
            path
            for path in support.SKILL_DIR.rglob("*")
            if path.is_file() and "__pycache__" not in path.parts
        ]
        for path in files:
            self.assertNotIn(path.name.lower(), {"readme.md", "changelog.md", "installation_guide.md"})
            try:
                text = path.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            self.assertNotIn("TO" + "DO:", text, str(path))
            self.assertNotIn("FIX" + "ME", text, str(path))

    def test_python_files_compile_and_comments_are_english(self) -> None:
        python_files = sorted((support.SKILL_DIR / "scripts").glob("*.py")) + sorted(
            support.TOOLS_DIR.glob("*.py")
        )
        self.assertGreaterEqual(len(python_files), 4)
        for path in python_files:
            source = path.read_text(encoding="utf-8")
            compile(source, str(path), "exec")
            with path.open(encoding="utf-8") as handle:
                for token in tokenize.generate_tokens(handle.readline):
                    if token.type == tokenize.COMMENT:
                        self.assertIsNone(CJK_RE.search(token.string), f"{path}: {token.string}")

    def test_validator_detects_broken_packages(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            skill = _copy_skill(tmp)
            (skill / "references" / "standards.md").unlink()
            report = validator.validate_skill(skill)
            self.assertFalse(report.passed)
            self.assertTrue(any("references/standards.md" in error for error in report.errors))

        with tempfile.TemporaryDirectory() as tmp:
            skill = _copy_skill(tmp)
            (skill / "README.md").write_text("extra", encoding="utf-8")
            report = validator.validate_skill(skill)
            self.assertFalse(report.passed)
            self.assertTrue(any("extraneous documentation" in error for error in report.errors))

        with tempfile.TemporaryDirectory() as tmp:
            skill = _copy_skill(tmp)
            path = skill / "SKILL.md"
            path.write_text(path.read_text(encoding="utf-8") + "\n" + "TO" + "DO: fix later\n", encoding="utf-8")
            report = validator.validate_skill(skill)
            self.assertFalse(report.passed)
            self.assertTrue(any("unresolved" in error for error in report.errors))

        with tempfile.TemporaryDirectory() as tmp:
            skill = _copy_skill(tmp)
            path = skill / "SKILL.md"
            text = path.read_text(encoding="utf-8").replace(
                "name: civil-engineering-humanizer",
                "name: wrong-name",
                1,
            )
            path.write_text(text, encoding="utf-8")
            report = validator.validate_skill(skill)
            self.assertFalse(report.passed)
            self.assertTrue(any("does not match folder name" in error for error in report.errors))

        with tempfile.TemporaryDirectory() as tmp:
            skill = _copy_skill(tmp)
            path = skill / "references" / "style_rules.json"
            path.write_text("{broken", encoding="utf-8")
            report = validator.validate_skill(skill)
            self.assertFalse(report.passed)
            self.assertTrue(any("cannot parse JSON" in error for error in report.errors))

        with tempfile.TemporaryDirectory() as tmp:
            skill = _copy_skill(tmp)
            path = skill / "scripts" / "style_lint.py"
            path.write_text("def broken(:\n", encoding="utf-8")
            report = validator.validate_skill(skill)
            self.assertFalse(report.passed)
            self.assertTrue(any("does not compile" in error for error in report.errors))

        with tempfile.TemporaryDirectory() as tmp:
            report = validator.validate_skill(Path(tmp) / "missing-skill")
            self.assertFalse(report.passed)

    def test_validator_checks_description_length_and_body_lines(self) -> None:
        long_description = "x" * 1025
        with tempfile.TemporaryDirectory() as tmp:
            skill = _copy_skill(tmp)
            path = skill / "SKILL.md"
            fields, body, _ = validator.parse_frontmatter(path.read_text(encoding="utf-8"))
            text = path.read_text(encoding="utf-8").replace(fields["description"], long_description, 1)
            path.write_text(text, encoding="utf-8")
            report = validator.validate_skill(skill)
            self.assertFalse(report.passed)
            self.assertTrue(any("maximum is 1024" in error for error in report.errors))

        with tempfile.TemporaryDirectory() as tmp:
            skill = _copy_skill(tmp)
            path = skill / "SKILL.md"
            fields, body, _ = validator.parse_frontmatter(path.read_text(encoding="utf-8"))
            text = path.read_text(encoding="utf-8").replace(body, body + ("extra line\n" * 600), 1)
            path.write_text(text, encoding="utf-8")
            report = validator.validate_skill(skill)
            self.assertFalse(report.passed)
            self.assertTrue(any("must be under 500 lines" in error for error in report.errors))

    def test_validator_rejects_missing_frontmatter_delimiters(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            skill = _copy_skill(tmp)
            path = skill / "SKILL.md"
            path.write_text("# No frontmatter\n", encoding="utf-8")
            report = validator.validate_skill(skill)
            self.assertFalse(report.passed)
            self.assertTrue(any("frontmatter" in error for error in report.errors))


if __name__ == "__main__":
    unittest.main()
