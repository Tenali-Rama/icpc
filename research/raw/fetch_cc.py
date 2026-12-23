#!/usr/bin/env python3
"""Render CodeChef problem pages (statements) for problems with judge links."""
import csv, subprocess, pathlib, re, time, sys

rows = list(csv.DictReader(open("research/raw/problems/_index2.csv")))
OUT = pathlib.Path("research/raw/cc"); OUT.mkdir(exist_ok=True)
todo = [r for r in rows if r.get("judge2") and "codechef.com/problems/" in r["judge2"]]
print(len(todo), "to render", flush=True)
for i, r in enumerate(todo):
    slug = r["judge2"].rstrip("/").split("/")[-1]
    f = OUT / f"{r['edition']}_{slug}.md"
    if f.exists() and f.stat().st_size > 2000:
        continue
    print(i, r["edition"], slug, flush=True)
    subprocess.run([sys.executable, "tools/scripts/render_js.py", r["judge2"], "--out", str(f)],
                   capture_output=True)
    time.sleep(1)
print("done")
