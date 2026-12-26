"""Shared test helpers for the repository test-suite."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from types import ModuleType

sys.dont_write_bytecode = True

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "civil-engineering-humanizer"
TOOLS_DIR = ROOT / "tools"
LINTER_PATH = SKILL_DIR / "scripts" / "style_lint.py"
EVALUATOR_PATH = TOOLS_DIR / "evaluate_examples.py"
VALIDATOR_PATH = TOOLS_DIR / "validate_skill.py"
PACKAGER_PATH = TOOLS_DIR / "package_skill.py"


def load_module(path: Path, name: str) -> ModuleType:
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load module from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def rule_ids(result) -> set[str]:
    return {finding.rule for finding in result.findings}


def rule_map(result) -> dict[str, list]:
    grouped: dict[str, list] = {}
    for finding in result.findings:
        grouped.setdefault(finding.rule, []).append(finding)
    return grouped
