#!/usr/bin/env python3
"""Build a deterministic zip archive of the civil-engineering-humanizer skill.

The archive contains a single top-level folder named after the skill, uses
fixed timestamps and permissions, sorts entries, and excludes caches and
editor or OS artifacts. Exits 0 on success, 1 when required files are missing
or packaging fails, and 2 on usage errors.
"""

from __future__ import annotations

import argparse
import hashlib
import sys
import zipfile
from dataclasses import dataclass
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_SKILL_DIR = REPO_ROOT / "civil-engineering-humanizer"
DEFAULT_OUT_PATH = REPO_ROOT / "dist" / "civil-engineering-humanizer.zip"

REQUIRED_FILES = (
    "SKILL.md",
    "references/style_rules.json",
    "scripts/style_lint.py",
)
EXCLUDED_DIR_NAMES = {
    "__pycache__",
    ".git",
    ".hg",
    ".svn",
    ".pytest_cache",
    ".mypy_cache",
    ".ruff_cache",
    ".idea",
    ".vscode",
    ".venv",
    "venv",
    "node_modules",
    "dist",
    "build",
}
EXCLUDED_FILE_NAMES = {".ds_store", "thumbs.db", "desktop.ini"}
EXCLUDED_SUFFIXES = {".pyc", ".pyo", ".pyd"}
FIXED_ZIP_DATE = (2020, 1, 1, 0, 0, 0)
FIXED_FILE_MODE = 0o100644


@dataclass
class PackageResult:
    skill: str
    out_path: Path
    files: int
    uncompressed_bytes: int
    archive_bytes: int
    archive_sha256: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "skill": self.skill,
            "out": str(self.out_path),
            "files": self.files,
            "uncompressed_bytes": self.uncompressed_bytes,
            "archive_bytes": self.archive_bytes,
            "archive_sha256": self.archive_sha256,
        }


def _is_excluded_file(path: Path) -> bool:
    name = path.name.lower()
    if name in EXCLUDED_FILE_NAMES:
        return True
    if path.suffix.lower() in EXCLUDED_SUFFIXES:
        return True
    if name.startswith("._") or name.startswith(".~"):
        return True
    return False


def collect_files(skill_dir: Path) -> list[Path]:
    """Return sorted files to package, applying exclusion rules."""
    collected: list[Path] = []
    for path in skill_dir.rglob("*"):
        if not path.is_file():
            continue
        relative = path.relative_to(skill_dir)
        if any(part in EXCLUDED_DIR_NAMES for part in relative.parts[:-1]):
            continue
        if _is_excluded_file(path):
            continue
        collected.append(path)
    collected.sort(key=lambda item: item.relative_to(skill_dir).as_posix())
    return collected


def package_skill(
    skill_dir: Path | str = DEFAULT_SKILL_DIR,
    out_path: Path | str = DEFAULT_OUT_PATH,
) -> PackageResult:
    skill_dir = Path(skill_dir).resolve()
    out_path = Path(out_path).resolve()
    if not skill_dir.is_dir():
        raise FileNotFoundError(f"skill directory not found: {skill_dir}")

    missing = [name for name in REQUIRED_FILES if not (skill_dir / name).is_file()]
    if missing:
        raise FileNotFoundError("missing required skill files: " + ", ".join(missing))

    files = collect_files(skill_dir)
    if not files:
        raise FileNotFoundError(f"no files to package in {skill_dir}")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    top_folder = skill_dir.name

    uncompressed_bytes = 0
    with zipfile.ZipFile(out_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in files:
            relative = path.relative_to(skill_dir).as_posix()
            data = path.read_bytes()
            uncompressed_bytes += len(data)
            info = zipfile.ZipInfo(f"{top_folder}/{relative}", date_time=FIXED_ZIP_DATE)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.create_system = 3
            info.external_attr = FIXED_FILE_MODE << 16
            archive.writestr(info, data, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)

    blob = out_path.read_bytes()
    return PackageResult(
        skill=top_folder,
        out_path=out_path,
        files=len(files),
        uncompressed_bytes=uncompressed_bytes,
        archive_bytes=len(blob),
        archive_sha256=hashlib.sha256(blob).hexdigest(),
    )


def _render_result(result: PackageResult, quiet: bool = False) -> str:
    if quiet:
        return f"Packaged {result.skill}: {result.files} files -> {result.out_path}"
    size_kb = result.archive_bytes / 1024
    raw_kb = result.uncompressed_bytes / 1024
    return (
        f"Packaged {result.skill}\n"
        f"  files: {result.files}\n"
        f"  uncompressed: {result.uncompressed_bytes} bytes ({raw_kb:.1f} KiB)\n"
        f"  archive: {result.archive_bytes} bytes ({size_kb:.1f} KiB)\n"
        f"  sha256: {result.archive_sha256}\n"
        f"  output: {result.out_path}"
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Package the civil-engineering-humanizer skill as a zip archive.")
    parser.add_argument(
        "--skill-dir",
        default=str(DEFAULT_SKILL_DIR),
        help="skill directory to package (default: civil-engineering-humanizer)",
    )
    parser.add_argument(
        "--out",
        default=str(DEFAULT_OUT_PATH),
        help="output zip path (default: dist/civil-engineering-humanizer.zip)",
    )
    parser.add_argument("--quiet", action="store_true", help="print a one-line summary")
    args = parser.parse_args(argv)

    try:
        result = package_skill(args.skill_dir, args.out)
    except (FileNotFoundError, OSError, zipfile.BadZipFile) as exc:
        print(f"Packaging failed: {exc}", file=sys.stderr)
        return 1
    print(_render_result(result, quiet=args.quiet))
    return 0


if __name__ == "__main__":
    sys.exit(main())
