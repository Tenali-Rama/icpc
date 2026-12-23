#!/usr/bin/env python3
"""Render a JS-heavy page to markdown using headless Chromium (Playwright).

Use when fetch_url.py's direct+jina path fails or content is JS-rendered.

Usage:
  python render_js.py <url> [--wait 3000] [--out FILE] [--screenshot FILE.png]
"""
import argparse
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright
from markdownify import markdownify as md


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument("--wait", type=int, default=3000, help="ms to wait after load")
    ap.add_argument("--out")
    ap.add_argument("--screenshot")
    args = ap.parse_args()

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(args.url, timeout=60000, wait_until="domcontentloaded")
        page.wait_for_timeout(args.wait)
        html = page.content()
        if args.screenshot:
            page.screenshot(path=args.screenshot, full_page=True)
        browser.close()

    text = md(html, heading_style="ATX")
    if args.out:
        Path(args.out).write_text(text, encoding="utf-8")
        sys.stderr.write(f"[saved to {args.out}]\n")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
