"""Tests for example evaluation, skill validation, and deterministic packaging."""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

import support

evaluator = support.load_module(support.EVALUATOR_PATH, "evaluate_examples_under_test")
validator = support.load_module(support.VALIDATOR_PATH, "validate_skill_tools_under_test")
packager = support.load_module(support.PACKAGER_PATH, "package_skill_under_test")


def _run_tool(script: Path, args: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(script), *args],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        cwd=str(support.ROOT),
        check=False,
    )


def _copy_skill(tmp: str) -> Path:
    target = Path(tmp) / "civil-engineering-humanizer"
    shutil.copytree(
        support.SKILL_DIR,
        target,
        ignore=shutil.ignore_patterns("__pycache__", "*.pyc", "*.pyo"),
    )
    return target


class ExampleParsingTests(unittest.TestCase):
    def test_parse_chinese_and_english_examples(self) -> None:
        zh_cases = evaluator.parse_cases(support.SKILL_DIR / "references" / "examples-zh.md")
        en_cases = evaluator.parse_cases(support.SKILL_DIR / "references" / "examples-en.md")
        self.assertEqual([case["id"] for case in zh_cases], [f"zh-{index:02d}" for index in range(1, 12)])
        self.assertEqual([case["id"] for case in en_cases], [f"en-{index:02d}" for index in range(1, 5)])
        for case in zh_cases + en_cases:
            self.assertTrue(case["before"].strip())
            self.assertTrue(case["after"].strip())
            self.assertNotEqual(case["before"], case["after"])

    def test_parse_errors(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            no_markers = Path(tmp) / "none.md"
            no_markers.write_text("no markers here\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                evaluator.parse_cases(no_markers)

            one_block = Path(tmp) / "one.md"
            one_block.write_text(
                "<!-- case: t-01 -->\n## t-01\n```text\nonly before\n```\n",
                encoding="utf-8",
            )
            with self.assertRaises(ValueError):
                evaluator.parse_cases(one_block)

            empty_block = Path(tmp) / "empty.md"
            empty_block.write_text(
                "<!-- case: t-01 -->\n```text\nbefore\n```\n```text\n   \n```\n",
                encoding="utf-8",
            )
            with self.assertRaises(ValueError):
                evaluator.parse_cases(empty_block)

            duplicate = Path(tmp) / "dup.md"
            duplicate.write_text(
                "<!-- case: t-01 -->\n```text\nbefore\n```\n```text\nafter\n```\n"
                "<!-- case: t-01 -->\n```text\nbefore\n```\n```text\nafter\n```\n",
                encoding="utf-8",
            )
            with self.assertRaises(ValueError):
                evaluator.parse_cases(duplicate)


class ExampleEvaluationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.report = evaluator.evaluate_examples()

    def test_report_metadata_and_disclaimer(self) -> None:
        self.assertEqual(self.report["tool"], "evaluate_examples")
        self.assertEqual(self.report["version"], "1.0.0")
        self.assertEqual(self.report["rules_version"], "1.0.0")
        method = self.report["method"].lower()
        self.assertIn("heuristic", method)
        self.assertIn("not", method)
        self.assertRegex(self.report["evaluated_on"], r"^\d{4}-\d{2}-\d{2}$")

    def test_all_after_examples_have_zero_findings(self) -> None:
        after_clean = [case["id"] for case in self.report["cases"] if case["after_rule_ids"]]
        self.assertEqual(after_clean, [])
        for case in self.report["cases"]:
            summary = case["after"]["summary"]
            for key in ("errors", "warnings", "infos", "total"):
                self.assertEqual(summary[key], 0, (case["id"], key))

    def test_before_examples_trigger_findings_and_reduction_is_recorded(self) -> None:
        for case in self.report["cases"]:
            self.assertTrue(case["before_rule_ids"], case["id"])
            before = case["before"]["summary"]
            after = case["after"]["summary"]
            self.assertGreater(before["errors"] + before["warnings"], 0, case["id"])
            self.assertEqual(after["errors"] + after["warnings"], 0, case["id"])
        for language in ("zh", "en"):
            block = self.report["languages"][language]
            self.assertGreater(block["before"]["total_findings"], 0, language)
            self.assertEqual(block["after"]["total_findings"], 0, language)
            self.assertGreater(block["before"]["flags_per_1000_units"], 0, language)
            self.assertEqual(block["after"]["flags_per_1000_units"], 0, language)
            self.assertEqual(block["flag_rate_reduction_percent"], 100.0, language)
            self.assertGreater(block["after"]["units"], block["before"]["units"], language)
        self.assertEqual(self.report["languages"]["zh"]["cases"], 11)
        self.assertEqual(self.report["languages"]["en"]["cases"], 4)
        self.assertEqual(self.report["languages"]["zh"]["before"]["errors"], 1)
        self.assertEqual(self.report["languages"]["en"]["before"]["errors"], 0)

    def test_language_detection_matches_case_language(self) -> None:
        for case in self.report["cases"]:
            self.assertEqual(case["language"], case["id"].split("-", 1)[0])

    def test_cli_outputs_and_exit_codes(self) -> None:
        text_proc = _run_tool(support.EVALUATOR_PATH, ["--format", "text"])
        self.assertEqual(text_proc.returncode, 0, text_proc.stderr.decode("utf-8", "replace"))
        text_out = text_proc.stdout.decode("utf-8")
        self.assertIn("Heuristic linter counts only", text_out)
        self.assertIn("[zh] cases=11", text_out)
        self.assertIn("[en] cases=4", text_out)

        md_proc = _run_tool(support.EVALUATOR_PATH, ["--format", "markdown"])
        self.assertEqual(md_proc.returncode, 0)
        self.assertIn("| Case |", md_proc.stdout.decode("utf-8"))

        with tempfile.TemporaryDirectory() as tmp:
            out_path = Path(tmp) / "report.json"
            json_proc = _run_tool(
                support.EVALUATOR_PATH,
                ["--format", "json", "--out", str(out_path), "--quiet"],
            )
            self.assertEqual(json_proc.returncode, 0, json_proc.stderr.decode("utf-8", "replace"))
            self.assertEqual(json_proc.stdout, b"")
            payload = json.loads(out_path.read_text(encoding="utf-8"))
        self.assertEqual(payload["tool"], "evaluate_examples")
        self.assertEqual(len(payload["cases"]), 15)

    def test_cli_returns_two_for_missing_skill_dir(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            proc = _run_tool(support.EVALUATOR_PATH, ["--skill-dir", str(Path(tmp) / "missing")])
        self.assertEqual(proc.returncode, 2)
        self.assertIn("evaluate_examples: error:", proc.stderr.decode("utf-8", "replace"))


class PackageTests(unittest.TestCase):
    def test_package_contents_are_clean_and_deterministic(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            first = packager.package_skill(support.SKILL_DIR, Path(tmp) / "first.zip")
            second = packager.package_skill(support.SKILL_DIR, Path(tmp) / "second.zip")
            first_bytes = first.out_path.read_bytes()
            second_bytes = second.out_path.read_bytes()
            self.assertEqual(first_bytes, second_bytes)
            self.assertEqual(first.archive_sha256, second.archive_sha256)
            self.assertEqual(first.files, second.files)

            with zipfile.ZipFile(first.out_path) as archive:
                names = archive.namelist()
                self.assertEqual(names, sorted(names))
                self.assertIn("civil-engineering-humanizer/SKILL.md", names)
                self.assertIn("civil-engineering-humanizer/references/style_rules.json", names)
                self.assertIn("civil-engineering-humanizer/scripts/style_lint.py", names)
                self.assertTrue(all(name.startswith("civil-engineering-humanizer/") for name in names))
                self.assertFalse(any("__pycache__" in name or name.endswith(".pyc") for name in names))
                self.assertFalse(any(name.endswith((".DS_Store", "Thumbs.db")) for name in names))
                for info in archive.infolist():
                    self.assertEqual(info.date_time, packager.FIXED_ZIP_DATE)
                    self.assertEqual(info.compress_type, zipfile.ZIP_DEFLATED)
                self.assertEqual(
                    archive.read("civil-engineering-humanizer/SKILL.md"),
                    (support.SKILL_DIR / "SKILL.md").read_bytes(),
                )

    def test_package_excludes_caches_os_files_and_editor_artifacts(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            skill = _copy_skill(tmp)
            (skill / "scripts" / "__pycache__").mkdir()
            (skill / "scripts" / "__pycache__" / "style_lint.cpython-313.pyc").write_bytes(b"cache")
            (skill / ".DS_Store").write_bytes(b"os")
            (skill / "references" / "Thumbs.db").write_bytes(b"os")
            (skill / "references" / "draft.pyc").write_bytes(b"cache")
            (skill / "scripts" / "._style_lint.py").write_bytes(b"mac")
            result = packager.package_skill(skill, Path(tmp) / "out.zip")
            with zipfile.ZipFile(result.out_path) as archive:
                names = set(archive.namelist())
            self.assertNotIn("civil-engineering-humanizer/.DS_Store", names)
            self.assertNotIn("civil-engineering-humanizer/references/Thumbs.db", names)
            self.assertNotIn("civil-engineering-humanizer/references/draft.pyc", names)
            self.assertNotIn("civil-engineering-humanizer/scripts/._style_lint.py", names)
            self.assertFalse(any("__pycache__" in name for name in names))
            self.assertIn("civil-engineering-humanizer/scripts/style_lint.py", names)

    def test_package_requires_core_files(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            skill = _copy_skill(tmp)
            (skill / "scripts" / "style_lint.py").unlink()
            with self.assertRaises(FileNotFoundError):
                packager.package_skill(skill, Path(tmp) / "out.zip")
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(FileNotFoundError):
                packager.package_skill(Path(tmp) / "missing", Path(tmp) / "out.zip")

    def test_cli_success_and_failure(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out_path = Path(tmp) / "nested" / "skill.zip"
            proc = _run_tool(
                support.PACKAGER_PATH,
                ["--out", str(out_path), "--quiet"],
            )
            self.assertEqual(proc.returncode, 0, proc.stderr.decode("utf-8", "replace"))
            self.assertTrue(out_path.is_file())
            self.assertIn("Packaged civil-engineering-humanizer", proc.stdout.decode("utf-8"))

            failing = _run_tool(
                support.PACKAGER_PATH,
                ["--skill-dir", str(Path(tmp) / "missing"), "--out", str(Path(tmp) / "bad.zip")],
            )
            self.assertEqual(failing.returncode, 1)
            self.assertIn("Packaging failed", failing.stderr.decode("utf-8", "replace"))


class ValidatorCliTests(unittest.TestCase):
    def test_validator_cli_passes_and_reports(self) -> None:
        proc = _run_tool(support.VALIDATOR_PATH, ["--quiet"])
        self.assertEqual(proc.returncode, 0, proc.stdout.decode("utf-8", "replace"))
        stdout = proc.stdout.decode("utf-8")
        self.assertIn("PASS civil-engineering-humanizer:", stdout)

        with tempfile.TemporaryDirectory() as tmp:
            report = validator.validate_skill(support.SKILL_DIR)
            payload = report.to_dict()
            self.assertTrue(payload["passed"])
            self.assertEqual(payload["skill"], "civil-engineering-humanizer")
            self.assertEqual(payload["errors"], [])


if __name__ == "__main__":
    unittest.main()
