"""CLI Verification tool for auditing text against sources, powered by groundanchor."""

import argparse
import sys
from pathlib import Path

# Add D:\groundanchor to sys.path if not globally installed
sys.path.insert(0, r"D:\groundanchor")

try:
    import groundanchor
    from groundanchor.verifier import Verifier
except ImportError:
    print("Error: groundanchor is required. Install with: pip install groundanchor", file=sys.stderr)
    sys.exit(1)


def load_content(path_or_text: str) -> str:
    p = Path(path_or_text)
    if p.is_file():
        return p.read_text(encoding="utf-8", errors="ignore")
    return path_or_text


def verify_text(context: str, response: str, threshold: float = 0.75, sanitize: bool = False) -> int:
    verifier = Verifier(grounding_threshold=threshold)
    report = verifier.verify(sources=context, response=response)

    print("\n" + "=" * 60)
    print("groundanchor Verification Report")
    print("=" * 60)
    print(f"Is Grounded:       {report.is_grounded}")
    print(f"Grounding Score:   {report.grounding_score:.2f} (Threshold: {threshold:.2f})")
    print(f"Risk Level:        {report.risk_level.value}")
    print(f"Latency:           {report.latency_ms:.2f} ms")
    print("-" * 60)

    if report.contradictions:
        print("CONTRADICTIONS DETECTED:")
        for c in report.contradictions:
            print(f"  ✖ [{c.type.value}] {c.message}")
        print("-" * 60)

    if sanitize:
        sanitized = report.sanitized_response()
        print("SANITIZED OUTPUT:")
        print(sanitized)
        print("-" * 60)

    return 0 if report.is_grounded else 1


def main():
    parser = argparse.ArgumentParser(description="Audit factual grounding of LLM response.")
    parser.add_argument("--context", "-c", required=True, help="Path to context document or raw string")
    parser.add_argument("--response", "-r", required=True, help="Path to response document or raw string")
    parser.add_argument("--threshold", "-t", type=float, default=0.75, help="Grounding threshold (0.0 - 1.0)")
    parser.add_argument("--sanitize", "-s", action="store_true", help="Print sanitized response")
    args = parser.parse_args()

    ctx = load_content(args.context)
    resp = load_content(args.response)
    sys.exit(verify_text(ctx, resp, args.threshold, args.sanitize))


if __name__ == "__main__":
    main()
