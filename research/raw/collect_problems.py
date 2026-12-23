#!/usr/bin/env python3
"""Extract problem entries (title, hash, judge url) from archive problemset pages,
download each archive problem page (statement copy) into research/raw/problems/."""
import re, subprocess, pathlib, time, csv, html as H

BASE = "https://icpc-contest-archive.github.io/contests"
OUT = pathlib.Path("research/raw/problems"); OUT.mkdir(exist_ok=True)

def curl(url, tries=3):
    for i in range(tries):
        r = subprocess.run(["curl", "-sL", "--max-time", "60", url], capture_output=True)
        if r.stdout and b"<html" in r.stdout.lower():
            return r.stdout.decode("utf-8", errors="replace")
        time.sleep(2 * (i + 1))
    return ""

editions = ["amritapuri-2019","amritapuri-2020","amritapuri-2021","amritapuri-2022",
            "amritapuri-2023","amritapuri-2024","amritapuri-2025",
            "kanpur-2019","kanpur-2020","kanpur-2021","kanpur-2022","kanpur-2023",
            "kanpur-2024","kanpur-2025"]

rows = []
for ed in editions:
    h = curl(f"{BASE}/problemset/{ed}.html")
    if len(h) == 9379:  # empty stub
        print(ed, ": no problemset page"); continue
    for m in re.finditer(r'<td class="letter">(.*?)</td><td><span class="u"[^>]*data-l="([^"]*)"><a href="\.\./problem/(p-[a-f0-9]+)\.html">.*?</td><td>.*?(?:<a class="jl j-(\w+)" href="\.\./source/([a-f0-9]+)/index\.html" title="([^"]*)"|<a href="(\.\./source/[a-f0-9]+/index\.html)" title="([^"]*)")?', h, re.S):
        g = m.groups(); letter, title, phash, judge, jsrc, t1, t2 = g[0], g[1], g[2], g[3], None, g[5] if len(g)>5 else "", g[7] if len(g)>7 else ""
        jurl = ""
        tm = re.search(r"(https?://[^\s:]+)", judge or t1 or t2 or "")
        if tm: jurl = tm.group(1)
        rows.append([ed, letter.strip(), H.unescape(title), phash, jurl])
        f = OUT / f"{ed}_{phash}.html"
        if not f.exists():
            data = curl(f"{BASE}/problem/{phash}.html")
            f.write_text(data); time.sleep(0.5)
    print(ed, "collected")

with open("research/raw/problems/_index.csv", "w", newline="") as f:
    csv.writer(f).writerows([["edition","letter","title","phash","judge_url"], *rows])
print(len(rows), "problems indexed")
