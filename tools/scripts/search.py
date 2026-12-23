#!/usr/bin/env python3
"""Web search via DuckDuckGo (no API key needed).

Usage:
  python search.py "query" [-n 10] [--json] [--fetch N]
    --fetch N   also fetch the markdown of the top N results
"""
import argparse
import json
import sys

from ddgs import DDGS


BACKENDS = ["auto", "brave", "google", "bing", "duckduckgo", "mullvad", "wikipedia"]


def search(query: str, n: int) -> list[dict]:
    last_err = None
    for attempt in range(2):
        for backend in BACKENDS:
            try:
                with DDGS() as dd:
                    results = list(dd.text(query, max_results=n, backend=backend))
                if results:
                    return results
            except Exception as e:
                last_err = e
                continue
    raise SystemExit(f"all search backends failed (last error: {last_err})")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("query")
    ap.add_argument("-n", type=int, default=10)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    results = search(args.query, args.n)

    if args.json:
        print(json.dumps(results, indent=2))
        return 0
    for i, r in enumerate(results, 1):
        print(f"{i}. {r.get('title','')}\n   {r.get('href','')}\n   {r.get('body','')[:200]}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
