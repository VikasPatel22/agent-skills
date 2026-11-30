"""CLI helper tool for terminal visual demonstrations and diff rendering, powered by tuiharness."""

import argparse
import sys
from pathlib import Path

try:
    from tuiharness import TUIHarness
except ImportError:
    print("Error: tuiharness is required. Install with: pip install tuiharness", file=sys.stderr)
    sys.exit(1)


def main():
    parser = argparse.ArgumentParser(description="TUIHarness Cockpit CLI")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # Diff command
    diff_p = subparsers.add_parser("diff", help="Render surgical terminal diff")
    diff_p.add_argument("file_a", help="Path to original file")
    diff_p.add_argument("file_b", help="Path to modified file")
    diff_p.add_argument("--side-by-side", action="store_true", help="Render side-by-side instead of unified")
    diff_p.add_argument("--theme", default="cyberpunk", help="Theme name")

    # Math command
    math_p = subparsers.add_parser("math", help="Render LaTeX math formula to terminal Unicode")
    math_p.add_argument("formula", help="LaTeX formula string")

    args = parser.parse_args()
    tui = TUIHarness(theme=getattr(args, "theme", "cyberpunk"))

    if args.command == "diff":
        path_a = Path(args.file_a)
        path_b = Path(args.file_b)
        if not path_a.exists() or not path_b.exists():
            print(f"Error: One or both files not found: {args.file_a}, {args.file_b}", file=sys.stderr)
            sys.exit(1)
        text_a = path_a.read_text(encoding="utf-8", errors="ignore")
        text_b = path_b.read_text(encoding="utf-8", errors="ignore")
        out = tui.diff(args.file_a, text_a, text_b, side_by_side=args.side_by_side)
        print(out)

    elif args.command == "math":
        tui.print_math(args.formula)


if __name__ == "__main__":
    main()
