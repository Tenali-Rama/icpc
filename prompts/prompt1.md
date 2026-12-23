# Deep Research Task — ICPC Amritapuri & Kanpur Regionals (past 5–6 years)

You have full internet access and a working scraping toolkit at `tools/`.
Execute this research end-to-end and write all deliverables under `research/`.

## Context & objective
- The user (plus 2 teammates, all **beginner-level, no prior serious grinding**) is competing
  at the **ICPC Asia Amritapuri Regional on 2 Jan 2027**, **ON-SITE**, ~380 teams.
- **Goal: rank under 50.**
- Profile: all three teammates are beginners; good basics only. **14 days left** (18 Dec → 2 Jan),
  full-day availability (semester break). Team strengths/weaknesses are UNKNOWN — the research
  and final plan must include a quick self-diagnostic step for the team.
- Research must cover **Amritapuri and Kanpur regionals** (and adjacent India regionals
  where data is thin) for the **last 5–6 editions** (~2019–2025, note 2020–21 COVID gaps).

## Research questions to answer precisely
1. **Cutoffs & rank math**: For each recent Amritapuri/Kanpur edition — how many problems
   did the top-50 teams typically solve? What solve-count and penalty separated rank 50
   from rank 100/150? For a ~380-team onsite field, what does the top-50 line look like?
2. **Topic frequency**: Across the last 5–6 years of problem sets, what is the per-year
   frequency of each algorithmic topic (DP, graphs, trees, number theory, strings,
   geometry, data structures, constructive, greedy, etc.)? Produce a topic × year matrix.
3. **Difficulty structure**: How are problems distributed (easy/med/hard)? Which
   positions (A–K/L) are "must-solve for top-50"? What made hard problems hard?
4. **Editorial takeaways**: The 2–3 recurring techniques per topic that actually appear
   in India-regionals problems (not the CF Div1 exotica).
5. **Where sets come from**: mirrored judges where problems can be *practiced with
   submission* (Codeforces Gym, Kattis, VJudge, HackerRank archive, etc.) — give direct
   links per year so the team can grind the actual past sets.
6. **In-contest strategy (onsite, 3-person team)**: problem order, time allocation,
   laptop/keyboard allocation, when to give up on a problem — tailored for a beginner
   team on-site at Amritapuri.

## Method / tools (already installed, see tools/README.md)
- Search: `tools/.venv/bin/python tools/scripts/search.py "<query>" -n 10`
- Fetch page as markdown: `tools/.venv/bin/python tools/scripts/fetch_url.py <url>`
- JS-protected pages: `tools/.venv/bin/python tools/scripts/render_js.py <url> --out <file>`
- List PDFs on a page: `tools/.venv/bin/python tools/scripts/icpc_sources.py --scrape <url>`
- Download: `tools/.venv/bin/python tools/scripts/icpc_sources.py --download <url>` → `tools/output/`
- PDF → text: `pdftotext -layout tools/output/x.pdf research/raw/x.txt`
- Tag/classify problems: `tools/.venv/bin/python tools/scripts/topics.py classify <file>`
- System websearch/webfetch tools may also be used directly.

## Crawl targets (start here, then follow links)
- icpc.global (Amritapuri/Kanpur pages, standings) — CAPTCHA'd → use render_js.py
- Codeforces blogs: search "Amritapuri regional", "Kanpur regional", site:codeforces.com
- Codeforces Gym contest pages for the actual past sets
- ICPC.live / official result PDFs for standings & solve distributions
- Community: Codedrills, CSES-style notes, Indian CP bloggers (e.g. past div guides)

## Deliverables (write all of these, in this order)
1. `research/raw/` — scraped standings pages, problem-set PDFs → txt, per year per site.
2. `research/data/` — **machine-readable datasets** (CSV; one row per problem):
   - `problems.csv`: contest, region, year, position (A/B/C...), title, url,
     topics (semicolon-separated, from topics.py), accepted_solves (if standings available),
     solve_rate, difficulty_estimate.
   - `standings.csv`: region, year, rank, team, solved, penalty.
   - `topics_matrix.csv`: region × year × topic → count.
   These must be built by actually parsing the scraped problem statements and standings —
   not estimated by hand. Every row must trace to a URL in a source column.
3. `research/analysis/topics_matrix.md` — topic × year frequency matrix + pivot tables.
4. `research/analysis/cutoffs.md` — year-wise top-50 solve counts/penalties, rank math.
5. `research/analysis/practice_links.md` — per-year, per-regional practice links on judges.
6. `research/analysis/editorial_takeaways.md` — per-topic recurring techniques, with 2–3
   example problems each (linked).
7. `research/analysis/analytics_report.md` — the **data-analytics writeup**, must include:
   - topic frequency charts (ASCII bar charts or mermaid tables) per region per year
   - distribution of solve counts per problem position (which positions are easy/hard)
   - % of total problems in each topic bucket per year (pie-style breakdown)
   - the "80/20" cut: which topics cover the most problems the top-50 teams actually solve
   - beginner-relevant finding: which 5–7 topics give the highest coverage with lowest
     learning cost, backed by the CSV data
8. `research/analysis/strategy_and_plan.md` — the 14-day day-by-day grind plan
   (18 Dec → 2 Jan): daily sets to solve from the practice links, topic drills targeting
   the biggest frequency gaps, mock-contest schedule (at least 4 full-length onsite-style
   mocks with 3-person roles assigned), and in-contest strategy for top-50. Must also
   include **Day 1 team diagnostic**: a 2-hour set from a past Amritapuri/Kanpur year that
   the team solves cold to reveal strengths/weaknesses; the plan then adapts drills to
   those results. Be concrete and honest about what is achievable in 14 days for a
   beginner team.
9. Update `research/LOG.md` index as you complete each artifact.

## Rules
- Prefer primary sources (official standings, actual problem PDFs) over blog recaps;
  cite URL + access date inline for every claim.
- If a source is dead (e.g. problemarchive.org is currently down), find mirrors or
  state the gap explicitly rather than guessing.
- Quantify everything possible ("top-50 needed ≥4 solves in 4 of 5 recent years").
- The CSV datasets are the single source of truth: every claim in the analytics report
  must be computable from them.
- Keep each analysis file self-contained; the final strategy file must be readable
  standalone by the user.
