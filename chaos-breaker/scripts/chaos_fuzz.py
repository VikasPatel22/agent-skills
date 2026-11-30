#!/usr/bin/env python3
"""
chaos_fuzz.py — Production-grade automated adversarial mutational fuzzer for Python modules.

Attacks target Python functions with extreme boundary payloads, nulls, type inversions,
path traversal probes, and oversized payloads. Emits forensic breakage reports.
Zero external dependencies (Python standard library only).
"""

from __future__ import annotations
import sys
import os
import inspect
import importlib.util
import argparse
import traceback
import math
from pathlib import Path
from typing import Any, Dict, List, Tuple, Callable

# Comprehensive battery of adversarial payloads
FUZZ_PAYLOADS: List[Tuple[str, Any]] = [
    # Null & Void
    ("null_none", None),
    # Empty & Whitespace
    ("empty_string", ""),
    ("whitespace_string", "   \t\n  "),
    ("empty_list", []),
    ("empty_dict", {}),
    ("empty_set", set()),
    # Numerical Boundaries
    ("zero_int", 0),
    ("zero_float", 0.0),
    ("negative_one", -1),
    ("large_negative", -2147483648),
    ("large_positive", 9223372036854775807),
    ("float_nan", float("nan")),
    ("float_inf", float("inf")),
    ("float_neg_inf", float("-inf")),
    ("tiny_float", 1e-15),
    # String Injections & Multibyte
    ("unicode_emojis", "🔥🚀🤖💯"),
    ("zalgo_unicode", "T̷e̵s̶t̶"),
    ("null_byte", "safe.txt\x00.exe"),
    ("path_traversal_unix", "../../../../etc/passwd"),
    ("path_traversal_win", "..\\..\\..\\Windows\\System32\\cmd.exe"),
    ("sql_injection", "' OR '1'='1' --"),
    ("format_string", "%s%s%s%s%s%n"),
    ("oversized_100kb", "X" * 102400),
    # Type Inversions
    ("boolean_true", True),
    ("boolean_false", False),
    ("raw_bytes", b"\x00\xff\xfe\xfd"),
]


class ChaosFuzzer:
    """Automated adversarial stress-tester for Python functions."""

    def __init__(self, target_file: Path, verbose: bool = False):
        self.target_file = target_file.resolve()
        self.verbose = verbose
        self.module = self._load_module(self.target_file)

    def _load_module(self, path: Path):
        module_name = path.stem
        spec = importlib.util.spec_from_file_location(module_name, str(path))
        if spec is None or spec.loader is None:
            raise RuntimeError(f"Could not load module from {path}")
        mod = importlib.util.module_from_spec(spec)
        sys.path.insert(0, str(path.parent))
        try:
            spec.loader.exec_module(mod)
        finally:
            if str(path.parent) in sys.path:
                sys.path.remove(str(path.parent))
        return mod

    def discover_functions(self) -> Dict[str, Callable]:
        funcs = {}
        for name, obj in inspect.getmembers(self.module, inspect.isfunction):
            # Only test functions defined directly in the target module
            if obj.__module__ == self.module.__name__ and not name.startswith("_"):
                funcs[name] = obj
        return funcs

    def attack_function(self, func: Callable) -> List[Dict[str, Any]]:
        findings = []
        sig = inspect.signature(func)
        param_names = list(sig.parameters.keys())

        if not param_names:
            return findings

        # Test single-parameter mutation attacks
        for label, payload in FUZZ_PAYLOADS:
            args = {}
            for param in param_names:
                args[param] = payload

            try:
                func(**args)
            except (ValueError, TypeError) as expected_err:
                # If code cleanly raises ValueError or TypeError with message, it's safe
                if self.verbose:
                    print(f"  [SAFE GUARD] {func.__name__} handled '{label}': {expected_err}")
            except (AssertionError, IndexError, KeyError, AttributeError, ZeroDivisionError, OverflowError) as uncaught:
                tb = traceback.format_exc()
                severity = "HIGH"
                if isinstance(uncaught, (ZeroDivisionError, OverflowError)):
                    severity = "CRITICAL"
                findings.append({
                    "function": func.__name__,
                    "vector": label,
                    "payload_repr": repr(payload)[:60],
                    "exception": type(uncaught).__name__,
                    "error_message": str(uncaught),
                    "severity": severity,
                    "traceback": tb,
                })
            except Exception as e:
                # Catch-all unexpected crashes
                tb = traceback.format_exc()
                findings.append({
                    "function": func.__name__,
                    "vector": label,
                    "payload_repr": repr(payload)[:60],
                    "exception": type(e).__name__,
                    "error_message": str(e),
                    "severity": "CRITICAL",
                    "traceback": tb,
                })

        return findings

    def run(self, target_function: str = None) -> List[Dict[str, Any]]:
        all_funcs = self.discover_functions()
        if target_function:
            if target_function not in all_funcs:
                raise ValueError(f"Function '{target_function}' not found in {self.target_file.name}. Available: {list(all_funcs.keys())}")
            funcs_to_test = {target_function: all_funcs[target_function]}
        else:
            funcs_to_test = all_funcs

        total_findings = []
        for name, fn in funcs_to_test.items():
            results = self.attack_function(fn)
            total_findings.extend(results)

        return total_findings


def render_markdown_report(findings: List[Dict[str, Any]], target: Path) -> str:
    lines = [
        f"# 🚨 Chaos Breaker: Adversarial Forensic Report",
        f"**Target Module**: `{target.name}`",
        f"**Total Vulnerabilities / Crashes Found**: `{len(findings)}`\n",
    ]

    if not findings:
        lines.append("### ✅ PASSED: 100% Resilient to Adversarial Fuzz Battery!")
        lines.append("All tested functions handled nulls, boundaries, unicode, and type inversions safely.\n")
        return "\n".join(lines)

    lines.append("| Severity | Function | Attack Vector | Exception | Root Cause |")
    lines.append("| :--- | :--- | :--- | :--- | :--- |")

    for f in findings:
        sev_badge = f"**{f['severity']}**"
        msg = f['error_message'].replace("\n", " ")[:50] or "Unhandled crash"
        lines.append(f"| {sev_badge} | `{f['function']}` | `{f['vector']}` | `{f['exception']}` | {msg} |")

    lines.append("\n### Detailed Forensic Breakage Tracebacks\n")

    for i, f in enumerate(findings, 1):
        lines.append(f"#### Finding #{i}: `{f['function']}` broken by `{f['vector']}` ({f['severity']})")
        lines.append(f"- **Reproduction Payload**: `{f['payload_repr']}`")
        lines.append(f"- **Observed Error**: `{f['exception']}: {f['error_message']}`")
        lines.append("```text")
        lines.append(f.get("traceback", "").strip())
        lines.append("```\n")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        prog="chaos_fuzz",
        description="Production Adversarial Stress-Tester and Boundary Fuzzer for AI Agents",
    )
    parser.add_argument("--target", "-t", type=str, required=True, help="Path to Python file to attack")
    parser.add_argument("--function", "-f", type=str, default=None, help="Specific function to attack")
    parser.add_argument("--report", "-r", action="store_true", help="Emit full Markdown forensic report")
    parser.add_argument("--verbose", "-v", action="store_true", help="Verbose attack output")

    args = parser.parse_args()
    target_path = Path(args.target).resolve()

    if not target_path.exists():
        print(f"[FAIL] Target file not found: {target_path}", file=sys.stderr)
        sys.exit(1)

    print(f"=== Running chaos-breaker on '{target_path.name}' ===")
    try:
        fuzzer = ChaosFuzzer(target_path, verbose=args.verbose)
        findings = fuzzer.run(target_function=args.function)
    except Exception as e:
        print(f"[ERROR] Failed during fuzzer execution: {e}", file=sys.stderr)
        sys.exit(1)

    if args.report:
        report = render_markdown_report(findings, target_path)
        print("\n" + report)
    else:
        if findings:
            print(f"\n[FAIL] Found {len(findings)} breakage vulnerabilities:")
            for f in findings:
                print(f"  • [{f['severity']}] {f['function']} crashed on '{f['vector']}': {f['exception']} ({f['error_message'][:60]})")
        else:
            print("\n[PASS] All functions survived the adversarial chaos battery!")

    sys.exit(1 if findings else 0)


if __name__ == "__main__":
    main()
