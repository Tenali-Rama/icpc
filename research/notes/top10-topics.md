# Note: What topics it takes to reach Top-10

*Added 2026-12-23 · source: `research/data/problems.csv` (42 problems with real accept data, banded by solve rate)*

## Framing

- **Top-10 = top-50 + 2 solves.** Median solve count: top-10 = 8 of 11–12, top-50 = 6 (pooled over 11 onsite editions, 1,829 teams).
- The 2 extra problems live in the **"cliff" band**: solved by only **4–15% of the field** (in the per-problem accept matrices: Kanpur-2025 cliff = 10, 4, 3, 2, 0 accepts out of 101 teams).
- Banded analysis of the 42 problems with published accept data:

| Band | Definition | # problems |
|---|---|---|
| easy | ≥40% of field solves (top-50 band) | 7 |
| medium | 15–40% (rank-50 → top-30 swing) | 14 |
| **cliff** | **4–15% — the top-10 extra problems** | **7** |
| hard | <4% (nobody) | 14 |

## Topic matrix by band (problem counts)

| Topic | easy | medium | **cliff (top-10 extras)** | hard |
|---|---|---|---|---|
| math / ad-hoc | 5 | 6 | **4** | 8 |
| graphs & traversal | 1 | 4 | **4** | 3 |
| shortest paths | – | – | **2** | – |
| number theory | 2 | 2 | **2** | 5 |
| game theory (constructive) | 3 | 2 | **2** | 4 |
| geometry | – | 3 | **2** | 4 |
| strings | 1 | 4 | 1 | 2 |
| trees | – | 3 | 1 | 2 |
| constructive | – | 2 | 1 | 1 |
| sorting | – | – | 1 | 3 |
| binary search | 1 | – | 1 | 1 |
| dp | 1 | 1 | – | – |

## Findings

1. **Nothing new — same topics, one level deeper.** The cliff is not a different syllabus:
   - **Graphs + shortest paths = 6 of 7 cliff problems.** The biggest jump. Easy-band graphs are plain BFS/DFS; cliff graphs are **Dijkstra with state** (distance mod k, layered states), tree tricks, and modeling problems *as* graphs. Highest-value top-10 upgrade.
   - **Math (4/7 cliff)** — constructive/ad-hoc math again, but "output any valid" comfort must become "construct optimally."
   - **Number theory (2/7)** — modular inverse, nCr under harder constraints.
2. **Geometry sneaks in above the line.** Absent from the easy band, but 2 cliff + 3 medium problems touch it — coordinate/basics level, not theorem-craft. A light 1-day pass (vectors, cross products, basic sweeping) has some top-10 ROI that was previously classified as "skip."
3. **DP stays irrelevant.** Zero cliff problems tagged DP.
4. **Strings are a medium-band skill, not a cliff skill** (4 medium vs 1 cliff) — rank-30–50 insurance, not the differentiator.

## Rank-target syllabus summary

| Target | Syllabus |
|---|---|
| **Top-50** (primary goal) | 7 buckets at *easy-band* difficulty: ad-hoc math, basic graphs, sieve/nCr, greedy/sorting, prefix sums, basic strings |
| **Top-10** (bonus) | same 7 buckets at *cliff difficulty* + **Dijkstra-with-state + tree modeling** + basic geometry |

## Plan mapping

- Day 7 (Dijkstra/state-space) and a geometry add-on are the top-10 modules.
- With 14 days and a beginner team, they stay *after* the top-50 core is solid. Top-10 is what happens if the mocks show the 5–6-solve level is locked by ~27–28 Dec.

## Caveat

Bands come from 42 problems with published accept data; tags are keyword-classified with some
secondary-tag noise (e.g. geometry partly fires on statements that merely mention
points/coordinates in their story). Direction of the finding is robust: **the cliff is graph +
math depth, not exotic new topics.**

Full context: `research/analysis/cutoffs.md`, `research/analysis/analytics_report.md`, `research/analysis/strategy_and_plan.md`.
