#!/usr/bin/env python3
"""Parse all downloaded standings files into research/data/standings.csv (tidy rows)."""
import csv, glob, os, re, subprocess, html as H

os.makedirs("research/data", exist_ok=True)
OUT = csv.writer(open("research/data/standings.csv", "w", newline=""))
OUT.writerow(["region", "year", "rank", "team", "institution", "solved", "penalty", "source_url", "source_file"])

def region_year(fname):
    c = os.path.basename(fname).split("_standings")[0].split("_scoreboard")[0]
    region, year = c.rsplit("-", 1)
    return region, year

def source_url(path):
    head = open(path, encoding="utf-8", errors="replace").read(4000)
    m = re.search(r'archived copy of <a href="([^"]+)"', head)
    if m: return m.group(1)
    m = re.search(r'<link rel="canonical" href="([^"]+)"', head)
    return m.group(1) if m else ""

def strip(t): return re.sub(r"\s+", " ", H.unescape(re.sub("<[^>]+>", "", t))).strip()

def parse_icpc_global(html):
    rows = []
    for tr in re.findall(r"<tr>(.*?)</tr>", html, re.S):
        tds = [strip(td) for td in re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)]
        if len(tds) >= 5 and tds[0].isdigit():
            try: solved = int(tds[3])
            except ValueError: continue
            rows.append((int(tds[0]), tds[1], tds[2], solved, tds[4]))
    return rows

def parse_kanpur2022(html):  # rank, solved, penalty, team, inst
    rows = []
    for tr in re.findall(r"<tr>(.*?)</tr>", html, re.S):
        tds = [strip(td) for td in re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)]
        if len(tds) >= 5 and tds[0].isdigit():
            try:
                solved = int(tds[1]); pen = int(tds[2])
            except ValueError: continue
            rows.append((int(tds[0]), tds[3], tds[4], solved, pen))
    return rows

def parse_kanpur2024(html):  # rank, team, inst, solved, time, ...
    rows = []
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", html, re.S):
        tds = [strip(td) for td in re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)]
        if len(tds) >= 5 and tds[0].isdigit():
            try:
                solved = int(tds[3]); pen = int(tds[4])
            except ValueError: continue
            rows.append((int(tds[0]), tds[1], tds[2], solved, pen))
    return rows

def parse_codemarshal(html):
    """kanpur-2020 scoreboard: #, Name, ..., per-problem cells 'tries (time)'.
    First numeric column after the name block = solved, then time."""
    rows = []
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", html, re.S):
        tds = [strip(td) for td in re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)]
        if len(tds) < 5: continue
        if not tds[0].isdigit(): continue
        name = tds[1]
        m = re.match(r"(.+?) \[ (.+?) \]", name)
        team, inst = (m.group(1), m.group(2)) if m else (name, "")
        nums = [t for t in tds[2:] if re.match(r"^\d+ \(\d+\)$|^\d+$", t)]
        if len(nums) >= 2:
            try: rows.append((int(tds[0]), team, inst, int(nums[0].split()[0]), nums[1]))
            except ValueError: pass
    return rows

written = 0
counts = {}
for f in sorted(glob.glob("research/raw/standings/*.html")):
    region, year = region_year(f)
    if "winners" in f: continue
    html = open(f, encoding="utf-8", errors="replace").read()
    for name, fn in [("icpc_global", parse_icpc_global), ("kanpur2022", parse_kanpur2022),
                     ("kanpur2024", parse_kanpur2024), ("codemarshal", parse_codemarshal)]:
        rows = fn(html)
        if len(rows) >= 10:
            url = source_url(f)
            for rank, team, inst, solved, pen in rows:
                OUT.writerow([region, year, rank, team, inst, solved, pen, url, f])
            written += len(rows)
            counts[f] = (name, len(rows))
            print(f"{os.path.basename(f)}: {name} {len(rows)} rows")
            break
    else:
        print(f"{os.path.basename(f)}: NO PARSE — inspect manually")

print("total rows:", written)
for f,(n,k) in counts.items(): pass

# PDFs: quick text dump for manual parsing
for f in sorted(glob.glob("research/raw/standings/*.pdf")):
    txt = f + ".txt"
    subprocess.run(["pdftotext", "-layout", f, txt], check=True)
    head = open(txt, encoding="utf-8", errors="replace").read().splitlines()[:12]
    print("== PDF", os.path.basename(f))
    print("\n".join(head))
