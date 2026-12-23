#!/usr/bin/env python3
"""Find standings source copies for each contest and download the replay HTML."""
import re, subprocess, pathlib, time

BASE = "https://icpc-contest-archive.github.io/contests"
OUT = pathlib.Path("research/raw/standings"); OUT.mkdir(exist_ok=True)

def curl(url, tries=4, binary=False):
    for i in range(tries):
        r = subprocess.run(["curl", "-sL", "--max-time", "90", url], capture_output=True)
        out = r.stdout
        ok = (out[:4] == b"%PDF") if binary else (out and b"<html" in out.lower())
        if ok:
            return out if binary else out.decode("utf-8", errors="replace")
        time.sleep(2 * (i + 1))
    return out if binary else out.decode("utf-8", errors="replace")

contests = ["amritapuri-2019","amritapuri-2020","amritapuri-2021","amritapuri-2022",
            "amritapuri-2023","amritapuri-2024","amritapuri-2025",
            "kanpur-2019","kanpur-2020","kanpur-2021","kanpur-2022","kanpur-2023",
            "kanpur-2024","kanpur-2025"]

import csv
rows = []
for c in contests:
    html = curl(f"{BASE}/contest/{c}.html")
    time.sleep(1)
    for m in re.finditer(r'data-v="(standings|scoreboard|winners?)" data-of="([^"]+)"><span class="chip">\1</span></span></td><td class="url"><a href="\.\./source/([a-f0-9]+)/index\.html"', html):
        typ, url, h = m.groups()
        sp = curl(f"{BASE}/source/{h}/index.html")
        time.sleep(1)
        rm = re.search(r'href="([^"]*replay[^"]+)"', sp)
        replay = ""
        if rm:
            replay = rm.group(1)
            if replay.startswith("../"):
                # resolve relative to /contests/source/HASH/
                replay = "https://icpc-contest-archive.github.io/contests/" + replay[3:]
        n = data = 0
        if replay:
            data = curl(replay, binary=True)
            n = len(data)
            time.sleep(1)
            ext = ".pdf" if data[:4] == b"%PDF" else ".html"
            (OUT / f"{c}_{typ}_{h}{ext}").write_bytes(data)
        rows.append([c, typ, url, replay, h, n])
        print(c, typ, url[:75], "| saved:", n)

with open(OUT / "_sources.csv", "w", newline="") as f:
    csv.writer(f).writerows([["contest","type","url","replay","source_hash","bytes"], *rows])
