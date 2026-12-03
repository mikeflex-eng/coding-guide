#!/usr/bin/env python3
"""Reject Chinese characters and common Chinese punctuation in working files."""

import argparse
from pathlib import Path
import re
import sys

# Include Han extensions, radicals, Bopomofo, and common Chinese punctuation.
FORBIDDEN = re.compile(
    r"[\u2e80-\u2fff\u3000-\u303f\u3100-\u312f\u31a0-\u31bf"
    r"\u31c0-\u31ef\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff"
    r"\ufe10-\ufe1f\ufe30-\ufe4f\uff01-\uff60\uffe0-\uffe6"
    r"\U00020000-\U0002ffff\U00030000-\U000323af]"
)
EXCLUDED_DIRS = {".git", "__pycache__"}


def check_tree(root: Path) -> list[str]:
    violations = []
    for path in sorted(root.rglob("*")):
        relative = path.relative_to(root)
        if any(part in EXCLUDED_DIRS for part in relative.parts):
            continue
        # Escape names so diagnostics do not echo prohibited characters.
        label = str(relative).encode("ascii", "backslashreplace").decode("ascii")
        if FORBIDDEN.search(path.name):
            violations.append(f"{label}: prohibited characters in filename")
        if path.is_symlink():
            violations.append(f"{label}: symlink content requires manual review")
            continue
        if not path.is_file():
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            violations.append(f"{label}: non-UTF-8 content requires manual review")
            continue
        for number, line in enumerate(content.splitlines(), 1):
            if FORBIDDEN.search(line):
                violations.append(f"{label}:{number}: prohibited characters in content")
    return violations


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    root = args.root.resolve()
    if not root.is_dir():
        parser.error("root must be an existing directory")
    violations = check_tree(root)
    if violations:
        print("Language check failed:", file=sys.stderr)
        print("\n".join(violations), file=sys.stderr)
        return 1
    print("Language check passed: no prohibited characters in working files.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
