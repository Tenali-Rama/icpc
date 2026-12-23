# Cutoffs & Rank Math — Amritapuri and Kanpur Regionals, 2019–2025

All numbers computed from `research/data/standings.csv` (2,085 rows). Every row traces to an
archived official standings page (icpc.global finder copies held by icpc-contest-archive.github.io,
official ranklist PDFs from kanpur.indiaicpc.in, or the CodeChef onsite contests AM19MOS/KA19MOS).
Access date for all sources: 2026-12-18.

## Solved counts at fixed ranks (onsite regional fields)

| Edition | Teams | R1 | R10 | R25 | **R50** | R100 | R150 |
|---|---|---|---|---|---|---|---|
| Amritapuri 2019 (AMP-2020) | 298 | 9 | 7 | 6 | **6** | 5 | 4 |
| Amritapuri 2021 (doublesite, partial archive) | 136 | 9 | 7 | 6 | **6** | 3 | – |
| Amritapuri 2022 (AMP-2023) | 111 | 9 | 7 | 6 | **5** | 3 | – |
| Amritapuri 2023 (AMP-2024, Jan 2024) | 213 | 7 | 5 | 5 | **4** | 3 | 2 |
| Amritapuri 2024 (AMP-2025, Dec 2024) | 217 | 10 | 9 | 8 | **7** | 6 | 5 |
| Amritapuri 2025 (AMP-2026, Jan 2026) | 309 | 11 | 8 | 7 | **6** | 5 | 4 |
| Kanpur 2019 (Asia-Kanpur-2020) | 90 | 9 | 5 | 5 | **4** | – | – |
| Kanpur 2022 (Mathura) | 144 | 9 | 7 | 6 | **5** | 3 | – |
| Kanpur 2023 (Asia-Kanpur-2024) | 97 | 6 | 4 | 3 | **2** | – | – |
| Kanpur 2024 (Asia-Kanpur-2025, Dec 2024) | 113 | 11 | 8 | 7 | **6** | 4 | – |
| Kanpur 2025 (Asia-Kanpur-2026, Dec 2025) | 101 | 9 | 7 | 6 | **5** | 2 | – |

Gaps: **Amritapuri 2020-21** (CodeDrills shut down, no archived scoreboard) and **Kanpur
2020-21** (official `Result.pdf` dead) and **Kanpur 2021-22** (no standings source found —
icpc.global finder has "No data" for Asia-Kanpur-2022). The Kanpur-Mathura *online* round
2020 standings (295 teams) are in the CSV under year `2020-prelim` and were excluded from
onsite cutoff math.

## The top-50 line, quantified

- **In 6 of 9 well-archived onsite editions, rank 50 needed 4–6 solves.** Specifically:
  6 (AMP-2020), 6 (doublesite), 5 (AMP-2023), 4 (AMP-2024), 7 (AMP-2025), 6 (AMP-2026),
  5 (Kanpur Mathura 2022), 6 (Kanpur Dec 2024), 5 (Kanpur Dec 2025), 4 (Kanpur 2019),
  2 (Kanpur Dec 2023 — an outlier year where the set was unusually hard; rank-1 solved only 6).
- Median across editions: **rank 50 = 5 solves out of 11–12**. Rank 100 = 3–5. Rank 150 = 2–5.
- **With ~380 onsite teams (Amritapuri 2026 field size, per amritaicpc.in), extrapolating the
  2025 edition (309 teams → r50 = 6 solves), the realistic top-50 target is 5–6 solved problems
  with a penalty below the pack of teams on the same count** (r50 penalty in recent years:
  ~45,000 in old ICPC-scoring minutes; 733 "minutes" in the 2026-scoring AMP-2026; ~12h14m in
  Kanpur 2024's time format — formats differ, relative pressure is the same).
- **Rank-50 teams typically solve the 3–4 "easy" problems plus 1–2 mediums.** In Kanpur 2025
  (official ranklist PDF, per-problem ✔ matrix over 101 teams): rank-1 solved 9/11, but problem
  solve counts were A=90, C=99, D=101, K=81, F=57, H=44, then a cliff to B=10, G=4, J=3, E=2,
  I=0. A team solving the five problems with ≥44 accepts would have been around rank ~25–45;
  the 6th solve (out of {B, G, J, E, I}) moved teams from ~rank 60–120 into the top 30.
- **Amritapuri 2024 (CodeChef mirror ICPCAMROS24):** 4 problems had ≥142 successful submissions
  in the mirror, 2 had ≤14, 2 had 0. Top onsite team solved 10/12; rank 50 solved 7.

## Practical implications for a beginner team (top-50 goal)

1. **The 80/20:** 4 easy + 1 medium ≈ rank 50 in a typical year; 4 easy + 2 medium ≈ rank 20–30.
2. **Speed matters more than problem count** once you're at 4–5 solves: dozens of teams sit on
   the same count, sorted by penalty (earlier submissions). Clean first-attempt submissions on
   the easy 4 are worth more than a risky 5th.
3. **The hard tail is not your contest.** In every recent edition, the last 3–4 problems were
   solved by ≤10–15 teams. Ignore them in prep and in contest.
4. **Worst-case planning:** in an unusually hard set (Kanpur 2023 style, rank-50 = 2 solves),
   the teams that grind out the 3 easiest problems fastest are top-50. Never panic-switch
   strategy mid-contest because the leaderboard looks low.

---

## Addendum: top-10 stats (added 2026-12-18)

Per-edition top-10 solves (from `research/data/standings.csv`, onsite editions, Kanpur-2020
rows excluded as misparsed/online):

| Edition | Teams | R1 | R10 | Top-10 median | Range |
|---|---|---|---|---|---|
| Amritapuri 2019 | 298 | 9 | 7 | 8 | 7–9 |
| Amritapuri 2021 | 136 | 9 | 7 | 8 | 7–9 |
| Amritapuri 2022 | 111 | 9 | 7 | 8 | 7–9 |
| Amritapuri 2023 | 213 | 7 | 5 | 6 | 5–7 (hard set) |
| Amritapuri 2024 | 217 | 10 | 9 | 9 | 9–10 |
| Amritapuri 2025 | 309 | 11 | 8 | 9 | 8–11 |
| Kanpur 2019 | 90 | 9 | 5 | 6 | 5–9 |
| Kanpur 2022 | 144 | 9 | 7 | 7 | 7–9 |
| Kanpur 2023 | 97 | 6 | 4 | 4 | 4–6 (hardest set) |
| Kanpur 2024 | 113 | 11 | 8 | 9 | 8–11 |
| Kanpur 2025 | 101 | 9 | 7 | 7 | 7–9 |

Pooled (1,829 teams, 11 onsite editions):

- **Top-10: median 8 solves (~70% of the set), mean 7.58, range 4–11.**
- **Top-50: median 6 solves (~52%), mean 6.13.** → top-10 = top-50 + 2 solves, taken from
  the cliff band (5–15% of the field solves those).
- Top-10 teams run ~2× the penalty of the rank-50–100 band in every edition — they solve
  *more, messier*; top-50 is the clean-fast-on-easy group.
- Reachability: 46.6% of teams reach 5 solves, 28.2% reach 6, 11.4% reach 7, **5.2% reach 8,
  2.4% reach 9.**
