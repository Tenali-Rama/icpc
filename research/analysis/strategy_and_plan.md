# 14-Day Grind Plan & Contest Strategy — ICPC Asia Amritapuri Regional, 2 Jan 2027

Team profile: 3 beginners, good basics, full days from **18 Dec to 1 Jan** (14 prep days),
onsite contest **Sat 2 Jan 2027**, ~380 teams, **goal: top-50**.
Evidence base: `research/data/problems.csv`, `standings.csv` + the analysis files in this folder.
Read this file standalone; links resolve in `practice_links.md`.

## What the data says you must hit (recap)

- **Rank 50 in a typical recent Amritapuri = 5–6 solves / 11–12, rank 100 = 3–5** (cutoffs.md).
- The top-50-solvable band = **4 easy + 1–2 medium** problems, and they are:
  ad-hoc/constructive math, basic graphs (BFS/DFS/Dijkstra with states), sieve/nCr number
  theory, greedy/sorting/two-pointers, prefix sums, basic strings (analytics_report.md §4–5).
- **Speed on the easy 4 decides your rank** — dozens of teams tie on solve count; penalty
  separates rank 50 from rank 100.

## Day 1 (Fri 18 Dec) — Team diagnostic + set up tooling (5–6 h)

**Diagnostic mock, 3 hours, solve cold, one laptop (onsite simulation):**
set = **Amritapuri 2025 replay on CodeChef** (https://www.codechef.com/ICPCAMRRP25, 11
problems A–L, unrated). Contest conditions: 1 machine, 5-hour clock, print nothing, no
internet except the judge.
Afterwards (1 h), grade yourselves against the real field:
- Real result: rank 1 solved 11, rank 25 solved 7, rank 50 solved 6, rank 100 solved 5.
- Score each problem: solved / understood-but-buggy / no idea. Map "no idea" problems to
  topics using `problems.csv` (amp-2025 rows) and the editorial (pastebin/community).
Record the answers to these questions — the rest of the plan adapts to them:
1. Who is fastest at writing the obvious brute force? (→ that person is your "driver" for
   easy problems.)
2. Who spots the math/ad-hoc trick first? (→ that person reads problems first.)
3. Do you have graph bugs (DFS/BFS off-by-one, visited mishandling)? (→ graph drill priority.)
4. Does the team freeze on "what's the intended complexity?"? (→ spend Day 2 on complexity
   tables + C++ STL refresher.)

Also today: agree on a **fixed template** (fast IO, common headers, debug macros) and push
it to all three laptops + one shared gist. Install the same compiler everywhere.

## Day 2 (Sat 19 Dec) — Complexity discipline + ad-hoc/constructive day 1

- Morning (2 h): STL speed drill — sort, upper/lower_bound, map/set, priority_queue,
  string streams, __int128, bitset. Each member solves 5 FAST template problems
  (CSES Introductory + Sorting/Searching sections).
- Afternoon (4 h): **ad-hoc block 1**: solve AMP 2019 easy tail from CodeChef AM19MOS
  (Usain Bolt vs Tiger, Sufficiently different string, Expected Candies, Coloring
  Intervals) + Kanpur 2019 easy (Is This a Give Away, IPL Begins, Walk 4 steps).
  These had 6–348 onsite accepts — exactly your target band.
- Evening (1 h): 30-min group read-through of the AMP 2020 editorial's first 3 problems
  (`research/raw/txt/amp2020_editorial.txt`) — learn how setters think about "easy".

## Day 3 (Sun 20 Dec) — Graphs day 1 (traversal)

- Morning: BFS/DFS theory hour + implement from scratch 3× each (grid BFS, component
  counting, bipartite check). CSES Graph Algorithms: ~10 problems.
- Afternoon: graph problems from past sets: AMP 2020 *Lord of the Group*, *DFS Sequences*
  (statement in editorial PDF), Kanpur 2019 *Prime-partite Graph* (7 onsite accepts —
  bipartite-ish), AMP 2025 *Path Pair Maximization* (harder; attempt only if ahead).
- Evening: **speed round**: 8 tiny graph problems, 6 min each, rotate driver every problem.

## Day 4 (Mon 21 Dec) — Number theory day

- Morning: sieve + smallest prime factor + O(√n) factorization + nCr mod p (factorials
  precomputation). Implement all three once, save into your template.
- Afternoon: from sets: AMP 2024 *Composite Madness* (216 mirror accepts), *Max Mod*
  (0 mirror accepts — read editorial notes instead), Kanpur 2023 *Generalized Collatz
  Conjecture* + *Mod Messages*, Kanpur 2025 *Penny Pinching* (read editorial after 40 min).
- Evening: quiz each other on modular pitfalls (negative mod, division→inverse, overflow).

## Day 5 (Tue 22 Dec) — Greedy / sorting / two-pointers

- Morning: exchange-argument theory hour; practice 8 standard problems (interval
  scheduling, minimum # of swaps, merging with PQ).
- Afternoon: AMP 2022 *Final Over*, *Make It Zero*; Kanpur 2022 problems D/E/F from
  `research/raw/txt/kanpur2022_problems.txt`; AMP 2020 *Thanos The Teacher* (if not done
  in diagnostic).
- Evening: rest / light reading of analytics_report.md §3 again — internalize the
  difficulty curve (4 easy → cliff).

## Day 6 (Wed 23 Dec) — MOCK 1 (full onsite simulation)

- **Mock: Kanpur 2025 replay** — https://www.codechef.com/ICPCKANRP25 (11 problems, unrated,
  has official per-problem accept matrix to grade against). 5 hours, one laptop, roles:
  - **Reader (P1)**: opens/reads problems, classifies difficulty in first 20 min, owns the
    "what do we solve next" queue.
  - **Driver (P2)**: types everything on the shared laptop.
  - **Thinker/Navigator (P3)**: sits with driver, checks edge cases, writes the next
    algorithm on paper.
  Rotate roles **every 2 hours** so everyone practices each.
- Debrief (1 h): compare with official ranklist (rank 1 = 9, r50 = 5 solves; problem accepts
  A=90, C=99, D=101, K=81, F=57, H=44, rest ≤10). If you solved the 4 easiest in <90 min
  total, you're on track for top-50.

## Day 7 (Thu 24 Dec) — Dijkstra / state-space search + review

- Morning: Dijkstra + "state = (node, extra)" pattern (distance mod k, bitmask ≤ 3 states,
  layering). 5–6 problems (CSES Shortest Routes + past-set variants like 2022 Kanpur
  *Road Trip* from the LeadingTheAbyss archive).
- Afternoon: fix everything you failed in Mock 1 (upsolve 2–3 problems from it using the
  editorial/pastebin).
- Evening: individual CP (Codeforces Div 3/4 rounds upsolving, rating ≤ 1400 problems).

## Day 8 (Fri 25 Dec) — Strings + probability/expectation

- Morning: string blocks/run-length, lexicographic greedy, prefix scans. Kanpur 2024 set
  is the perfect source (6/12 string problems): *AB to C*, *Check Good*, *Stalin Sort*,
  *Largest K* (statements: `research/raw/txt/kanpur2024_problems.txt`).
- Afternoon: expected-value basics: linearity, E = Σ p·(next). Do *Expected Rain* (AMP 2024),
  *Expected Candies* (AMP 2019). Skip Dice Climbers (0 accepts — too hard).
- Evening: light day evening — team dinner/game. Avoid burnout before the last week.

## Day 9 (Sat 26 Dec) — MOCK 2

- **Mock: Amritapuri 2024 mirror** — https://www.codechef.com/ICPCAMROS24 (12 problems,
  real contest was 5 h). Same onsite protocol, roles rotated from Mock 1.
- Debrief vs mirror acceptance stats (216/216/211/202/153/142/41/41/14/4/0/0).
- Upsolve 2 problems in the evening.

## Day 10 (Sun 27 Dec) — Weak-topic repair day

- Whatever the two mocks exposed as weakest gets a full day:
  - if graphs: tree DP intro (paths, subtree counts) + AMP 2025 *Edge Elimination*-style
    problems;
  - if math: constructive "output any valid" drills + binary-string games (*Fair Removals*,
    *Prefix MEX Equation* statements);
  - if speed: 30 × 8-minute template drills.
- Evening: everyone re-reads editorial_takeaways.md once.

## Day 11 (Mon 28 Dec) — MOCK 3 (hardest realistic simulation)

- **Mock: AMP 2019 onsite (AM19MOS)** — https://www.codechef.com/AM19MOS — real onsite
  contest, 5 h. This set's acceptance curve (348→0) is the classic regional shape.
- Debrief: compute your "virtual rank" using the real standings CSV
  (`research/data/standings.csv`, amp-2019 rows: r50 = 6 solves).
- Upsolve in the evening; update the template with anything painful.

## Day 12 (Tue 29 Dec) — Mixed problem marathon + communication drills

- Morning–afternoon: 12 problems across sets, no full contest — each person picks 4, all
  discuss before coding. Focus: **problem-reading speed and division of labour**.
- Drill: 5 rounds of "read 3 problem statements in 10 minutes, rank them by expected
  difficulty, defend your order" (this is THE most valuable onsite skill).
- Evening: pack logistics checklist (below).

## Day 13 (Wed 30 Dec) — MOCK 4 (dress rehearsal) + taper

- **Mock: Kanpur 2025 problem set from PDF** (`research/raw/txt/kanpur2025_problems.txt`)
  printed on paper, code on laptop, 5 h, exact onsite timing (start 10:00 like the real
  one). If a member missed a mock, run this one with fresh role assignment.
- After: **stop learning new topics.** Only review your template and solved-problem notes.
- Evening: light: re-read your own diagnostic notes from Day 1.

## Day 14 (Thu 1 Jan) — Taper

- 2–3 h max: re-solve 2 problems you found hard a week ago (confidence), skim editorials
  of Kanpur 2023 (the "hard year" set — so a hard real set won't shock you), verify
  template compiles on the laptop you'll carry, sleep early.
- NO new topics. NO mock. Travel/venue logistics done today.

## Contest day (Sat 2 Jan) — in-contest strategy

**Before start:** agree the opening protocol: everyone reads A and B first (always easiest),
reader then walks D/E etc. In the first 20 min produce a difficulty map: {easy: solve now,
medium: discuss, hard: skip}.
**Order of operations:** solve easiest 4 immediately (target: all four AC by minute 120).
Then mediums in order of "most members understand it". Hard problems: only one member may
think about them; others keep hunting mediums.
**Laptop discipline:** one keyboard, driver rotates every ~1 h; others code on paper.
The second-best coder drafts the next solution on paper while problem 1 is being typed —
never leave the machine idle thinking.
**When to give up on a problem:** 45 min without a provable algorithm → park it, tag it,
revisit only if all mediums are done. Never burn the team's laptop on the 8th problem.
**Penalty hygiene:** before every submit, the non-driver re-reads constraints and edge
cases aloud (10 seconds — saves 20-minute penalties). Wrong-answer streaks >2 → switch
problem, come back with fresh eyes.
**Scoreboard:** check at minute 90 and minute 180 only; use it to see which mediums are
actually easy (many solves) — not to panic.
**Amritapuri specifics:** ~380 onsite teams (per amritaicpc.in), 5-hour contest, standard
ICPC scoring. Target scoreboard at end: **5 solved, low penalty → top-50 plausible; 6
solved → top-30 plausible** based on AMP-2026 (r50=6/309 teams) and AMP-2025 (r50=7/217).

## What NOT to do (data-backed)

- Do not study flows, geometry theorems, suffix structures, HLD/centroid, heavy DP —
  none of the 121 parsed problems above the top-50-solve line needed them.
- Do not chase 11-solve trajectories (world-finals-level teams solve those; the top-50
  line is 5–6).
- Do not let one member dominate all typing — roles rotate; the mock debriefs should show
  all three members with ≥1 "solved by my code" per mock.

## Honest expectations

For a true beginner team, 4 solves in 5 hours is achievable in 14 days; 5 solves with good
speed is a realistic best case and that is exactly the rank-50 line in most recent
Amritapuri editions. The single biggest risks are (1) easy-problem bug penalties and
(2) freezing on ad-hoc reading — which is why the plan is ~60% reps on easy-band problems
and 40% mock/communication drills, not topic coverage.
