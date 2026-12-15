"""Stage 1: non-Claude judges on round 7 pairs. Usage: python -I analyze_stage1.py G1L [Q1 ...]"""
import json, os, re, sys
from math import comb, sqrt
R7 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "bedrock-eval", "round7") + "/"
KEY = json.load(open(R7 + "key7.json"))
def sign(w, l):
    n = w + l
    return 1.0 if n == 0 else min(1, 2 * sum(comb(n, i) for i in range(min(w, l) + 1)) / 2**n)
def wilson(k, n, z=1.96):
    if n == 0: return (0, 0)
    p = k / n; d = 1 + z*z/n; c = p + z*z/(2*n); h = z*sqrt(p*(1-p)/n + z*z/(4*n*n))
    return ((c-h)/d, (c+h)/d)
# word counts of A and B in each pass file
WORDS = {}
for j in ("J1", "J2"):
    for p in (1, 2):
        for b in (1, 2):
            t = open(R7 + f"pref_{j}_pass{p}_b{b}.md", encoding="utf-8").read()
            for m in re.finditer(r"=== (Q\d+) ===\n(.*?)(?=\n=== Q\d+ ===|\Z)", t, flags=re.S):
                a = re.search(r"--- ANALYSIS A ---\n(.*?)\n--- ANALYSIS B ---\n(.*)", m.group(2), flags=re.S)
                WORDS[(j, p, m.group(1))] = (len(a.group(1).split()), len(a.group(2).split()))
def load(judge):
    d = {}
    for l in open("judge_log.jsonl", encoding="utf-8"):
        r = json.loads(l)
        if r["judge"] != judge: continue
        m = re.search(r"ANSWER:\s*([AB])", r["reply"])
        if m: d[(r["set"], r["pass"], r["q"])] = m.group(1)
    return d
for judge in sys.argv[1:]:
    d = load(judge); res = {}; longer = [0, 0]; agree_n = 0
    for (j, p, q), pick in d.items():
        if p != 1 or (j, 2, q) not in d: continue
        k = KEY[j][q]; x, y = k["pair"]; first = k["pass1_A"]; second = y if first == x else x
        p1 = first if pick == "A" else second
        p2 = second if d[(j, 2, q)] == "A" else first
        key = (j, tuple(k["pair"]))
        if p1 != p2: res.setdefault(key, [0, 0, 0])[2] += 1; continue
        o = y if p1 == x else x
        res.setdefault(key, [0, 0, 0])[0 if p1 == x else 1] += 1
        wa, wb = WORDS[(j, 1, q)]; w = {first: wa, second: wb}
        if w[p1] != w[o]: longer[0 if w[p1] > w[o] else 1] += 1
    print(f"== {judge}: {len(d)} calls")
    for key, (w, l, f) in sorted(res.items()): print(" ", key, "pair[0] wins", w, "pair[1] wins", l, "flips", f, "p", round(sign(w, l), 4))
    n = sum(longer); lo, hi = wilson(longer[0], n)
    print(f"  longer answer chosen {longer[0]}/{n} = {longer[0]/max(n,1):.2f}  Wilson95 [{lo:.2f},{hi:.2f}]")
