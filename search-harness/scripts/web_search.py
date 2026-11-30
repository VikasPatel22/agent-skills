"""CLI tool for running subscription-free web searches and scraping, powered by searchharnes."""

import argparse
import json
import sys

try:
    from searchharnes import SearchHarnes
except ImportError:
    print("Error: searchharnes is required. Install with: pip install searchharnes", file=sys.stderr)
    sys.exit(1)


def main():
    parser = argparse.ArgumentParser(description="SearchHarnes Web & Scrape CLI")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # Search command
    search_p = subparsers.add_parser("search", help="Execute live web search")
    search_p.add_argument("query", help="Search query string")
    search_p.add_argument("--max", type=int, default=5, help="Max results (default: 5)")
    search_p.add_argument("--json", action="store_true", help="Output raw JSON")

    # Scrape command
    scrape_p = subparsers.add_parser("scrape", help="Scrape webpage to Markdown")
    scrape_p.add_argument("url", help="Target URL to scrape")
    scrape_p.add_argument("--budget", type=int, default=2000, help="Token budget clamp")

    # Audit command
    audit_p = subparsers.add_parser("audit", help="Audit candidate answer against live web")
    audit_p.add_argument("query", help="Search query to verify against")
    audit_p.add_argument("--answer", required=True, help="Candidate answer to audit")

    args = parser.parse_args()
    engine = SearchHarnes()

    if args.command == "search":
        results = engine.search(args.query, max_results=args.max)
        if args.json:
            print(json.dumps([r.to_dict() for r in results], indent=2))
        else:
            print(f"\n--- SearchHarnes: {len(results)} results for '{args.query}' ---")
            for i, r in enumerate(results, 1):
                print(f"[{i}] {r.title}")
                print(f"    URL: {r.url}")
                print(f"    Snippet: {r.snippet}")
                print(f"    Engine:  {r.source_engine}\n")

    elif args.command == "scrape":
        res = engine.scrape(args.url, token_budget=args.budget)
        print(f"\n# {res.title}")
        print(f"URL: {res.url} | Status: {res.status_code} | Tokens: ~{res.token_count}\n")
        print(res.markdown)

    elif args.command == "audit":
        audit = engine.grounded_search(args.query, args.answer)
        print(f"\n--- GroundAnchor Audit Report ---")
        print(f"Is Grounded:     {audit.is_grounded}")
        print(f"Grounding Score: {audit.grounding_score:.2f}")
        print(f"Confidence:      {audit.confidence:.2f}")
        print(f"Certified:       {audit.certified_answer}\n")


if __name__ == "__main__":
    main()
