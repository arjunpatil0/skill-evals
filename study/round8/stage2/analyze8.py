"""Stage 2 preference analysis. python -I analyze8.py"""
import json, re, math, collections
key = json.load(open("key8.json"))["J1"]; words = json.load(open("words8.json"))
def read(p):
    d = {}
    for b in (1, 2):
        for l in open(f"judge_J1_pass{p}_b{b}.txt", encoding="utf-8"):
            m = re.match(r"\s*(Q\d+)\s*\|\s*([AB])\b", l)
            if m: d[m.group(1)] = m.group(2)
    return d
p1, p2 = read(1), read(2)
assert len(p1) == len(p2) == 120, (len(p1), len(p2))
def sign(w, l):
    n = w + l
    return 1.0 if n == 0 else min(1.0, 2 * sum(math.comb(n, i) for i in range(0, min(w, l) + 1)) / 2 ** n)
res = collections.defaultdict(lambda: [0, 0, 0]); longer = [0, 0]
for q, k in key.items():
    x, y = k["pair"]; first = k["pass1_A"]; second = y if first == x else x
    a1 = first if p1[q] == "A" else second          # pass 1: A = first
    a2 = second if p2[q] == "A" else first          # pass 2: A = second
    if a1 != a2: res[(x, y)][2] += 1; continue
    res[(x, y)][0 if a1 == x else 1] += 1
    longer[0] += words[a1] > words[a2 if False else (y if a1 == x else x)]; longer[1] += 1
print("pair: skill wins - other wins - flipped | sign p (two-sided)")
for (s, o), (w, l, f) in sorted(res.items(), key=lambda t: (t[0][1], t[0][0])):
    print(f"{s} vs {o}: {w}-{l} flipped {f}  p={sign(w, l):.4f}")
print("share of consistent picks going to the arm with more total words (by arm totals):", longer, round(longer[0] / longer[1], 3))
# by per-case word counts: words of the A/B texts shown in the pass-1 pref files (A = pass1_A arm)
cw = {}
for b in (1, 2):
    t = open(f"pref_J1_pass1_b{b}.md", encoding="utf-8").read()
    for m in re.finditer(r"^=== (Q\d+) ===\n.*?^--- ANALYSIS A ---\n(.*?)^--- ANALYSIS B ---\n(.*?)(?=^=== Q|\Z)", t, re.S | re.M):
        cw[m.group(1)] = (len(m.group(2).split()), len(m.group(3).split()))
lc = [0, 0]
for q, k in key.items():
    x, y = k["pair"]; first = k["pass1_A"]; second = y if first == x else x
    a1 = first if p1[q] == "A" else second; a2 = second if p2[q] == "A" else first
    if a1 != a2: continue
    wa, wb = cw[q]; chosen, other = (wa, wb) if a1 == first else (wb, wa)
    lc[0] += chosen > other; lc[1] += 1
print("share of consistent picks going to the longer answer for that case (by per-case word counts):", lc, round(lc[0] / lc[1], 3))
