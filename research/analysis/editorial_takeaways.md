# Editorial Takeaways — the techniques that actually recur at India regionals

Grounded in the editorial texts scraped during this research (all locally archived under
`research/raw/txt/`, originals linked per item). Focus: what a **beginner team** should learn,
not CF Div-1 exotica.

## 1. Math / ad-hoc / constructive (the #1 bucket)

India regional sets are dominated by "small formula or small trick" problems — e.g.
**Thanos The Teacher** (AMP 2020, 721 accepts: sort the array, pair smallest-with-largest so
every pair averages A — a 5-line observation), **Usain Bolt vs Tiger** (AMP 2019, 348 accepts:
one line of kinematics), **Invasion of Balaji** (AMP 2020, 539 accepts: case analysis on a
counting rule).
Recurring techniques:
- **Sort + two-pointer/exchange pairing.** Appears in AMP 2020 P1, AMP 2022 *Final Over*
  (cricket run-rate check), Kanpur 2023 *Swirly Sort*.
- **Case analysis on small domains / constructive output any** — Kanpur 2024 *AB to C*
  (delete unlike adjacent pairs), AMP 2025 *Fair Removals* (delete mixed 0/1 triples of a
  binary string; answer from counts of blocks).
- **Modular arithmetic + "make equal under mod"** — AMP 2024 *Make Equal Under Mod*,
  *Max Mod*; Kanpur 2023 *Mod Messages*.
Practice pattern: 1–2 hours of ad-hoc daily; the skill is *reading the constraint sizes* and
guessing the intended O(n log n) trick.

## 2. Graphs & trees (present in every single year)

Examples from our dataset: *Rooted Tree Graph*, *DFS Sequences*, *Lord of the Group* (AMP
2020), *Prime-partite Graph*, *Weighted Necklace* (Kanpur 2019), *Minimal Increasing Graph*
(AMP 2022), *Path Pair Maximization* (AMP 2025), *Prime Difference Graph* (Kanpur 2024).
Recurring techniques:
- **BFS/DFS on explicit graphs + reachability/parity reasoning** — the bread and butter of
  positions B–E.
- **Tree DP where the state is (node, small extra dimension)** — Kanpur 2025 *Edge Elimination*
  and *Tree Hail Conjecture* are exactly this shape; AMP 2020 *DFS Sequences* (16 accepts) is
  the "hard version".
- **Shortest paths with a twist of state** — the classic India-regional Dijkstra variant is
  "distance modulo k" or "state = (node, bitmask of ≤3 things)" (e.g. 2022 Kanpur *Road Trip*
  in the LeadingTheAbyss archive, tagged Dijkstra + state-space search, est. rating 2000).
Do NOT learn: heavy decomposition (HLD, centroid), link-cut trees. Not in these sets.

## 3. Number theory & combinatorics (Kanpur's favourite)

Examples: *Convolution*, *Beauty and The Array* (Kanpur 2019), *Generalized Collatz Conjecture*
(Kanpur 2023), *Composite Madness* + *Max Mod* (AMP 2024), *Penny Pinching* (Kanpur 2025).
Recurring techniques:
- **Sieve + smallest-prime-factor divisor iteration** (precompute once, answer per query in
  O(divisors)).
- **nCr / factorials mod p with precomputation** — AMP 2020 P8–P9, Kanpur 2023 counting
  problems.
- **Digit/constructive counting** — Kanpur 2024 *Hard Counting Problem* (count strings digit
  by digit = basic digit-DP), *Lexicographic Raffle* (combinatorial ranking).

## 4. Game theory → actually "argument games"

Examples: *Red Green Game* (AMP 2025, 33% mirror accuracy), *K-ary Game* (Kanpur 2020),
*Keep it Simple (and Bipartite) Stupid!* (AMP 2024, 4.94% — hardest of the set), *Prefix Game*
(Kanpur 2025, 44 onsite accepts). What recurs is **not** Nim/sprague-grundy memorization but:
- **Invariant/strategy-stealing arguments** ("first player can always mirror X").
- **Bipartite/parity colouring** as the underlying structure (AMP 2024 H is literally a
  bipartiteness argument in disguise).
- **Deletion games on strings/arrays** — reduce to counting the parity of block counts.

## 5. Expected value / probability (a recurring "medium")

*Expected Candies* (AMP 2019, 43 accepts), *Expected Rain* (AMP 2024, 64% accuracy but only
41 mirror solvers), *Dice Climbers* (AMP 2020, 0 accepts — the classic "expectation with
cycles, solve by decreasing-max batches" DP). Technique: **linearity of expectation + DP over
states ordered by a monotone statistic** (no Gaussian elimination needed in regional variants).

## 6. Strings (Kanpur habit)

Kanpur 2024 had **6/12 primary-string problems** (*AB to C*, *Bob Learns to Read*, *Check
Good*, *Stalin Sort*, *Majority Voters*, *Largest K*). The recurring level is:
- **Prefix/suffix scanning, run-length blocks, greedy edits** — no suffix automata needed.
- **Lexicographic comparison + constructive smallest answer** (*Lexicographic Raffle*,
  *Prefix MEX Equation* — Kanpur 2025, hardest problem of the set with 1 onsite accept).

## 7. Data structures: only the basics pay off

- Prefix sums + difference arrays cover most "range" problems in these sets.
- A **basic segment tree / Fenwick** (point update, range query) appears at most once per set
  and usually at medium position (e.g. *Score Queries* AMP 2025, *Convolution* Kanpur 2019
  with 25 accepts and 9.6% accuracy).
- Skip: lazy segment trees with complex composition, treaps, persistent structures.

## What to explicitly NOT grind for an India regional in 14 days

Flows beyond the simple bipartite matching idea, geometry beyond cross-product orientation
tests, suffix arrays/automata, matrix exponentiation beyond the 2–3 recurrence cases,
heavy interactive-problem protocols, Link-Cut/centroid/HLD.
Evidence: across all 121 classified problems in `problems.csv`, `flow_matching` fires 4×,
`geometry` 18× (mostly trivial orientation cases), and not one problem required HLD or
suffix automata per the editorials we parsed.
