# Research log — ICPC Amritapuri/Kanpur regional strategy

## Target
- Contest: ICPC Amritapuri Regional, 2 Jan 2027 (~380 teams)
- Goal: top-50 rank
- Profile: good basics, limited recent grinding, ~14 days prep

## Index of artifacts (completed)

### Raw data (research/raw/)
- `cf_india_contests_list.md` — mirror of CF blog 105000 (master index of all India ICPC materials)
- `archive_*.md` — icpc-contest-archive.github.io pages for every Amritapuri/Kanpur edition 2019–2026
- `collect_standings.py`, `standings/*.html|.pdf` — archived official standings copies
  (icpc.global finder replays, kanpur.indiaicpc.in ranklist PDFs, CodeMarshal scoreboard)
- `collect_problems.py`, `problems/` — archive problem pages (judge links, letters)
- `fetch_cc.py`, `cc/*.md` — 57 rendered CodeChef problem statements (2025/2024/2019 sets)
- `pdf/` + `txt/` — problem-set & editorial PDFs with extracted text (amp2019/2020/2022/2024/2025,
  kanpur2019/2020/2022/2023/2024/2025)
- `cf_*blog*.md` — CF editorial/announcement blogs (Kanpur 2024/2025, AMP 2024/2023, gym-gap blog)
- `build_datasets.py`, `parse_standings.py`, `stats_dump.txt` — dataset builders + stats

### Datasets (research/data/)
- [x] `problems.csv` — 121 problems across 10 editions; topics from statement/editorial text
      via tools/scripts/topics.py; accepts where a judge/official ranklist exposes them
- [x] `standings.csv` — 2,085 rank rows, 12 editions (2 online rounds relabeled/excluded)
- [x] `topics_matrix.csv` — region × year × topic counts

### Analysis (research/analysis/)
- [x] `topics_matrix.md` — topic × year matrices + reading
- [x] `cutoffs.md` — rank-50/100/150 solve counts per edition + top-50 math for a 380-team field
- [x] `practice_links.md` — per-year submit-ready links (CodeChef replays AM19MOS, KA19MOS,
      ICPCAMROS24, ICPCKANRP25, ICPCAMRRP25), statement/editorial PDFs, gaps flagged
- [x] `editorial_takeaways.md` — recurring per-topic techniques with real example problems
- [x] `analytics_report.md` — charts, difficulty structure, 80/20 cut, beginner ROI ranking
- [x] `strategy_and_plan.md` — 14-day day-by-day plan with Day-1 diagnostic + 4 mocks + roles

## Known gaps (verified dead/unavailable, 2026-12-18)
- problemarchive.org down (HTTP 522) — replaced by icpc-contest-archive.github.io copies
- CodeDrills.io shut down (DNS dead) → Amritapuri 2020-21 & 2021-22 and Kanpur 2021-22
  sets/standings not publicly submittable; AMP 2020-21 standings missing entirely
- Kanpur 2020-21 onsite Result.pdf dead; only the online prelim (295 teams) survives
- icpc.global finder standings for Asia-Kanpur-2022 return "No data"
- No CF Gym mirrors exist for 2020–2024 India sets (documented by community: CF blog 159859)
- AMP 2023-24 (Jan 2024) set survives only via Scribd PDF; not included in problems.csv

## Key findings (one-liners)
- Rank 50 = 5–6 solves in 6 of 9 archived onsite editions (AMP-2026: 6/11 among 309 teams)
- Sets are 4-easy/2-medium/4-hard; top-50 never needs the hard tail
- ~95% of top-50-solvable problems = ad-hoc/constructive math, basic graphs, sieve/nCr,
  greedy/sorting, prefix sums
