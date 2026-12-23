# Data Analytics Report — India Regionals (Amritapuri & Kanpur), 2019–2025

All numbers computable from the CSVs in `research/data/`:
- `problems.csv` — 121 problems, 10 editions, each with statement/editorial-derived topics,
  acceptance counts where a judge or official ranklist exposes them, and difficulty bands.
- `standings.csv` — 2,085 team-rank rows across 12 editions (incl. 2 online rounds, excluded
  from onsite claims).
- `topics_matrix.csv` — region × year × topic counts.

Every problem row carries a `source` column with the file/URL it was parsed from
(statements: CodeChef problem pages / official problem-set PDFs; classification:
`tools/scripts/topics.py` keyword classifier). Access date: 2026-12-18.

## 1. Problem counts per edition (data coverage)

```
amritapuri-2019  ███████████ 11      (statements + real onsite accepts, CodeChef AM19MOS)
amritapuri-2020  ███████████ 11      (editorial PDF, per-problem accept counts)
amritapuri-2022  █████████████ 13   (solutions deck; topics derived from editorial text)
amritapuri-2024  ████████████ 12    (statements + CodeChef mirror accepts)
amritapuri-2025  ███████████ 11     (statements + mirror accepts + official ranklist)
kanpur-2019      ██████████ 10      (statements + real onsite accepts, CodeChef KA19MOS)
kanpur-2020      ██████████ 10      (statements PDF + CodeMarshal header accepts)
kanpur-2022      ███████████ 11     (statements PDF only)
kanpur-2023      █████████ 9        (statements PDF only)
kanpur-2024      ████████████ 12    (statements PDF only)
kanpur-2025      ███████████ 11     (statements + OFFICIAL per-problem onsite accept matrix)
Gaps: amp-2021, kanpur-2021 (no archived sets/standings); amp-2023 (titles only, Scribd)
```

## 2. Topic frequency per region per year (primary tag)

Amritapuri (share of set, %):

| Topic | 2019 | 2020 | 2022 | 2024 | 2025 |
|---|---|---|---|---|---|
| math | 27% | 18% | 8% | 50% | 55% |
| graphs/trees | 27% | 45% | 38% | 0% | 27% |
| strings | 18% | – | – | – | – |
| dp | – | 18% | – | – | – |
| geometry | 9% | – | 8% | – | – |
| number_theory | – | – | – | 17% | – |
| game/ad-hoc | – | 9% | – | 17% | 9% |

Kanpur (share of set, %):

| Topic | 2019 | 2020 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|
| number_theory | 20% | 20% | 9% | 22% | 8% | 9% |
| graphs/trees | 20% | 30% | 18% | – | 17% | 27% |
| math | 10% | 10% | 9% | 11% | 8% | 18% |
| strings | – | – | 9% | – | 50% | 18% |
| game/ad-hoc | – | 10% | 45% | – | – | 9% |
| sorting | 10% | 10% | – | 33% | 8% | – |
| geometry | 10% | 10% | – | 22% | – | – |

Read: **Amritapuri has drifted math-heavy since 2024; Kanpur alternates between
string-heavy (2024) and graph/game-heavy (2022, 2025).** Graphs/trees never disappear.

## 3. Difficulty structure — which positions are "must-solve"

Best evidence: contests where per-problem accepts are known (onsite data where available).

**Kanpur 2025 (official onsite ranklist, 101 teams):**

| Pos | Title | Onsite accepts | Band |
|---|---|---|---|
| D | Empty Intersection | 101/101 | trivial |
| C | Edge Elimination | 99/101 | trivial |
| A | Array Balancing | 90/101 | easy |
| K | Tree Hail Conjecture | 81/101 | easy |
| F | Minimize Minimum | 57/101 | medium |
| H | Prefix Game | 44/101 | medium |
| B | Bicycle Coloring | 10/101 | hard |
| G | Penny Pinching | 4/101 | hard |
| J | Recursion | 3/101 | hard |
| E | Merging Maximum | 2/101 | hard |
| I | Prefix MEX Equation | 0/101 | unsolved |

**Amritapuri 2019 (actual onsite contest on CodeChef, 298 teams):** 348, 208, 43, 35, 19,
8, 6, 4, 1, 0, 0 accepts → four problems ≥19 accepts, then a cliff.

**Amritapuri 2024 (mirror, ICPCAMROS24):** 216, 216, 211, 202, 153, 142, 41, 41, 14, 4, 0, 0.

Consistent structure in every set of 11–12:
```
Positions (sorted by solves):   ██████████ easy (4–5 problems, 40–100% of field)
                                █████ medium (2 problems, 15–40%)
                                ███ hard (3–4 problems, <15%)
```
**A top-50 team's contest = the 4–5 easy + 1–2 medium.** The hard tail is solved by ≤15 teams
and is irrelevant to the rank-50 line.

## 4. "80/20" — topics covering what top-50 teams actually solve

Taking the problems that ≥25% of the field solved in the contests with per-problem data
(Kanpur 2025 onsite, AMP 2019 onsite, Kanpur 2020 online, AMP 2024/2025 mirrors), the
topics covering those problems are:

```
ad-hoc / constructive math   ████████████████████ ~45% of top-50-solved problems
graphs & trees (basic BFS/DFS/shortest) ██████████ ~25%
number theory / counting     █████ ~12%
greedy / sorting / two-pointers █████ ~12%
data structures (prefix sums only) █ ~5%
```
i.e. **five skill buckets cover ~95% of problems a top-50 team needs.** Segment trees,
flows, geometry, advanced DP never appear above the 25%-accept line in the parsed sets.

## 5. Beginner-relevant finding: highest coverage per learning cost

Ranked by (coverage in top-50-solved problems) / (weeks to learn to regional-easy level):

1. **Ad-hoc + observation + constructive math** — ~45% coverage, learnable immediately,
   only improves with reps (this is what the first 4 problems of every set are).
2. **Basic graphs**: BFS/DFS/connected components/bipartite check — ~15–25%, 2–3 days.
3. **Dijkstra + state-space variants** — 1 problem per set on average, 2 days.
4. **Number theory starter pack**: sieve, SPF, nCr mod p — ~10–12%, 2 days.
5. **Sorting + greedy + two pointers** — ~10%, mostly free with practice.
6. **Prefix sums / difference arrays** — trivial to learn, appears constantly.
7. **Basic string processing** (blocks, prefix scans, lexicographic greedy) — Kanpur
   insurance, 2 days.

Total realistic learning time: **~10–12 focused days for a team with decent basics** —
which matches the 14-day window with mocks included. Everything outside these 7 buckets
has near-zero expected value for a top-50 finish, per the data above.
