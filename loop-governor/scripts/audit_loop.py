"""CLI Trace auditor for agent loops, powered by loopcircuit."""

import argparse
import json
import sys
from pathlib import Path

# Add D:\loopcircuit to sys.path if not globally installed
sys.path.insert(0, r"D:\loopcircuit")

try:
    import loopcircuit
    from loopcircuit.circuit import CircuitBreaker
    from loopcircuit.types import CircuitState, ThrashType
except ImportError:
    print("Error: loopcircuit is required. Install with: pip install loopcircuit", file=sys.stderr)
    sys.exit(1)


def audit_trace(file_path: str, max_steps: int = 30, repetition_threshold: int = 3) -> int:
    path = Path(file_path)
    if not path.is_file():
        print(f"Error: Trace file not found: {file_path}", file=sys.stderr)
        return 1

    breaker = CircuitBreaker(
        max_steps=max_steps,
        repetition_threshold=repetition_threshold,
        on_trip="intervene"
    )

    violations = []
    line_count = 0

    with path.open(encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            line_count += 1
            try:
                data = json.loads(line)
            except json.JSONDecodeError:
                continue

            tool = data.get("tool") or data.get("tool_name") or data.get("action") or "unknown"
            args = data.get("args") or data.get("arguments") or {}
            cost = float(data.get("cost_usd") or 0.0)
            error = data.get("error")

            intervention = breaker.record(tool, args, cost_usd=cost, error=error)
            if intervention.thrash_type != ThrashType.NONE:
                violations.append({
                    "step": line_count,
                    "tool": tool,
                    "thrash_type": intervention.thrash_type.value,
                    "prompt": intervention.recovery_prompt
                })

    print("\n" + "=" * 60)
    print(f"loopcircuit Trace Audit: {path.name}")
    print("=" * 60)
    print(f"Total Steps Replayed:  {line_count}")
    print(f"Violations Caught:     {len(violations)}")
    print(f"Final Circuit State:   {breaker.state.value}")
    print("-" * 60)

    if not violations:
        print("PASS: Trace is clean. No infinite loops or thrashing detected.")
        return 0

    print("WARNING: Thrashing events detected during replay:")
    for v in violations:
        print(f"  • Step {v['step']} [{v['tool']}]: {v['thrash_type']}")
    return 1


def main():
    parser = argparse.ArgumentParser(description="Audit agent execution trace for loops.")
    parser.add_argument("trace_file", help="Path to JSONL execution trace")
    parser.add_argument("--steps", type=int, default=30, help="Max step limit")
    parser.add_argument("--repetition", type=int, default=3, help="Repetition threshold")
    args = parser.parse_args()

    sys.exit(audit_trace(args.trace_file, args.steps, args.repetition))


if __name__ == "__main__":
    main()
