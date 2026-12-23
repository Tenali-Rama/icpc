#!/usr/bin/env python3
"""ICPC research helpers: discover & download past problem sets, standings, editorials.

Sources covered:
  - ICPC official archive: https://icpc.global/worldfinals/problems (World Finals PDFs)
  - Problem Archive:        https://www.problemarchive.org/ (regional problem sets)
  - Codeforces gyms:        https://codeforces.com/gyms  (mirror contests w/ judge)
  - Kattis ICPC archive:    https://open.kattis.com/    (solvable versions)

Usage:
  python icpc_sources.py                    # print curated source list
  python icpc_sources.py --scrape <page_url> # extract all PDF/zip links from a page
  python icpc_sources.py --download <url>   # download to tools/output/
"""
import argparse
import sys
from pathlib import Path
from urllib.parse import urljoin

import httpx
from bs4 import BeautifulSoup

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126.0 Safari/537.36"
OUT = Path(__file__).resolve().parent.parent / "output"

CURATED = [
    ("ICPC World Finals problem sets (official)", "https://icpc.global/worldfinals/problems"),
    ("ICPC global site — regionals & finals info", "https://icpc.global/"),
    ("Problem Archive (regional PDF sets, 1990s-present)", "https://www.problemarchive.org/"),
    ("Codeforces gym (searchable past-contest mirrors)", "https://codeforces.com/gyms"),
    ("Kattis (ICPC problems with online judge)", "https://open.kattis.com/courses"),
    ("ICPC news / results", "https://icpc.global/ICPCIDynamic/ViewRegionalResults"),
    ("CSES problem set (algo practice aligned with ICPC topics)", "https://cses.fi/problemset/"),
]


def links_from_page(url: str, exts=(".pdf", ".zip", ".tar.gz")) -> list[tuple[str, str]]:
    try:
        r = httpx.get(url, follow_redirects=True, timeout=30, headers={"User-Agent": UA})
        r.raise_for_status()
    except Exception as e:
        print(f"[error fetching {url}: {e}]", file=sys.stderr)
        return []
    soup = BeautifulSoup(r.text, "lxml")
    found = []
    for a in soup.find_all("a", href=True):
        href = urljoin(url, a["href"])
        if any(ext in href.lower() for ext in exts):
            found.append((a.get_text(strip=True)[:80], href))
    return sorted(set(found), key=lambda x: x[1])


def download(url: str) -> str:
    OUT.mkdir(parents=True, exist_ok=True)
    fname = url.rstrip("/").split("/")[-1].split("?")[0] or "download.bin"
    dest = OUT / fname
    with httpx.stream("GET", url, follow_redirects=True, timeout=120,
                      headers={"User-Agent": UA}) as r:
        r.raise_for_status()
        with open(dest, "wb") as f:
            for chunk in r.iter_bytes(65536):
                f.write(chunk)
    return str(dest)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--scrape", metavar="URL", help="list document links on a page")
    ap.add_argument("--download", metavar="URL", help="download a file to tools/output/")
    args = ap.parse_args()

    if args.scrape:
        for text, href in links_from_page(args.scrape):
            print(f"{text}\n  {href}")
    elif args.download:
        print(download(args.download))
    else:
        for name, url in CURATED:
            print(f"- {name}\n  {url}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
