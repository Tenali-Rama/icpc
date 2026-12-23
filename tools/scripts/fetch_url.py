#!/usr/bin/env python3
"""Fetch a URL as clean markdown for LLM consumption.

Strategy:
  1. Direct fetch -> trafilatura extraction (fast, works for articles).
  2. Fallback: r.jina.ai reader proxy (handles JS-heavy pages, PDFs, paywalls-lite).

Usage:
  python fetch_url.py <url> [--raw] [--out FILE]
    --raw   return unprocessed HTML/text instead of extracted markdown
"""
import argparse
import sys
from pathlib import Path

import httpx

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"


def direct(url: str, raw: bool) -> str:
    r = httpx.get(url, follow_redirects=True, timeout=30, headers={"User-Agent": UA})
    r.raise_for_status()
    if raw:
        return r.text
    import trafilatura
    md = trafilatura.extract(r.text, include_links=True, include_images=True,
                             output_format="markdown", url=url)
    return md or ""


def via_jina(url: str) -> str:
    r = httpx.get(f"https://r.jina.ai/{url}", follow_redirects=True, timeout=60)
    r.raise_for_status()
    return r.text


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument("--raw", action="store_true")
    ap.add_argument("--out", help="write result to file instead of stdout")
    args = ap.parse_args()

    text, method = "", ""
    try:
        text = direct(args.url, args.raw)
        method = "direct"
    except Exception as e:
        sys.stderr.write(f"[direct failed: {e}]\n")
    if not text or len(text.strip()) < 200:
        try:
            text = via_jina(args.url)
            method = "jina"
        except Exception as e:
            sys.stderr.write(f"[jina failed: {e}]\n")
    if not text:
        return 1

    sys.stderr.write(f"[fetched via {method}: {len(text)} chars]\n")
    if args.out:
        Path(args.out).write_text(text, encoding="utf-8")
        sys.stderr.write(f"[saved to {args.out}]\n")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
