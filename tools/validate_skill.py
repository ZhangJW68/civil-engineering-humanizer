#!/usr/bin/env python3
"""Validate the structure and bundled assets of the civil-engineering-humanizer skill.

Standard library only. Checks SKILL.md frontmatter, folder-name agreement,
body length, local references, JSON rule schema, and Python syntax. Exits 0
when valid, 1 when validation fails, and 2 on usage errors.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_SKILL_DIR = REPO_ROOT / "civil-engineering-humanizer"

NAME_PATTERN = re.compile(r"^[a-z0-9-]+$")
MAX_DESCRIPTION_CHARS = 1024
MAX_BODY_LINES = 500
FORBIDDEN_DOCS = {"readme.md", "changelog.md", "installation_guide.md"}
CACHE_DIR_NAMES = {"__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache"}
CACHE_FILE_NAMES = {".ds_store", "thumbs.db", "desktop.ini"}
REQUIRED_FILES = (
    "SKILL.md",
    "references/style_rules.json",
    "scripts/style_lint.py",
)
VALID_CATEGORIES = {
    "template",
    "inflated",
    "vague",
    "marketing",
    "terminology",
    "syntax",
    "structure",
    "punctuation",
    "hedging",
    "content",
}
VALID_SEVERITIES = {"error", "warning", "info"}
LOCAL_REF_PATTERN = re.compile(r"`((?:references|scripts|assets)/[^`\s]+)`")
MARKDOWN_LINK_PATTERN = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
UNRESOLVED_PATTERNS = (
    ("TO" + "DO:", "unresolved to-do marker"),
    ("FIX" + "ME", "unresolved fix-me marker"),
)
THRESHOLD_KEYS = {
    "zh": {
        "sentence_soft_max",
        "sentence_hard_max",
        "paragraph_soft_max",
        "min_sentences_for_variation",
        "sentence_cv_min",
        "bullet_ratio_max",
        "bold_lead_bullet_ratio_max",
        "em_dash_per_1000_max",
        "transition_per_1000_max",
        "long_sentence_ratio_max",
        "min_chars_for_anchor_check",
        "signpost_min_distinct",
    },
    "en": {
        "sentence_soft_max",
        "sentence_hard_max",
        "paragraph_soft_max",
        "min_sentences_for_variation",
        "sentence_cv_min",
        "bullet_ratio_max",
        "bold_lead_bullet_ratio_max",
        "em_dash_per_1000_max",
        "transition_per_1000_max",
        "long_sentence_ratio_max",
        "min_words_for_anchor_check",
        "signpost_min_distinct",
    },
}


@dataclass
class ValidationReport:
    skill_dir: Path
    skill_name: str = ""
    checks_passed: int = 0
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    @property
    def passed(self) -> bool:
        return not self.errors

    def ok(self, message: str = "") -> None:
        self.checks_passed += 1
        del message

    def error(self, message: str) -> None:
        self.errors.append(message)

    def warn(self, message: str) -> None:
        self.warnings.append(message)

    def to_dict(self) -> dict[str, Any]:
        return {
            "skill": self.skill_name or self.skill_dir.name,
            "skill_dir": str(self.skill_dir),
            "passed": self.passed,
            "checks_passed": self.checks_passed,
            "errors": list(self.errors),
            "warnings": list(self.warnings),
        }


def _strip_quotes(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in {'"', "'"}:
        return value[1:-1]
    return value


def parse_frontmatter(text: str) -> tuple[dict[str, str], str, list[str]]:
    """Parse the simple single-line YAML frontmatter used by SKILL.md."""
    issues: list[str] = []
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, text, ["SKILL.md must start with a frontmatter delimiter '---'"]
    closing = None
    for index in range(1, len(lines)):
        if lines[index].strip() == "---":
            closing = index
            break
    if closing is None:
        return {}, text, ["frontmatter is missing a closing '---' delimiter"]

    fields: dict[str, str] = {}
    for offset, raw in enumerate(lines[1:closing], start=2):
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        if raw[0].isspace():
            issues.append(f"line {offset}: continuation lines are not supported; keep fields on one line")
            continue
        if ":" not in raw:
            issues.append(f"line {offset}: expected 'key: value'")
            continue
        key, value = raw.split(":", 1)
        key = key.strip()
        if not key:
            issues.append(f"line {offset}: empty key")
            continue
        if key in fields:
            issues.append(f"line {offset}: duplicate key '{key}'")
            continue
        fields[key] = _strip_quotes(value)
    body = "\n".join(lines[closing + 1 :])
    return fields, body, issues


def _extract_local_paths(body: str) -> list[str]:
    """Return local skill-relative paths mentioned in SKILL.md."""
    paths: list[str] = []
    for match in LOCAL_REF_PATTERN.finditer(body):
        paths.append(match.group(1))
    for match in MARKDOWN_LINK_PATTERN.finditer(body):
        target = match.group(1).strip().split("#", 1)[0]
        if not target or target.startswith(("http://", "https://", "mailto:")):
            continue
        if target.startswith(("references/", "scripts/", "assets/")):
            paths.append(target)
    unique: list[str] = []
    for path in paths:
        if path not in unique:
            unique.append(path)
    return unique


def _iter_skill_files(skill_dir: Path) -> list[Path]:
    files: list[Path] = []
    for path in sorted(skill_dir.rglob("*")):
        if path.is_file():
            files.append(path)
    return files


def _validate_rules_json(path: Path, report: ValidationReport) -> None:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        report.error(f"{path.name}: cannot parse JSON: {exc}")
        return

    error_count = len(report.errors)
    if not isinstance(data, dict):
        report.error("style_rules.json: top level must be an object")
        return
    for key in ("version", "updated", "description", "thresholds", "languages"):
        if key not in data:
            report.error(f"style_rules.json: missing top-level key '{key}'")
        else:
            report.ok()
    if len(report.errors) > error_count:
        return

    for key in ("version", "updated", "description"):
        if not isinstance(data[key], str) or not data[key].strip():
            report.error(f"style_rules.json: '{key}' must be a non-empty string")
        else:
            report.ok()

    thresholds = data["thresholds"]
    languages = data["languages"]
    if not isinstance(thresholds, dict) or not isinstance(languages, dict):
        report.error("style_rules.json: 'thresholds' and 'languages' must be objects")
        return
    expected_languages = {"zh", "en"}
    if set(languages) != expected_languages:
        report.error(f"style_rules.json: languages must be exactly {sorted(expected_languages)}")
    else:
        report.ok()

    seen_ids: dict[str, str] = {}
    for lang in sorted(expected_languages & set(languages)):
        lang_data = languages[lang]
        if not isinstance(lang_data, dict):
            report.error(f"style_rules.json: languages.{lang} must be an object")
            continue

        lang_thresholds = thresholds.get(lang)
        if not isinstance(lang_thresholds, dict):
            report.error(f"style_rules.json: thresholds.{lang} must be an object")
        else:
            missing = sorted(THRESHOLD_KEYS[lang] - set(lang_thresholds))
            if missing:
                report.error(f"style_rules.json: thresholds.{lang} missing keys: {', '.join(missing)}")
            else:
                report.ok()
            for key, value in lang_thresholds.items():
                if isinstance(value, bool) or not isinstance(value, (int, float)):
                    report.error(f"style_rules.json: thresholds.{lang}.{key} must be a number")

        for list_key in ("transitions", "signposts"):
            if not isinstance(lang_data.get(list_key), list) or not lang_data.get(list_key):
                report.error(f"style_rules.json: languages.{lang}.{list_key} must be a non-empty list")
            elif not all(isinstance(item, str) and item.strip() for item in lang_data[list_key]):
                report.error(f"style_rules.json: languages.{lang}.{list_key} must contain non-empty strings")
            else:
                report.ok()

        for list_key, pattern_key in (("literal_rules", "phrases"), ("regex_rules", "regex")):
            rules = lang_data.get(list_key)
            if not isinstance(rules, list):
                report.error(f"style_rules.json: languages.{lang}.{list_key} must be a list")
                continue
            for index, rule in enumerate(rules):
                label = f"languages.{lang}.{list_key}[{index}]"
                if not isinstance(rule, dict):
                    report.error(f"style_rules.json: {label} must be an object")
                    continue
                for key in ("id", "category", "severity", "message", "suggestion"):
                    if not isinstance(rule.get(key), str) or not rule[key].strip():
                        report.error(f"style_rules.json: {label}.{key} must be a non-empty string")
                rule_id = rule.get("id")
                if isinstance(rule_id, str):
                    if not rule_id.startswith(f"{lang}."):
                        report.error(f"style_rules.json: rule id '{rule_id}' must start with '{lang}.'")
                    if rule_id in seen_ids:
                        report.error(f"style_rules.json: duplicate rule id '{rule_id}'")
                    seen_ids[rule_id] = label
                if rule.get("category") not in VALID_CATEGORIES:
                    report.error(f"style_rules.json: {label} has invalid category {rule.get('category')!r}")
                if rule.get("severity") not in VALID_SEVERITIES:
                    report.error(f"style_rules.json: {label} has invalid severity {rule.get('severity')!r}")

                if pattern_key == "phrases":
                    phrases = rule.get("phrases")
                    if not isinstance(phrases, list) or not phrases or not all(
                        isinstance(item, str) and item for item in phrases
                    ):
                        report.error(f"style_rules.json: {label}.phrases must be a non-empty list of strings")
                    if "regex" in rule:
                        report.error(f"style_rules.json: {label} must have 'phrases' or 'regex', not both")
                else:
                    regex = rule.get("regex")
                    if not isinstance(regex, str) or not regex:
                        report.error(f"style_rules.json: {label}.regex must be a non-empty string")
                    else:
                        try:
                            re.compile(regex, re.IGNORECASE if rule.get("flags") == "i" else 0)
                        except re.error as exc:
                            report.error(f"style_rules.json: {label}.regex does not compile: {exc}")
                    if "phrases" in rule:
                        report.error(f"style_rules.json: {label} must have 'regex' or 'phrases', not both")
                flags = rule.get("flags")
                if flags is not None and flags != "i":
                    report.error(f"style_rules.json: {label}.flags must be 'i' when present")

    if len(report.errors) == error_count:
        report.ok()


def validate_skill(skill_dir: Path | str = DEFAULT_SKILL_DIR) -> ValidationReport:
    skill_dir = Path(skill_dir)
    report = ValidationReport(skill_dir=skill_dir)
    if not skill_dir.exists() or not skill_dir.is_dir():
        report.error(f"skill directory does not exist: {skill_dir}")
        return report
    report.ok()

    for required in REQUIRED_FILES:
        if not (skill_dir / required).is_file():
            report.error(f"missing required file: {required}")
        else:
            report.ok()

    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        return report
    try:
        text = skill_md.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        report.error(f"SKILL.md cannot be read as UTF-8: {exc}")
        return report

    fields, body, issues = parse_frontmatter(text)
    for issue in issues:
        report.error(issue)
    if issues:
        return report
    report.ok()

    name = fields.get("name", "")
    description = fields.get("description", "")
    report.skill_name = name or skill_dir.name

    if not name:
        report.error("frontmatter: 'name' is required")
    elif not NAME_PATTERN.match(name):
        report.error(f"frontmatter: name '{name}' must match ^[a-z0-9-]+$")
    elif name != skill_dir.name:
        report.error(f"frontmatter: name '{name}' does not match folder name '{skill_dir.name}'")
    else:
        report.ok()

    if not description:
        report.error("frontmatter: 'description' is required")
    else:
        if len(description) > MAX_DESCRIPTION_CHARS:
            report.error(
                f"frontmatter: description is {len(description)} characters; maximum is {MAX_DESCRIPTION_CHARS}"
            )
        elif "\n" in description:
            report.error("frontmatter: description must be a single line")
        else:
            report.ok()

    for optional in ("when_to_use", "argument-hint"):
        value = fields.get(optional, "")
        if len(value) > MAX_DESCRIPTION_CHARS:
            report.error(f"frontmatter: '{optional}' exceeds {MAX_DESCRIPTION_CHARS} characters")
        elif optional in fields:
            report.ok()

    body_lines = body.splitlines()
    if not body.strip():
        report.error("SKILL.md body is empty")
    elif len(body_lines) >= MAX_BODY_LINES:
        report.error(
            f"SKILL.md body has {len(body_lines)} lines; it must be under {MAX_BODY_LINES} lines"
        )
    else:
        report.ok()

    for relative in _extract_local_paths(body):
        cleaned = relative.replace("\\", "/").strip()
        target = (skill_dir / cleaned).resolve()
        try:
            target.relative_to(skill_dir.resolve())
        except ValueError:
            report.error(f"SKILL.md references a path outside the skill folder: {relative}")
            continue
        if not target.exists():
            report.error(f"SKILL.md references a missing path: {relative}")
        else:
            report.ok()

    forbidden_found = False
    for path in skill_dir.iterdir():
        if path.is_file() and path.name.lower() in FORBIDDEN_DOCS:
            report.error(f"extraneous documentation inside the skill folder: {path.name}")
            forbidden_found = True
    for path in _iter_skill_files(skill_dir):
        if path.name.lower() in FORBIDDEN_DOCS:
            relative = path.relative_to(skill_dir).as_posix()
            if not forbidden_found or relative not in {path.name for path in skill_dir.iterdir()}:
                report.error(f"extraneous documentation inside the skill folder: {relative}")
            forbidden_found = True
    if not forbidden_found:
        report.ok()

    cache_artifacts: list[str] = []
    for path in skill_dir.rglob("*"):
        relative_parts = path.relative_to(skill_dir).parts
        if path.is_dir() and path.name in CACHE_DIR_NAMES:
            cache_artifacts.append("/".join(relative_parts) + "/")
        elif path.is_file() and (
            path.suffix in {".pyc", ".pyo"} or path.name.lower() in CACHE_FILE_NAMES
        ):
            cache_artifacts.append("/".join(relative_parts))
    if cache_artifacts:
        report.warn(
            "generated cache artifacts present (excluded by packaging): " + ", ".join(sorted(cache_artifacts))
        )

    markers_found = False
    for path in _iter_skill_files(skill_dir):
        if any(part in CACHE_DIR_NAMES for part in path.relative_to(skill_dir).parts):
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        for line_number, line in enumerate(content.splitlines(), start=1):
            for marker, label in UNRESOLVED_PATTERNS:
                if marker in line:
                    report.error(
                        f"{path.relative_to(skill_dir).as_posix()}:{line_number}: {label} '{marker}'"
                    )
                    markers_found = True
    if not markers_found:
        report.ok()

    rules_path = skill_dir / "references" / "style_rules.json"
    if rules_path.is_file():
        before_errors = len(report.errors)
        _validate_rules_json(rules_path, report)
        if len(report.errors) == before_errors:
            report.ok()

    scripts_dir = skill_dir / "scripts"
    if scripts_dir.is_dir():
        python_files = sorted(scripts_dir.rglob("*.py"))
        if not python_files:
            report.error("scripts/ contains no Python files")
        for script in python_files:
            try:
                source = script.read_text(encoding="utf-8")
                compile(source, str(script), "exec")
            except (OSError, UnicodeDecodeError, SyntaxError) as exc:
                report.error(f"{script.relative_to(skill_dir).as_posix()}: does not compile: {exc}")
            else:
                report.ok()

    return report


def _render_report(report: ValidationReport, quiet: bool = False) -> str:
    lines: list[str] = []
    if not quiet:
        for message in report.errors:
            lines.append(f"ERROR: {message}")
        for message in report.warnings:
            lines.append(f"WARNING: {message}")
    name = report.skill_name or report.skill_dir.name
    status = "PASS" if report.passed else "FAIL"
    lines.append(
        f"{status} {name}: {report.checks_passed} checks passed, "
        f"{len(report.errors)} error(s), {len(report.warnings)} warning(s)"
    )
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate a skill folder for Qoder.")
    parser.add_argument(
        "skill_dir",
        nargs="?",
        default=str(DEFAULT_SKILL_DIR),
        help="skill directory (default: civil-engineering-humanizer)",
    )
    parser.add_argument("--quiet", action="store_true", help="print only the final status line")
    args = parser.parse_args(argv)

    report = validate_skill(args.skill_dir)
    print(_render_report(report, quiet=args.quiet))
    return 0 if report.passed else 1


if __name__ == "__main__":
    sys.exit(main())
