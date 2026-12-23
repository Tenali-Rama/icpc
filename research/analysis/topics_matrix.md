# Topic × Year Frequency Matrix — India Regionals (Amritapuri & Kanpur, 2019–2025)

Source of truth: `research/data/problems.csv` (121 problems, one row each, every row traceable to
a statement PDF / CodeChef statement page / editorial PDF — see `source` column).
Tags were produced by the keyword classifier in `tools/scripts/topics.py` run over each problem's
**actual statement or editorial text** (not hand guesses).

**Caveat (important):** the classifier over-fires on storytelling words — e.g. a statement that
mentions the word "game" in its story line gets a `game_theory` cue even if the intended solution
is greedy. Treat the matrix as *lower-bound signal*, and read it together with the per-problem
rows in `problems.csv`. Editions with statements only in PDFs (2022 slides) classify worse than
editions with full statements (2019/2020/2023/2024/2025).

## Amritapuri (primary topic = first tag assigned)

| Topic | 2019 | 2020 | 2022 | 2024 | 2025 | Total |
|---|---|---|---|---|---|---|
| math | 3 | 2 | 1 | 6 | 6 | 18 |
| graphs_traversal | 2 | 5 | 3 | – | 3 | 13 |
| strings | 2 | – | – | – | – | 2 |
| dp | – | 2 | – | – | – | 2 |
| greedy | – | 1 | – | – | – | 1 |
| combinatorics | – | 1 | – | – | – | 1 |
| trees | 1 | – | 2 | – | – | 3 |
| geometry | 1 | – | 1 | – | – | 2 |
| binary_search | 1 | – | 1 | – | – | 2 |
| sorting | – | – | 1 | – | 1 | 2 |
| number_theory | – | – | – | 2 | – | 2 |
| game_theory | – | – | – | 2 | 1 | 3 |
| unknown | 1 | – | 3 | 2 | – | 6 |
| **problems in set** | 11 | 11 | 13 | 12 | 11 | 58 |

## Kanpur

| Topic | 2019 | 2020 | 2022 | 2023 | 2024 | 2025 | Total |
|---|---|---|---|---|---|---|---|
| number_theory | 2 | 2 | 1 | 2 | 1 | 1 | 9 |
| graphs_traversal | 2 | 2 | 1 | – | 2 | 3 | 10 |
| math | 1 | 1 | 1 | 1 | 1 | 2 | 7 |
| sorting | 1 | 1 | – | 3 | 1 | – | 6 |
| geometry | 1 | 1 | – | 2 | – | – | 4 |
| strings | – | – | 1 | – | 6 | 2 | 9 |
| game_theory | – | 1 | 5 | – | – | 1 | 7 |
| dp | 1 | – | – | – | – | 1 | 2 |
| trees | – | 1 | 1 | – | – | – | 2 |
| greedy | – | 1 | 1 | – | – | – | 2 |
| combinatorics | 1 | – | – | – | 1 | 1 | 3 |
| binary_search | – | – | – | 1 | – | – | 1 |
| unknown | 2 | – | 1 | – | – | – | 3 |
| **problems in set** | 10 | 10 | 11 | 9 | 12 | 11 | 63 |

## All-tag counts (every tag a problem fired, not just the primary)

Across all 121 problems (any tag counts): math 70, game_theory 42, graphs_traversal 34,
strings 23, number_theory 21, trees 20, geometry 18, sorting 12, binary_search 9,
constructive 8, combinatorics 7, two_pointers_sliding_window 7, ad_hoc_observation 6,
dp 6, flow_matching 4, shortest_paths 4, greedy 4, data_structures 4, bitmask 3, mst 2.

## What this means for preparation

1. **`math`/number-theory-flavoured ad-hoc is the backbone** of India regionals — it is the
   primary tag in 18/58 Amritapuri and 7/63 Kanpur rows, and fires as a secondary tag on the
   majority of sets. These are usually *constructive math* or modular-arithmetic problems,
   not heavy theorem math.
2. **Graphs (traversal, trees, shortest paths) appear every year** in both regionals —
   at least 2–3 problems per set are graph-tree-flavoured.
3. **Strings spike in Kanpur 2024 (6/12 primary)** — string constructive/ad-hoc is a real
   Kanpur habit; do not skip basic string technique.
4. **"Game theory" mostly = constructive/ad-hoc games** (binary-string games, deletion games).
   Classic Nim/sprague-grundy is rare; *argument* games dominate.
5. Heavy **data structures (segment trees), flows, geometry beyond convex-hull basics** are
   rare at the easy/mid positions — low ROI for a beginner team.

Machine-readable version: `research/data/topics_matrix.csv` (region × year × topic → count).
