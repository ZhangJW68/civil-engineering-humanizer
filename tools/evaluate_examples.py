#!/usr/bin/env python3
"""Evaluate paired before/after examples with the bundled style linter.

This script does not measure "humanness" and is not an AI-detector benchmark.
It reports how many heuristic style findings the linter raises before and after
the rewrite, plus a few structural metrics, so changes to rules or examples can
be reviewed reproducibly.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import re
import sys
from datetime import date
from pathlib import Path
from typing import Any, Sequence

sys.dont_write_bytecode = True

TOOL_NAME = "evaluate_examples"
TOOL_VERSION = "1.0.0"
REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_SKILL_DIR = REPO_ROOT / "civil-engineering-humanizer"

CASE_MARKER_RE = re.compile(r"<!--\s*case:\s*([A-Za-z0-9_-]+)\s*-->")
TEXT_FENCE_RE = re.compile(r"```text[ \t]*\n(.*?)```", re.DOTALL)
LANGUAGE_FILES = (("zh", "examples-zh.md"), ("en", "examples-en.md"))


def _load_linter(skill_dir: Path) -> Any:
    script = skill_dir / "scripts" / "style_lint.py"
    if not script.is_file():
        raise ValueError(f"linter not found: {script}")
    spec = importlib.util.spec_from_file_location("civil_style_lint", script)
    if spec is None or spec.loader is None:
        raise ValueError(f"cannot import linter: {script}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def parse_cases(path: Path) -> list[dict[str, str]]:
    text = path.read_text(encoding="utf-8-sig")
    markers = list(CASE_MARKER_RE.finditer(text))
    cases: list[dict[str, str]] = []
    seen: set[str] = set()
    for index, marker in enumerate(markers):
        case_id = marker.group(1)
        if case_id in seen:
            raise ValueError(f"{path}: duplicate case id '{case_id}'")
        seen.add(case_id)
        section_end = markers[index + 1].start() if index + 1 < len(markers) else len(text)
        section = text[marker.end():section_end]
        fences = TEXT_FENCE_RE.findall(section)
        if len(fences) < 2:
            raise ValueError(
                f"{path}: case '{case_id}' needs two ```text blocks (Before, After); found {len(fences)}"
            )
        before = fences[0].strip()
        after = fences[1].strip()
        if not before or not after:
            raise ValueError(f"{path}: case '{case_id}' has an empty Before or After block")
        cases.append({"id": case_id, "before": before, "after": after})
    if not cases:
        raise ValueError(f"{path}: no '<!-- case:ID -->' markers found")
    return cases


def _unit_count(result: Any) -> int:
    metrics = result.metrics
    return int(metrics["characters"] if result.language == "zh" else metrics["words"])


def _side_payload(result: Any) -> dict[str, Any]:
    return {
        "summary": dict(result.summary),
        "metrics": dict(result.metrics),
        "units": _unit_count(result),
    }


def _aggregate(cases: list[dict[str, Any]], key: str) -> dict[str, Any]:
    sides = [case[key] for case in cases]
    errors = sum(side["summary"]["errors"] for side in sides)
    warnings = sum(side["summary"]["warnings"] for side in sides)
    infos = sum(side["summary"]["infos"] for side in sides)
    total = sum(side["summary"]["total"] for side in sides)
    flags = errors + warnings
    units = sum(side["units"] for side in sides)

    def weighted_metric(metric: str) -> float:
        numerator = sum(side["metrics"][metric] * side["units"] for side in sides)
        return round(numerator / units, 3) if units else 0.0

    return {
        "errors": errors,
        "warnings": warnings,
        "infos": infos,
        "total_findings": total,
        "error_plus_warning": flags,
        "flags_per_1000_units": round(flags / units * 1000.0, 2) if units else 0.0,
        "findings_per_1000_units": round(total / units * 1000.0, 2) if units else 0.0,
        "units": units,
        "mean_sentence_length": weighted_metric("sentence_length_mean"),
        "mean_sentence_length_cv": weighted_metric("sentence_length_cv"),
        "mean_long_sentence_ratio": weighted_metric("long_sentence_ratio"),
        "mean_bullet_ratio": weighted_metric("bullet_ratio"),
        "mean_transitions_per_1000": weighted_metric("transitions_per_1000"),
        "mean_em_dashes_per_1000": weighted_metric("em_dashes_per_1000"),
    }


def evaluate_examples(skill_dir: Path | str = DEFAULT_SKILL_DIR) -> dict[str, Any]:
    skill_path = Path(skill_dir).resolve()
    references = skill_path / "references"
    linter = _load_linter(skill_path)
    ruleset = linter.load_rules(references / "style_rules.json")

    report_cases: list[dict[str, Any]] = []
    for expected_language, filename in LANGUAGE_FILES:
        path = references / filename
        for case in parse_cases(path):
            before_result = linter.lint_text(
                case["before"], lang="auto", ruleset=ruleset, path=f"{case['id']}:before"
            )
            after_result = linter.lint_text(
                case["after"], lang="auto", ruleset=ruleset, path=f"{case['id']}:after"
            )
            for label, result in (("before", before_result), ("after", after_result)):
                if result.language != expected_language:
                    raise ValueError(
                        f"case '{case['id']}' {label} detected as '{result.language}', "
                        f"expected '{expected_language}'"
                    )
            report_cases.append(
                {
                    "id": case["id"],
                    "language": expected_language,
                    "before": _side_payload(before_result),
                    "after": _side_payload(after_result),
                    "before_rule_ids": [finding.rule for finding in before_result.findings],
                    "after_rule_ids": [finding.rule for finding in after_result.findings],
                }
            )

    languages: dict[str, Any] = {}
    for language, _ in LANGUAGE_FILES:
        subset = [case for case in report_cases if case["language"] == language]
        before = _aggregate(subset, "before")
        after = _aggregate(subset, "after")
        reduction = None
        if before["flags_per_1000_units"] > 0:
            reduction = round(
                (before["flags_per_1000_units"] - after["flags_per_1000_units"])
                / before["flags_per_1000_units"]
                * 100.0,
                1,
            )
        languages[language] = {
            "cases": len(subset),
            "before": before,
            "after": after,
            "flag_rate_reduction_percent": reduction,
        }

    return {
        "tool": TOOL_NAME,
        "version": TOOL_VERSION,
        "evaluated_on": date.today().isoformat(),
        "method": (
            "Heuristic linter counts on paired illustrative Before/After texts. "
            "Not an AI-detector score, not a controlled human evaluation, and not "
            "a measure of writing quality."
        ),
        "skill": skill_path.name,
        "rules_version": ruleset.version,
        "rules_updated": ruleset.updated,
        "languages": languages,
        "cases": report_cases,
    }


def _render_markdown(report: dict[str, Any]) -> str:
    lines = [
        "# Paired-Example Style Lint Report",
        "",
        f"Generated by `tools/evaluate_examples.py` on {report['evaluated_on']} with rule set "
        f"{report['rules_version']} (updated {report['rules_updated']}).",
        "",
        "> " + report["method"],
        "",
    ]
    for language, aggregate in report["languages"].items():
        lines.append(
            f"## {language}: {aggregate['cases']} cases "
            f"({aggregate['before']['error_plus_warning']} to "
            f"{aggregate['after']['error_plus_warning']} error-plus-warning findings)"
        )
        lines.append("")
        lines.append(
            "| Case | Before E/W/I | After E/W/I | Before flags/1000 | After flags/1000 | "
            "Before CV | After CV | Before long-sentence ratio | After long-sentence ratio |"
        )
        lines.append("| --- | --- | --- | --- | --- | --- | --- | --- | --- |")
        for case in report["cases"]:
            if case["language"] != language:
                continue
            before = case["before"]
            after = case["after"]
            units_before = before["units"]
            units_after = after["units"]
            flags_before = before["summary"]["errors"] + before["summary"]["warnings"]
            flags_after = after["summary"]["errors"] + after["summary"]["warnings"]
            rate_before = flags_before / units_before * 1000.0 if units_before else 0.0
            rate_after = flags_after / units_after * 1000.0 if units_after else 0.0
            lines.append(
                "| {case_id} | {be}/{bw}/{bi} | {ae}/{aw}/{ai} | {rb:.1f} | {ra:.1f} | "
                "{bcv:.2f} | {acv:.2f} | {blr:.2f} | {alr:.2f} |".format(
                    case_id=case["id"],
                    be=before["summary"]["errors"],
                    bw=before["summary"]["warnings"],
                    bi=before["summary"]["infos"],
                    ae=after["summary"]["errors"],
                    aw=after["summary"]["warnings"],
                    ai=after["summary"]["infos"],
                    rb=rate_before,
                    ra=rate_after,
                    bcv=before["metrics"]["sentence_length_cv"],
                    acv=after["metrics"]["sentence_length_cv"],
                    blr=before["metrics"]["long_sentence_ratio"],
                    alr=after["metrics"]["long_sentence_ratio"],
                )
            )
        before = aggregate["before"]
        after = aggregate["after"]
        lines.append("")
        lines.append(
            f"Aggregate: error-plus-warning rate falls from {before['flags_per_1000_units']:.2f} "
            f"to {after['flags_per_1000_units']:.2f} per 1000 units "
            f"({aggregate['flag_rate_reduction_percent']}% reduction); "
            f"total findings {before['total_findings']} to {after['total_findings']}; "
            f"mean sentence-length CV {before['mean_sentence_length_cv']:.2f} to "
            f"{after['mean_sentence_length_cv']:.2f}."
        )
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def _render_text(report: dict[str, Any]) -> str:
    lines = [
        f"Paired-example lint report ({report['evaluated_on']}, rules {report['rules_version']})",
        "Heuristic linter counts only; not an AI-detector score or a quality benchmark.",
        "",
    ]
    for language, aggregate in report["languages"].items():
        before = aggregate["before"]
        after = aggregate["after"]
        lines.append(f"[{language}] cases={aggregate['cases']}")
        lines.append(
            f"  before: errors={before['errors']} warnings={before['warnings']} "
            f"infos={before['infos']} flags_per_1000={before['flags_per_1000_units']:.2f}"
        )
        lines.append(
            f"  after:  errors={after['errors']} warnings={after['warnings']} "
            f"infos={after['infos']} flags_per_1000={after['flags_per_1000_units']:.2f}"
        )
        lines.append(
            f"  reduction in error-plus-warning rate: {aggregate['flag_rate_reduction_percent']}%"
        )
        for case in report["cases"]:
            if case["language"] != language:
                continue
            before = case["before"]
            after = case["after"]
            flags_before = before["summary"]["errors"] + before["summary"]["warnings"]
            flags_after = after["summary"]["errors"] + after["summary"]["warnings"]
            lines.append(
                f"  {case['id']}: before {flags_before} flag(s), "
                f"after {flags_after} flag(s), "
                f"after info {after['summary']['infos']}"
            )
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="evaluate_examples.py",
        description=(
            "Run the bundled linter on every paired Before/After example and report "
            "aggregate counts. Exits 1 if any After text has an error or warning finding."
        ),
    )
    parser.add_argument(
        "--skill-dir",
        default=str(DEFAULT_SKILL_DIR),
        metavar="DIR",
        help="Path to the skill folder (default: civil-engineering-humanizer).",
    )
    parser.add_argument(
        "--format",
        choices=("text", "markdown", "json"),
        default="text",
        help="Output format (default: text).",
    )
    parser.add_argument("--out", metavar="FILE", help="Also write the rendered report to FILE.")
    parser.add_argument("--quiet", action="store_true", help="Suppress stdout when --out is used.")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8")

    args = build_parser().parse_args(argv)
    try:
        report = evaluate_examples(Path(args.skill_dir))
    except (OSError, ValueError) as exc:
        print(f"evaluate_examples: error: {exc}", file=sys.stderr)
        return 2

    if args.format == "json":
        rendered = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    elif args.format == "markdown":
        rendered = _render_markdown(report)
    else:
        rendered = _render_text(report)

    if args.out:
        out_path = Path(args.out)
        try:
            out_path.parent.mkdir(parents=True, exist_ok=True)
            out_path.write_text(rendered, encoding="utf-8")
        except OSError as exc:
            print(f"evaluate_examples: error: cannot write '{out_path}': {exc}", file=sys.stderr)
            return 2
    if not (args.quiet and args.out):
        sys.stdout.write(rendered)

    failing = [
        case["id"]
        for case in report["cases"]
        if case["after"]["summary"]["errors"] + case["after"]["summary"]["warnings"] > 0
    ]
    if failing:
        print(
            "evaluate_examples: After examples still have error or warning findings: "
            + ", ".join(failing),
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
