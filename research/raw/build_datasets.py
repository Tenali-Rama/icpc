#!/usr/bin/env python3
"""Build research/data/problems.csv and topics_matrix.csv from scraped sources.

Sources:
- CodeChef rendered problem pages: research/raw/cc/<edition>_<slug>.md (statements)
- Problem-set PDFs -> text: research/raw/txt/*.txt
- Acceptance: CodeChef contest tables research/raw/cc/contest_*.md,
  amp2020 editorial 'No. of accepted solutions', kanpur2020 codemarshal scoreboard,
  kanpur2025 official ranklist PDF per-letter matrix.
"""
import csv, glob, os, re, sys, html as H

sys.path.insert(0, "tools/scripts")
from topics import TOPICS  # keyword cue lists

def classify(text, min_score=1):
    t = text.lower()
    scores = {tag: sum(1 for cue in cues if cue in t) for tag, cues in TOPICS.items()}
    tags = [k for k, v in sorted(scores.items(), key=lambda x: -x[1]) if v >= min_score]
    return tags[:4] if tags else ["unknown"]

def clean(t):
    return re.sub(r"\s+", " ", H.unescape(re.sub("<[^>]+>", "", t))).strip()

rows = []  # dicts

def add(contest, region, year, pos, title, url, text, accepts=None, solve_rate=None,
        teams=None, diff=None, source=""):
    topics = ";".join(classify(text)) if text else "unknown"
    if diff is None and accepts is not None and teams:
        r = accepts / teams
        diff = "easy" if r >= 0.45 else ("medium" if r >= 0.15 else "hard")
    rows.append(dict(contest=contest, region=region, year=year, position=pos, title=title,
                     url=url, topics=topics, accepted_solves=accepts or "",
                     solve_rate=solve_rate if solve_rate is not None else "",
                     difficulty=diff or "", source=source, teams=teams or ""))

def read(f):
    return open(f, encoding="utf-8", errors="replace").read()

# ---------------------------------------------------------------- CodeChef pages
cc_files = sorted(glob.glob("research/raw/cc/*.md"))
for f in cc_files:
    base = os.path.basename(f)[:-3]
    if base.startswith("contest_"):
        continue
    edition = base.rsplit("_", 1)[0]
    h = read(f)
    m = re.match(r"[^\n]*\n", h)
    t = re.search(r"^### ([A-Z]) - (.+)$", h, re.M)
    if t:
        letter, title = t.group(1), clean(t.group(2))
    else:
        t = re.search(r"^### ([^#\n]+?)\n", h, re.M)
        if not t:
            continue
        letter, title = "?", clean(t.group(1))
        if re.match(r"(?i)(input|output|sample|explanation|constraints)", title):
            continue
    # statement = from heading until '### Sample' or 'More Info'/'Contributors'
    seg = h[t.end():]
    seg = re.split(r"### Sample|### Explanation|More Info|### Contributors", seg)[0]
    text = clean(seg)
    url = None
    idx = list(csv.DictReader(open("research/raw/problems/_index2.csv")))
    for r in idx:
        if r["edition"] == edition and clean(r["title"]).lower() == title.lower():
            url = r.get("judge2") or r.get("judge_url") or None
    year = edition.rsplit("-", 1)[1]
    region = "amritapuri" if edition.startswith("amritapuri") else "kanpur"
    add(edition, region, year, letter, title, url or "", text, source=f)

# ---------------------------------------------------------------- CodeChef contest tables (accepts)
for f in glob.glob("research/raw/cc/contest_*.md"):
    base = os.path.basename(f)[:-3].replace("contest_", "")
    for m in re.finditer(r"\| \[(?:[A-Z] - )?([^\]]+)\]\(/%s/problems/(\w+)[^)]*\) \| \w+ \| (\d+) \| \[([\d.]+)\]" % base, read(f)):
        title, slug, acc, accrc = m.groups()
        title = clean(title)
        for r in rows:
            if r["contest"].split("-")[0] in ("amritapuri", "kanpur") and \
               r["title"].lower() == title.lower() and r["accepted_solves"] == "":
                r["accepted_solves"] = int(acc)
                r["solve_rate"] = float(accrc)
                r["source"] += f";{f}"
                break

# ---------------------------------------------------------------- PDF/TXT problem sets
def segments(txt, pat):
    ms = list(re.finditer(pat, txt, re.M))
    segs = []
    for i, m in enumerate(ms):
        end = ms[i + 1].start() if i + 1 < len(ms) else len(txt)
        segs.append((m, txt[m.start():end]))
    return segs

# amp2020: editorial with Problem N + title + accepted count
txt = read("research/raw/txt/amp2020_editorial.txt")
for m, seg in segments(txt, r"Problem (\d+)\n"):
    ls = [l.strip() for l in seg.splitlines() if l.strip()]
    title = clean(ls[1]) if len(ls) > 1 else f"Problem {m.group(1)}"
    am = re.search(r"No\. of accepted solutions:\s*(\d+)", seg)
    acc = int(am.group(1)) if am else None
    add("amritapuri-2020", "amritapuri", "2020", "?", title,
        "https://github.com/m-e-r-l-i-n/icpc-india (ICPC 2020 Amritapuri solutions PDF)",
        seg, accepts=acc, source="research/raw/pdf/amp2020_editorial.pdf")

# amp2024 & kanpur2024: 'Problem A' then title then Time limit
for edition, txtf in [("amritapuri-2024", "research/raw/txt/amp2024_problems.txt"),
                      ("kanpur-2024", "research/raw/txt/kanpur2024_problems.txt")]:
    txt = read(txtf)
    for m, seg in segments(txt, r"Problem ([A-Z])\n"):
        lines = [l.strip() for l in seg.splitlines() if l.strip()]
        title = clean(lines[1]) if len(lines) > 1 else ""
        region = edition.rsplit("-", 1)[0]
        year = edition.rsplit("-", 1)[1]
        slug = re.sub(r"[^A-Z]", "", title.upper())[:8]
        url = f"https://www.codechef.com/{'ICPCAMROS24' if edition=='amritapuri-2024' else 'ICPCKANRP24'}/problems/"
        add(edition, region, year, m.group(1), title, url, seg,
            source="research/raw/txt/" + os.path.basename(txtf))

# amp2025 / kanpur2023 / kanpur2025: 'B - Title'
for edition, txtf in [("amritapuri-2025", "research/raw/txt/amp2025_problems.txt"),
                      ("kanpur-2023", "research/raw/txt/kanpur2023_problems.txt"),
                      ("kanpur-2025", "research/raw/txt/kanpur2025_problems.txt")]:
    txt = read(txtf)
    for m, seg in segments(txt, r"^\s*([A-Z]) - (.+?)\s*$"):
        title = clean(m.group(2))
        region, year = edition.rsplit("-", 1)
        add(edition, region, year, m.group(1), title, "", seg,
            source="research/raw/txt/" + os.path.basename(txtf))

# kanpur2020: 'A. Title'
txt = read("research/raw/txt/kanpur2020_problems.txt")
for m, seg in segments(txt, r"^\s*([A-Z])\. (.+?)\s*$"):
    title = clean(m.group(2))
    add("kanpur-2020", "kanpur", "2020", m.group(1), title,
        "https://algo.codemarshal.org/contests/kanpur_2020", seg,
        source="research/raw/txt/kanpur2020_problems.txt")

# kanpur2022: 'Problem A' then title two lines below
txt = read("research/raw/txt/kanpur2022_problems.txt")
for m, seg in segments(txt, r"Problem ([A-Z])\n"):
    lines = [l.strip() for l in seg.splitlines() if l.strip()]
    title = clean(lines[1]) if len(lines) > 1 else ""
    add("kanpur-2022", "kanpur", "2022", m.group(1), title,
        "https://kanpur.indiaicpc.in/2025/docs/problems_2022.pdf", seg,
        source="research/raw/txt/kanpur2022_problems.txt")

# ---------------------------------------------------------------- amp2022 from editorial slides
txt = read("research/raw/txt/amp2022_editorial.txt")
SIDEBAR = ("Final Over Mex Median Longest strictly increasing sequence Knockout Miracles "
           "Rectangle Intersection No Enemy Make It Zero Finding the best possible partners "
           "Maximum Bitwise OR Minimal Increasing Graph Exam Requirements Talk That Walk That Walk")
TITLES22 = ["Final Over", "Mex Median", "Longest strictly increasing sequence", "Knockout",
            "Miracles", "Rectangle Intersection", "No Enemy", "Make It Zero",
            "Finding the best possible partners", "Maximum Bitwise OR",
            "Minimal Increasing Graph", "Exam Requirements", "Talk That Walk That Walk"]
slides = re.split(r"\d+ / 40", txt)
accum = {t: "" for t in TITLES22}
for sl in slides:
    m = re.match(r"\s*Problem\s*Discussion\s+(.*?)\s*(?:Problem|Solution)\b(.*)$", sl, re.S)
    if not m:
        continue
    head = re.sub(r"\s+", " ", m.group(1)).strip()
    title = next((t for t in sorted(TITLES22, key=len, reverse=True) if head.startswith(t)), None)
    if not title:
        continue
    body = m.group(2)
    body = body.replace("Final Over", "").replace("Mex Median", "").replace("Knockout", "")
    body = body.replace("Miracles", "").replace("No Enemy", "").replace("Make It Zero", "")
    for t in ("Miracles", "Rectangle", "Intersection", "Finding the", "best possible", "partners",
              "Minimal", "Increasing", "Graph", "Exam", "Requirements", "Talk", "That", "Walk",
              "Longest", "strictly", "sequence", "Maximum", "Bitwise OR", "Solution (continued)"):
        body = body.replace(t, " ")
    accum[title] += " " + clean(body)
for t in TITLES22:
    add("amritapuri-2022", "amritapuri", "2022", "?", t,
        "https://github.com/LeadingTheAbyss/ICPC-India-Regionals/blob/main/2022/Amritapuri%20Regionals/Editorial.pdf",
        accum[t], source="research/raw/txt/amp2022_editorial.txt")

# ---------------------------------------------------------------- kanpur2025 onsite accepts from ranklist PDF matrix
k25 = read("research/raw/standings/kanpur-2025_scoreboard_cb73db1744d5.pdf.txt")
letters = {}
for m, seg in segments(k25, r"^[A-Z] - (.+)$"):
    pass  # problems txt used instead
# count ticks per column
m = re.search(r"Rank\s+Institution\s+Team\s+Score\s+Time\s+Penalty\s+((?:[A-K]\s+)+)", k25)
cols = m.group(1).split() if m else []
counts = {c: 0 for c in cols}
team_rows = 0
for line in k25.splitlines():
    if "✔" in line:
        team_rows += 1
        marks = re.findall(r"✔|—", line)
        # align marks to columns (PDF may wrap; take marks count == len(cols))
        if len(marks) == len(cols):
            for c, mk in zip(cols, marks):
                if mk == "✔":
                    counts[c] += 1
print("kanpur2025 onsite tick columns:", cols, "rows:", team_rows, "counts:", counts)

# ---------------------------------------------------------------- kanpur2020 codemarshal per-problem accepts
cm = read("research/raw/standings/kanpur-2020_scoreboard_f57ca2a79f08.html")
hdr = re.findall(r'<th class="text-center">(\d+)/(\d+)</th>', cm)
if hdr:
    accepts = [int(a) for a, s in hdr]
    letters20 = [chr(ord("A") + i) for i in range(len(accepts))]
    # match kanpur-2020 rows by position
    for i, r in enumerate(rows):
        if r["contest"] == "kanpur-2020" and r["position"] and i < len(accepts):
            pass
    for r in rows:
        if r["contest"] == "kanpur-2020" and r["position"] in letters20:
            idx = letters20.index(r["position"])
            r["accepted_solves"] = accepts[idx]
            r["solve_rate"] = round(accepts[idx] / 295, 3)
            r["teams"] = 295
            r["source"] += ";codemarshal kanpur_2020 scoreboard header accepts/submissions; 295 teams (online round)"

# ---------------------------------------------------------------- kanpur2025 onsite counts onto rows
for r in rows:
    if r["contest"] == "kanpur-2025" and r["position"] in counts and counts.get(r["position"]):
        r["onsite_accepts"] = counts[r["position"]]
        r["accepted_solves"] = counts[r["position"]]
        r["teams"] = 101  # official onsite ranklist rows
        r["difficulty_basis"] = "onsite_accepts"

# ---------------------------------------------------------------- dedupe & merge rows
merged = {}
for r in rows:
    key = (r["contest"], re.sub(r"[^a-z0-9]", "", r["title"].lower()))
    if key in merged:
        m = merged[key]
        for f in ("accepted_solves", "solve_rate", "onsite_accepts", "teams"):
            if not m.get(f) and r.get(f):
                m[f] = r[f]
        if len(r.get("url", "")) > len(m.get("url", "")):
            m["url"] = r["url"]
        m["source"] += ";" + r["source"]
        # keep longer text: reclassify
        if len(m["topics"]) <= len(r["topics"]):
            pass
    else:
        merged[key] = r
rows = list(merged.values())
# drop junk titles not in archive index (when index exists for that edition)
idx = list(csv.DictReader(open("research/raw/problems/_index2.csv")))
have = {}
for r0 in idx:
    have.setdefault(r0["edition"], set()).add(re.sub(r"[^a-z0-9]", "", clean(r0["title"]).lower()))
rows = [r for r in rows if not have.get(r["contest"]) or
        re.sub(r"[^a-z0-9]", "", r["title"].lower()) in have[r["contest"]]]

# difficulty: onsite percentile within contest
from collections import defaultdict
byc = defaultdict(list)
for r in rows:
    if isinstance(r.get("accepted_solves"), int) and r.get("accepted_solves"):
        byc[r["contest"]].append(r)
for c, rs in byc.items():
    rs.sort(key=lambda x: -x["accepted_solves"])
    n = len(rs)
    for i, r in enumerate(rs):
        frac = i / max(n - 1, 1)
        onsite = r.get("source", "") and "ICPCAMROS" not in r["source"] and "RP25" not in r["source"]
        r["difficulty"] = "easy" if frac < 0.4 else ("medium" if frac < 0.7 else "hard")
        r["difficulty_basis"] = "mirror_rank" if not onsite else "onsite_accepts"

# ---------------------------------------------------------------- write CSVs
os.makedirs("research/data", exist_ok=True)
cols_csv = ["contest", "region", "year", "position", "title", "url", "topics",
            "accepted_solves", "solve_rate", "difficulty", "difficulty_basis", "teams", "onsite_accepts", "source"]
with open("research/data/problems.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols_csv, extrasaction="ignore")
    w.writeheader()
    for r in rows:
        w.writerow(r)

# topics matrix
from collections import Counter
tm = {}
for r in rows:
    for t in r["topics"].split(";"):
        key = (r["region"], r["year"], t)
        tm[key] = tm.get(key, 0) + 1
with open("research/data/topics_matrix.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["region", "year", "topic", "count"])
    for (rg, yr, t), c in sorted(tm.items()):
        w.writerow([rg, yr, t, c])

print(len(rows), "problems written")
