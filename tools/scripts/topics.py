#!/usr/bin/env python3
"""ICPC topic taxonomy + problem classification helper.

Usage:
  python topics.py list                      # show canonical topic tags
  python topics.py classify "problem text"   # suggest tags via keyword scoring
  python topics.py tally FILE.md             # tally tags across an analysis file
"""
import argparse
import json
import sys

# tag -> keyword cues (lowercase substring match on problem statement/analysis)
TOPICS = {
    "greedy": ["sort the", "greedy", "optimal order", "exchange argument"],
    "sorting": ["sort", "ordering", "non-decreasing"],
    "binary_search": ["binary search", "minimum possible", "maximize the minimum", "answer space", "monotonic"],
    "dp": ["dynamic programming", "dp", "subproblem", "recurrence", "count ways", "number of ways"],
    "graphs_traversal": ["graph", "connected", "bfs", "dfs", "shortest path", "components"],
    "shortest_paths": ["dijkstra", "shortest path", "bellman", "floyd"],
    "trees": ["tree", "rooted", "lca", "subtree", "parent"],
    "dsu": ["union", "disjoint set", "merge sets"],
    "mst": ["minimum spanning", "spanning tree cost"],
    "flow_matching": ["flow", "matching", "bipartite", "augmenting"],
    "number_theory": ["prime", "gcd", "divisor", "modular", "modulo", "factorial"],
    "combinatorics": ["count the number", "combinat", "permutations", "binomial"],
    "data_structures": ["segment tree", "fenwick", "binary indexed", "balanced", "priority queue", "multiset"],
    "strings": ["string", "substring", "palindrome", "prefix", "suffix", "kmp", "suffix array"],
    "geometry": ["points", "polygon", "convex hull", "angle", "circle", "distance between"],
    "math": ["formula", "prove that", "sequence", "sum of"],
    "bitmask": ["bitmask", "subset of", "mask", "bitwise"],
    "game_theory": ["game", "player", "winning", "nim"],
    "constructive": ["construct", "output any", "build a"],
    "ad_hoc_observation": ["observe", "notice that", "it can be shown", "small cases"],
    "implementation": ["simulate", "simulation", "process the operations"],
    "two_pointers_sliding_window": ["window", "subarray", "subsequence contiguous", "two pointers"],
    "hashing": ["hash", "map the values", "distinct pairs"],
    "brute_force_meet_in_middle": ["meet in the middle", "enumerate all subsets", "brute force"],
}


def classify(text: str, min_score: int = 1) -> dict:
    t = text.lower()
    return {tag: sum(1 for cue in cues if cue in t)
            for tag, cues in TOPICS.items()}
    # (kept simple; caller filters)


def main() -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)

    ap_list = sub.add_parser("list")

    ap_cl = sub.add_parser("classify")
    ap_cl.add_argument("textfile", nargs="?")
    ap_cl.add_argument("--stdin", action="store_true")

    ap_tally = sub.add_parser("tally")
    ap_tally.add_argument("file")

    args = ap.parse_args()

    if args.cmd == "list":
        for tag in TOPICS:
            print(tag)

    elif args.cmd == "classify":
        if args.stdin:
            text = sys.stdin.read()
        else:
            text = open(args.textfile, encoding="utf-8", errors="ignore").read()
        t = text.lower()
        scores = {}
        for tag, cues in TOPICS.items():
            s = sum(t.count(cue) for cue in cues)
            if s >= 1:
                scores[tag] = s
        print(json.dumps(dict(sorted(scores.items(), key=lambda x: -x[1])), indent=2))

    elif args.cmd == "tally":
        text = open(args.file, encoding="utf-8", errors="ignore").read()
        t = text.lower()
        total = {}
        for tag, cues in TOPICS.items():
            c = sum(t.count(cue) for cue in cues)
            if c:
                total[tag] = c
        for tag, c in sorted(total.items(), key=lambda x: -x[1]):
            print(f"{tag:32s} {c}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
