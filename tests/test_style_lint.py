"""Tests for the deterministic style linter and its CLI."""

from __future__ import annotations

import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import support

linter = support.load_module(support.LINTER_PATH, "style_lint_under_test")

CLEAN_ZH = (
    "围护墙 CX-07 孔实测最大侧移 26.8 mm，累计预警值为 40 mm。"
    "当前变形速率 0.84 mm/d，低于预警速率 2.0 mm/d。"
    "建议将 CX-05 孔观测频率提高至 1 次/d，并复核支撑轴力。"
)

CLEAN_EN = (
    "The maximum wall deflection is 26.8 mm at 9.5 m depth in borehole CX-07, "
    "against a cumulative warning value of 40 mm. "
    "Movement at CX-05 increased by 3.1 mm this week at 0.84 mm/d, up from 0.41 mm/d. "
    "Raise the reading frequency at CX-05 and CX-07 to once per day and check the strut loads "
    "against the design values."
)


def run_cli(args: list[str], stdin_bytes: bytes | None = None) -> subprocess.CompletedProcess:
    command = [sys.executable, str(support.LINTER_PATH), *args]
    return subprocess.run(
        command,
        input=stdin_bytes,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        cwd=str(support.ROOT),
        check=False,
    )


class RuleLoadingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.ruleset = linter.load_rules()

    def test_ruleset_metadata_and_languages(self) -> None:
        self.assertEqual(self.ruleset.version, "1.0.0")
        self.assertRegex(self.ruleset.updated, r"^\d{4}-\d{2}-\d{2}$")
        self.assertEqual(set(self.ruleset.languages), {"zh", "en"})
        for language in ("zh", "en"):
            lang_rules = self.ruleset.languages[language]
            self.assertTrue(lang_rules.transitions)
            self.assertTrue(lang_rules.signposts)
            self.assertGreaterEqual(len(lang_rules.rules), 30)
            self.assertIn("sentence_soft_max", lang_rules.thresholds)
            self.assertIn("sentence_hard_max", lang_rules.thresholds)

    def test_rule_ids_are_unique_and_prefixed(self) -> None:
        seen: set[str] = set()
        for language, lang_rules in self.ruleset.languages.items():
            for rule in lang_rules.rules:
                self.assertTrue(rule.id.startswith(f"{language}."), rule.id)
                self.assertNotIn(rule.id, seen)
                seen.add(rule.id)
                self.assertIn(rule.severity, ("error", "warning", "info"))
                self.assertIn(rule.category, linter.CATEGORIES)

    def test_default_thresholds_match_documented_values(self) -> None:
        zh = self.ruleset.languages["zh"].thresholds
        en = self.ruleset.languages["en"].thresholds
        self.assertEqual(zh["sentence_soft_max"], 60.0)
        self.assertEqual(zh["sentence_hard_max"], 95.0)
        self.assertEqual(en["sentence_soft_max"], 32.0)
        self.assertEqual(en["sentence_hard_max"], 45.0)
        self.assertEqual(zh["sentence_cv_min"], 0.22)
        self.assertEqual(en["sentence_cv_min"], 0.25)

    def test_custom_rule_file_is_loaded(self) -> None:
        raw = json.loads(support.SKILL_DIR.joinpath("references", "style_rules.json").read_text(encoding="utf-8"))
        custom = copy.deepcopy(raw)
        custom["languages"]["zh"]["literal_rules"].append(
            {
                "id": "zh.test.forbidden_phrase",
                "category": "template",
                "severity": "warning",
                "phrases": ["测试禁用词"],
                "message": "Custom test phrase.",
                "suggestion": "Remove it.",
            }
        )
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "rules.json"
            path.write_text(json.dumps(custom, ensure_ascii=False), encoding="utf-8")
            ruleset = linter.load_rules(path)
            result = linter.lint_text("现场记录出现测试禁用词，需要替换。", lang="zh", ruleset=ruleset)
        self.assertIn("zh.test.forbidden_phrase", support.rule_ids(result))

    def test_invalid_rule_files_raise_value_error(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            missing = Path(tmp) / "missing.json"
            with self.assertRaises(ValueError):
                linter.load_rules(missing)
            bad_json = Path(tmp) / "bad.json"
            bad_json.write_text("{not json", encoding="utf-8")
            with self.assertRaises(ValueError):
                linter.load_rules(bad_json)
            raw = json.loads(
                support.SKILL_DIR.joinpath("references", "style_rules.json").read_text(encoding="utf-8")
            )
            broken = copy.deepcopy(raw)
            broken["thresholds"]["zh"]["sentence_soft_max"] = "sixty"
            bad_type = Path(tmp) / "bad_type.json"
            bad_type.write_text(json.dumps(broken, ensure_ascii=False), encoding="utf-8")
            with self.assertRaises(ValueError):
                linter.load_rules(bad_type)
            broken_regex = copy.deepcopy(raw)
            broken_regex["languages"]["en"]["regex_rules"].append(
                {
                    "id": "en.test.bad_regex",
                    "category": "template",
                    "severity": "warning",
                    "regex": "(unclosed",
                    "message": "bad",
                    "suggestion": "fix",
                }
            )
            bad_regex = Path(tmp) / "bad_regex.json"
            bad_regex.write_text(json.dumps(broken_regex, ensure_ascii=False), encoding="utf-8")
            with self.assertRaises(ValueError):
                linter.load_rules(bad_regex)


class LanguageDetectionTests(unittest.TestCase):
    def test_detects_chinese_and_english(self) -> None:
        self.assertEqual(linter.detect_language("围护墙测斜最大值位于 CX-07 孔，累计侧移 26.8 mm。"), "zh")
        self.assertEqual(linter.detect_language(CLEAN_EN), "en")
        self.assertEqual(linter.detect_language("混凝土结构设计应满足承载力与正常使用要求。"), "zh")

    def test_auto_language_in_lint_result(self) -> None:
        zh = linter.lint_text(CLEAN_ZH)
        en = linter.lint_text(CLEAN_EN)
        self.assertEqual(zh.language, "zh")
        self.assertEqual(en.language, "en")


class ChineseRulesTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.ruleset = linter.load_rules()

    def lint(self, text: str, lang: str = "zh"):
        return linter.lint_text(text, lang=lang, ruleset=self.ruleset)

    def test_zh_lexical_rules(self) -> None:
        text = (
            "随着城市化进程不断加快，基坑工程至关重要。综上所述，现场存在塌落度损失和砼养护问题，"
            "建议加强监测，严格按相关规范执行。"
        )
        result = self.lint(text)
        ids = support.rule_ids(result)
        expected = {
            "zh.template.rapid_development",
            "zh.inflated.crucial",
            "zh.template.summary",
            "zh.term.slump",
            "zh.term.concrete_abbrev",
            "zh.vague.monitor_advice",
            "zh.vague.comply",
        }
        self.assertTrue(expected.issubset(ids), sorted(expected - ids))
        flags = support.rule_map(result)
        self.assertEqual(flags["zh.term.slump"][0].severity, "error")

    def test_overlapping_terms_are_deduplicated(self) -> None:
        result = self.lint("本工程钢筋砼墙按图施工。")
        ids = support.rule_ids(result)
        self.assertIn("zh.term.rebar_concrete", ids)
        self.assertNotIn("zh.term.concrete_abbrev", ids)
        self.assertEqual(len(support.rule_map(result)["zh.term.rebar_concrete"]), 1)

    def test_clean_chinese_text_has_no_findings(self) -> None:
        result = self.lint(CLEAN_ZH)
        self.assertEqual(result.findings, [], [f.rule for f in result.findings])

    def test_proper_terms_are_not_flagged(self) -> None:
        text = (
            "混凝土强度等级 C30，到场坍落度 180 mm，水胶比 0.42。"
            "坑侧采用截水帷幕，按 GB 50497-2019 的累计值和速率双控要求设置预警值。"
        )
        result = self.lint(text)
        self.assertFalse(
            [f for f in result.findings if f.category == "terminology"],
            [(f.rule, f.excerpt) for f in result.findings],
        )

    def test_code_comments_headings_and_tables_are_masked(self) -> None:
        text = (
            "# 监测周报\n\n"
            "| 项目 | 取值 |\n| --- | --- |\n| 坍落度 | 160 mm |\n\n"
            "正文中混凝土坍落度按专项方案控制，现场实测 180 mm。\n\n"
            "```text\n综上所述，塌落度至关重要，建议加强监测。\n```\n\n"
            "行内 `砼` 与 <!-- 综上所述 --> 以及 `style_lint.py` 不参与检查。\n"
        )
        result = self.lint(text)
        lexical = [
            f.rule
            for f in result.findings
            if f.rule.startswith(("zh.template", "zh.term", "zh.inflated", "zh.vague"))
        ]
        self.assertEqual(lexical, [])

    def test_overlong_and_long_sentences(self) -> None:
        overlong = "现场监测显示" + "围护墙侧移" * 20 + "。"
        result = self.lint(overlong)
        self.assertIn("syntax.overlong_sentence", support.rule_ids(result))
        hard = support.rule_map(result)["syntax.overlong_sentence"][0]
        self.assertEqual(hard.severity, "warning")

        soft = "现场监测显示" + "围护墙侧移" * 11 + "。"
        soft_result = self.lint(soft)
        self.assertIn("syntax.long_sentence", support.rule_ids(soft_result))
        self.assertEqual(support.rule_map(soft_result)["syntax.long_sentence"][0].severity, "info")

    def test_uniform_sentences_trigger_structure_warning(self) -> None:
        text = "现场监测数据表明围护墙侧移保持稳定。" * 8
        result = self.lint(text)
        self.assertIn("structure.uniform_sentences", support.rule_ids(result))
        self.assertLess(result.metrics["sentence_length_cv"], 0.05)

    def test_bullet_dumping_and_bold_leads(self) -> None:
        text = (
            "现场按监测方案执行，发现异常按预案处置。\n\n"
            "- **测点加密**：对 CX-05 孔按 1 次/d 观测。\n"
            "- **复核轴力**：检查支撑轴力与设计值。\n"
            "- **巡查管线**：记录 DN800 管线沉降。\n"
            "- **留存影像**：拍摄地表裂缝并编号。\n"
            "- **报送周报**：周五前汇总监测数据。\n"
            "- **预警响应**：达到阈值立即通知负责人。\n"
        )
        result = self.lint(text)
        ids = support.rule_ids(result)
        self.assertIn("structure.bullet_dumping", ids)
        self.assertIn("structure.bold_lead_bullets", ids)
        self.assertGreater(result.metrics["bullet_ratio"], 0.55)

    def test_em_dash_and_transition_overload(self) -> None:
        em_dash_text = "监测——复核——处置——记录。" * 3
        self.assertIn("punctuation.em_dash_overuse", support.rule_ids(self.lint(em_dash_text)))

        transition_text = (
            "综上所述，CX-05 孔本周侧移增加 3.1 mm。由此可见，支护体系仍在变形。"
            "值得注意的是，管线沉降速率达到 0.4 mm/d。此外，应加密观测。因此，下周需复核。"
        )
        result = self.lint(transition_text)
        self.assertIn("structure.transition_overload", support.rule_ids(result))
        self.assertGreater(result.metrics["transitions_per_1000"], 5.0)

    def test_signpost_ladder(self) -> None:
        text = "首先，核对测点编号。其次，检查仪器检定证书。再次，复测基准点。最后，整理周报。"
        result = self.lint(text)
        self.assertIn("structure.signpost_ladder", support.rule_ids(result))

    def test_long_paragraph_and_missing_anchor(self) -> None:
        sentence = "现场巡视未见渗漏和裂缝。"
        text = sentence * 32
        result = self.lint(text)
        ids = support.rule_ids(result)
        self.assertIn("structure.long_paragraph", ids)
        self.assertIn("content.no_quantitative_anchor", ids)
        self.assertEqual(support.rule_map(result)["structure.long_paragraph"][0].severity, "info")

    def test_quantitative_text_does_not_trigger_anchor(self) -> None:
        text = "现场巡视未见渗漏和裂缝。" * 12 + "测点 CX-05 本周侧移增加 3.1 mm。"
        result = self.lint(text)
        self.assertNotIn("content.no_quantitative_anchor", support.rule_ids(result))


class EnglishRulesTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.ruleset = linter.load_rules()

    def lint(self, text: str, lang: str = "en"):
        return linter.lint_text(text, lang=lang, ruleset=self.ruleset)

    def test_en_lexical_and_false_friend_rules(self) -> None:
        text = (
            "In today's rapidly evolving landscape, the foundation pit is important. "
            "Concrete pouring used a water-cement ratio of 0.42 and a building template. "
            "It is worth noting that the wall plays a pivotal role in excavation safety, and "
            "various factors require effective measures. These steps ensure structural safety. "
            "In conclusion, the project is a testament to good practice. "
        )
        result = self.lint(text)
        ids = support.rule_ids(result)
        expected = {
            "en.template.era",
            "en.term.foundation_pit",
            "en.term.concrete_pouring",
            "en.term.water_cement_ratio",
            "en.term.formwork",
            "en.template.worth_noting",
            "en.template.pivotal_role",
            "en.vague.factors",
            "en.vague.measures",
            "en.vague.ensure",
            "en.template.conclusion_start",
            "en.inflated.testament",
        }
        self.assertTrue(expected.issubset(ids), sorted(expected - ids))

    def test_comply_variants_and_inflections(self) -> None:
        for phrase in (
            "The works were carried out in strict compliance with relevant standards.",
            "The contractor strictly complied with applicable codes.",
            "The design should strictly adhere with all requirements.",
        ):
            result = self.lint(phrase)
            self.assertIn("en.vague.comply", support.rule_ids(result), phrase)

    def test_clean_english_text_has_no_findings(self) -> None:
        result = self.lint(CLEAN_EN)
        self.assertEqual(result.findings, [], [f.rule for f in result.findings])

    def test_en_sentence_lengths_and_uniformity(self) -> None:
        soft = " ".join(["monitor"] * 35) + "."
        soft_result = self.lint(soft)
        self.assertIn("syntax.long_sentence", support.rule_ids(soft_result))

        hard = " ".join(["monitor"] * 46) + "."
        hard_result = self.lint(hard)
        self.assertIn("syntax.overlong_sentence", support.rule_ids(hard_result))

        uniform = "The wall moved two millimetres this week. " * 8
        uniform_result = self.lint(uniform)
        self.assertIn("structure.uniform_sentences", support.rule_ids(uniform_result))
        self.assertLess(uniform_result.metrics["sentence_length_cv"], 0.05)

    def test_en_bullets_bold_leads_and_em_dashes(self) -> None:
        text = (
            "The site team followed the monitoring plan and escalated any exceedance.\n\n"
            "- **Frequency**: read CX-05 once per day.\n"
            "- **Review**: check strut loads against design values.\n"
            "- **Walkdown**: record pipeline settlement along DN800.\n"
            "- **Records**: photograph and number surface cracks.\n"
            "- **Report**: circulate the weekly note by Friday.\n"
            "- **Response**: notify the lead when a trigger is reached.\n"
        )
        result = self.lint(text)
        ids = support.rule_ids(result)
        self.assertIn("structure.bullet_dumping", ids)
        self.assertIn("structure.bold_lead_bullets", ids)

        dashes = "The wall moved — and held. " * 6
        self.assertIn("punctuation.em_dash_overuse", support.rule_ids(self.lint(dashes)))

    def test_en_transitions_signposts_and_anchor(self) -> None:
        transition_text = (
            "The wall moved. However, the rate fell. Moreover, the struts held. "
            "Furthermore, the pipeline settled. Therefore, the team continued. "
            "Consequently, readings stayed below the limit."
        )
        result = self.lint(transition_text)
        self.assertIn("structure.transition_overload", support.rule_ids(result))

        signpost_text = "First, check the point IDs. Second, verify calibration. Finally, file the report."
        self.assertIn("structure.signpost_ladder", support.rule_ids(self.lint(signpost_text)))

        paragraph = (
            "The site team walked the excavation and checked the supports before the morning meeting. "
            * 14
        )
        paragraph_result = self.lint(paragraph)
        ids = support.rule_ids(paragraph_result)
        self.assertIn("structure.long_paragraph", ids)
        self.assertIn("content.no_quantitative_anchor", ids)


class ResultFormattingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.ruleset = linter.load_rules()

    def test_to_dict_locations_and_truncation(self) -> None:
        result = linter.lint_text("\n\n塌落度偏大，且坍落度损失较快。", lang="zh", ruleset=self.ruleset, path="draft.md")
        payload = result.to_dict()
        self.assertEqual(payload["path"], "draft.md")
        self.assertEqual(payload["language"], "zh")
        self.assertEqual(payload["truncated"], 0)
        self.assertEqual(payload["findings"][0]["rule"], "zh.term.slump")
        self.assertEqual(payload["findings"][0]["line"], 3)
        self.assertEqual(payload["findings"][0]["column"], 1)
        self.assertIn("excerpt", payload["findings"][0])
        self.assertIn("summary", payload)
        self.assertIn("metrics", payload)

        truncated = result.to_dict(max_findings=1)
        self.assertEqual(len(truncated["findings"]), 1)
        self.assertEqual(truncated["truncated"], len(result.findings) - 1)

    def test_summary_counts_match_findings(self) -> None:
        result = linter.lint_text("综上所述，塌落度偏大，砼强度不足，建议加强监测。", lang="zh", ruleset=self.ruleset)
        self.assertEqual(result.summary["errors"], sum(1 for f in result.findings if f.severity == "error"))
        self.assertEqual(result.summary["warnings"], sum(1 for f in result.findings if f.severity == "warning"))
        self.assertEqual(result.summary["infos"], sum(1 for f in result.findings if f.severity == "info"))
        self.assertEqual(result.summary["total"], len(result.findings))
        self.assertEqual(sum(result.summary["by_category"].values()), len(result.findings))

    def test_invalid_language_argument_raises(self) -> None:
        with self.assertRaises(ValueError):
            linter.lint_text("text", lang="fr", ruleset=self.ruleset)


class CliTests(unittest.TestCase):
    def test_stdin_text_output_and_default_failure_threshold(self) -> None:
        proc = run_cli(["--lang", "zh"], "现场塌落度偏大。".encode("utf-8"))
        self.assertEqual(proc.returncode, 1, proc.stderr.decode("utf-8", "replace"))
        stdout = proc.stdout.decode("utf-8")
        self.assertIn("<stdin>:1:3: error [zh.term.slump]", stdout)
        self.assertIn("suggestion:", stdout)
        self.assertIn("Summary (<stdin>)", stdout)
        self.assertIn("language=zh", stdout)

    def test_fail_on_never_returns_zero(self) -> None:
        proc = run_cli(["--lang", "zh", "--fail-on", "never"], "现场塌落度偏大。".encode("utf-8"))
        self.assertEqual(proc.returncode, 0)
        self.assertIn("[zh.term.slump]", proc.stdout.decode("utf-8"))

    def test_fail_on_warning_and_info(self) -> None:
        warning_text = "综上所述，现场记录需要复核。".encode("utf-8")
        self.assertEqual(run_cli(["--lang", "zh"], warning_text).returncode, 0)
        self.assertEqual(run_cli(["--lang", "zh", "--fail-on", "warning"], warning_text).returncode, 1)

        info_text = "现场监测显示" + "围护墙侧移" * 11 + "。"
        self.assertEqual(run_cli(["--lang", "zh", "--fail-on", "warning"], info_text.encode("utf-8")).returncode, 0)
        self.assertEqual(run_cli(["--lang", "zh", "--fail-on", "info"], info_text.encode("utf-8")).returncode, 1)

    def test_json_output_and_max_findings(self) -> None:
        text = "综上所述，现场塌落度偏大，且砼强度不足。"
        proc = run_cli(
            ["--lang", "zh", "--format", "json", "--fail-on", "never", "--max-findings", "1"],
            text.encode("utf-8"),
        )
        self.assertEqual(proc.returncode, 0, proc.stderr.decode("utf-8", "replace"))
        payload = json.loads(proc.stdout.decode("utf-8"))
        self.assertEqual(payload["tool"], "style_lint")
        self.assertEqual(payload["version"], "1.0.0")
        self.assertEqual(payload["rules_version"], "1.0.0")
        self.assertEqual(payload["totals"]["files"], 1)
        self.assertEqual(payload["totals"]["shown"], 1)
        file_payload = payload["files"][0]
        self.assertEqual(len(file_payload["findings"]), 1)
        self.assertEqual(file_payload["truncated"], payload["totals"]["total"] - 1)
        self.assertEqual(payload["totals"]["files"], 1)
        for key in ("errors", "warnings", "infos", "total", "by_category"):
            self.assertIn(key, payload["totals"])

    def test_markdown_output(self) -> None:
        proc = run_cli(
            ["--lang", "zh", "--format", "markdown", "--fail-on", "never"],
            "现场塌落度偏大。".encode("utf-8"),
        )
        self.assertEqual(proc.returncode, 0)
        stdout = proc.stdout.decode("utf-8")
        self.assertIn("## `<stdin>` (zh)", stdout)
        self.assertIn("| Severity | Location | Rule | Finding | Suggestion |", stdout)
        self.assertIn("`zh.term.slump`", stdout)

    def test_clean_file_returns_zero(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "clean.md"
            path.write_text(CLEAN_EN, encoding="utf-8")
            proc = run_cli([str(path)])
        self.assertEqual(proc.returncode, 0, proc.stderr.decode("utf-8", "replace"))
        stdout = proc.stdout.decode("utf-8")
        self.assertIn("no findings", stdout)
        self.assertIn("language=en", stdout)

    def test_multiple_files_in_json(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            zh_path = Path(tmp) / "zh.txt"
            en_path = Path(tmp) / "en.txt"
            zh_path.write_text("现场记录显示塌落度偏大，需要调整配合比。", encoding="utf-8")
            en_path.write_text(CLEAN_EN, encoding="utf-8")
            proc = run_cli([str(zh_path), str(en_path), "--format", "json", "--fail-on", "never"])
        self.assertEqual(proc.returncode, 0)
        payload = json.loads(proc.stdout.decode("utf-8"))
        self.assertEqual(payload["totals"]["files"], 2)
        self.assertEqual([item["language"] for item in payload["files"]], ["zh", "en"])

    def test_input_and_configuration_errors_return_two(self) -> None:
        missing = run_cli(["does-not-exist.txt"])
        self.assertEqual(missing.returncode, 2)
        self.assertIn("style_lint: error:", missing.stderr.decode("utf-8", "replace"))

        invalid_utf8 = run_cli(["--lang", "zh"], b"\xff\xfe\x00\x00")
        self.assertEqual(invalid_utf8.returncode, 2)
        self.assertIn("not valid UTF-8", invalid_utf8.stderr.decode("utf-8", "replace"))

        invalid_rules = run_cli(["--rules", "does-not-exist.json"], b"x")
        self.assertEqual(invalid_rules.returncode, 2)

        negative = run_cli(["--max-findings", "-1"], b"x")
        self.assertEqual(negative.returncode, 2)
        self.assertIn("--max-findings", negative.stderr.decode("utf-8", "replace"))


if __name__ == "__main__":
    unittest.main()
