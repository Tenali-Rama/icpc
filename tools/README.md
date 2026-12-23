# Research Toolkit (`tools/`)

Web-scraping and deep-research tooling for OpenCode agents working on ICPC
(International Collegiate Programming Contest) research — past problem sets,
standings, editorials, and trend analysis.

## Layout

```
tools/
├── .venv/                  # Python venv (uv-managed)
├── scripts/
│   ├── search.py           # Web search (DuckDuckGo, no API key)
│   ├── fetch_url.py        # URL -> clean markdown (trafilatura + r.jina.ai fallback)
│   ├── render_js.py        # JS-heavy pages via headless Chromium (Playwright)
│   └── icpc_sources.py     # ICPC source index, PDF/zip link scraper, downloader
└── output/                 # downloaded files, scraped text
```

## Usage (from repo root)

All scripts run with the venv python. Use absolute paths or `cd tools`.

```bash
PY=tools/.venv/bin/python

# 1. Search the web
$PY tools/scripts/search.py "ICPC World Finals 2024 problem set" -n 10

# 2. Fetch any URL as markdown for analysis
$PY tools/scripts/fetch_url.py https://icpc.global/worldfinals/problems

# 3. List/download documents from a page
$PY tools/scripts/icpc_sources.py                          # curated source list
$PY tools/scripts/icpc_sources.py --scrape https://www.problemarchive.org/
$PY tools/scripts/icpc_sources.py --download <pdf-url>     # -> tools/output/

# 4. JS-rendered pages (Chromium)
$PY tools/scripts/render_js.py <url> --out tools/output/page.md --screenshot tools/output/page.png
```

## Agent research workflow (recommended)

1. **Search** with `search.py` to find pages (contest editions, problem lists, analyses).
2. **Fetch** candidates with `fetch_url.py` — direct extraction first, Jina Reader
   fallback covers most blocked/JS pages.
3. **Scrape archives**: run `icpc_sources.py --scrape` on problemarchive.org and
   icpc.global to enumerate PDF problem sets; `--download` the relevant ones.
4. **PDFs**: use the `pdf` skill (or `pdftotext`) to extract problem text, then
   classify problems by topic/algorithm for the analysis phase.
5. Persist findings under `tools/output/` (or `research/` at repo root) as markdown.

## Key sources for ICPC research

- https://icpc.global/worldfinals/problems — official World Finals sets (CAPTCHA'd; use `render_js.py`)
- https://www.problemarchive.org/ — regional contest archives (currently down, HTTP 522)
- https://codeforces.com/gyms — past contests mirrored with online judging
- https://open.kattis.com/ — ICPC problems solvable in-browser
- https://cses.fi/problemset/ — algorithm topic coverage

## Status notes (2026-12)

- **problemarchive.org is currently down** (HTTP 522). Alternatives: Codeforces gyms,
  Kattis, and community mirrors found via `search.py`.
- **icpc.global has bot protection (CAPTCHA)** — plain fetching returns a help-page
  stub. Use `render_js.py` (headless Chromium) for it, and check Codeforces gym
  mirrors of the World Finals instead where possible.

## PDF handling

`pdftotext` is available system-wide for extracting problem text from downloaded
contest PDFs: `pdftotext tools/output/wf2024.pdf tools/output/wf2024.txt`
(`-layout` preserves column layout).

## Notes

- DuckDuckGo search needs no API key. If rate-limited, retry or add a SerpAPI/
  Brave API key in `search.py`.
- `r.jina.ai` is a free public reader; it rate-limits under heavy use.
- Playwright Chromium was installed via `playwright install chromium --with-deps`.
- Re-create env anytime: `uv venv tools/.venv --python 3.12 && uv pip install --python tools/.venv/bin/python httpx trafilatura beautifulsoup4 lxml markdownify ddgs pyyaml rich playwright`
