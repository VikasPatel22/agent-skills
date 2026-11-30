"""Deterministic HTML/CSS linter for verifying human-crafted UI constraints."""

import argparse
import re
import sys
from pathlib import Path


def audit_markup(file_path: str) -> int:
    path = Path(file_path)
    if not path.is_file():
        print(f"Error: Target file not found: {file_path}", file=sys.stderr)
        return 1

    content = path.read_text(encoding="utf-8", errors="ignore")
    issues = []

    # 1. Flag classic generic gradient meshes
    if re.search(r"linear-gradient\(.*(#8b5cf6|#a855f7|#ec4899|#3b82f6).*(#8b5cf6|#a855f7|#ec4899|#3b82f6)\)", content, re.I):
        issues.append("Generic purple/cyan/pink gradient detected. Prefer neutral surfaces with a single purposeful accent.")

    # 2. Flag untinted pure black on white
    if re.search(r"color:\s*#000000|color:\s*#000\b", content, re.I) and re.search(r"background:\s*#ffffff|background:\s*#fff\b", content, re.I):
        issues.append("Pure black text on pure white background detected. Use tinted dark neutrals (e.g. #16232E).")

    # 3. Check for focus-visible
    if "<style" in content or ".css" in str(path):
        if ":focus-visible" not in content and "outline:" in content:
            issues.append("Custom outlines detected without explicit :focus-visible styling.")

    # 4. Check for reduced motion
    if "@keyframes" in content or "transition:" in content:
        if "prefers-reduced-motion" not in content:
            issues.append("Animation or transition defined without a prefers-reduced-motion media query.")

    # 5. Check for arbitrary bracket values in utility classes
    brackets = re.findall(r"\b(?:p|m|w|h|text)-\[[0-9]+px\]", content)
    if len(brackets) > 3:
        issues.append(f"Excessive arbitrary utility spacing ({len(brackets)} occurrences). Stick to strict design scale tokens.")

    print(f"\nAudit Report for: {path.name}")
    print("-" * 50)
    if not issues:
        print("PASS: Document complies with bespoke human-design standards.")
        return 0

    print(f"FAILED: Found {len(issues)} design rule violation(s):")
    for idx, issue in enumerate(issues, start=1):
        print(f"  [{idx}] {issue}")
    return 1


def main():
    parser = argparse.ArgumentParser(description="Audit frontend files against design rules.")
    parser.add_argument("file", help="Path to HTML or CSS file")
    args = parser.parse_args()
    sys.exit(audit_markup(args.file))


if __name__ == "__main__":
    main()
