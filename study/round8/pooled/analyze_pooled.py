"""Pooled 39-plan analysis (Study 1 = round 7, Study 2 = stage2). Read-only. Run: python -I analyze_pooled.py"""
import json, math, os, re, collections
H = os.path.dirname(os.path.abspath(__file__))
R7 = os.path.join(H, "..", "..", "bedrock-eval", "round7") + os.sep
S2 = os.path.join(H, "..", "stage2") + os.sep
ARMS = ["plain", "rt", "fp", "pm", "long"]; SK = ["rt", "fp", "pm"]
NAME = {"plain": "plain", "rt": "RedTeam", "fp": "FirstPrinciples", "pm": "premortem", "long": "long no-method"}

def sign(w, l):
    n = w + l
    return 1.0 if n == 0 else min(1.0, 2 * sum(math.comb(n, i) for i in range(min(w, l) + 1)) / 2 ** n)
def holm(ps):
    o = sorted(range(len(ps)), key=lambda i: ps[i]); out = [0] * len(ps); m = 0
    for r, i in enumerate(o): m = max(m, min(1, (len(ps) - r) * ps[i])); out[i] = m
    return out

# ---- outcome: {case: {arm: points}}, {case: {arm: rubric hit}}
def outcome1():
    key = json.load(open(R7 + "key7.json"))["outcome"]; pts = {}
    for l in open(R7 + "judge_outcome.txt", encoding="utf-8"):
        m = re.match(r"^([CR]\d+)\s*\|\s*([VWXYZ])\s*\|\s*([0-3])", l.strip())
        if m: pts.setdefault(m[1], {})[key[m[1]][m[2]]] = int(m[3])
    return pts
def outcome2():
    key = json.load(open(S2 + "key8.json"))["outcome"]; sc = json.load(open(S2 + "scores_sonnet.json")); pts, hit = {}, {}
    for n, d in key.items():
        for L, a in d.items():
            x = sc[n][L]; hit.setdefault(n, {})[a] = x["score"] >= 2
            pts.setdefault(n, {})[a] = (4 - x["rank"]) if x["score"] >= 2 and x["rank"] else 0  # rank-weighted 3/2/1
    return pts, hit
O1 = outcome1(); O2, HIT2 = outcome2()
# Study 1 has one 0-3 rank-weighted score per answer; hit = score>=2 (assumption, see RESULTS)
HIT1 = {c: {a: v >= 2 for a, v in d.items()} for c, d in O1.items()}
assert len(O1) == 19 and len(O2) == 20 and len(O1) + len(O2) == 39
for O in (O1, O2): assert all(set(d) == set(ARMS) for d in O.values())
for a in ARMS: assert sum(a in d for d in list(O1.values()) + list(O2.values())) == 39  # 39 answers per arm
OUT = {"S1": O1, "S2": O2, "pooled": {**O1, **O2}}; assert len(OUT["pooled"]) == 39
HITS = {"S1": HIT1, "S2": HIT2, "pooled": {**HIT1, **HIT2}}
print("== OUTCOME points / hits (max S1 57, S2 60, pooled 117)")
for scope in ("S1", "S2", "pooled"):
    print(scope, {a: (sum(d[a] for d in OUT[scope].values()), sum(d[a] for d in HITS[scope].values())) for a in ARMS})
def cmp(scope, a, b):
    d = OUT[scope]; w = sum(c[a] > c[b] for c in d.values()); l = sum(c[a] < c[b] for c in d.values())
    return w, l, len(d) - w - l, sign(w, l), sum(c[a] - c[b] for c in d.values())
for b in ("plain", "long"):
    print(f"-- skill vs {b} (case-level points; wins, losses, ties, p, point diff)")
    for scope in ("S1", "S2", "pooled"):
        rows = [cmp(scope, s, b) for s in SK] + ([cmp(scope, "long", "plain")] if b == "plain" else [])
        hs = holm([r[3] for r in rows[:3]])
        for i, r in enumerate(rows): print(scope, (SK + ["long"])[i], r[:3], f"p={r[3]:.4f}", f"diff={r[4]:+d}", f"holm={hs[i]:.4f}" if i < 3 else "")

# ---- preference
def parse_pref(base, prefix, key, nq):
    """returns {q: (winner_arm or None, loser_arm, pair, chosen_words, other_words)}"""
    def picks(p):
        d = {}
        for b in (1, 2):
            for l in open(base + f"{prefix}_pass{p}_b{b}.txt", encoding="utf-8"):
                m = re.match(r"\s*(Q\d+)\s*\|\s*([AB])\b", l)
                if m: d[m.group(1)] = m.group(2)
        return d
    p1, p2 = picks(1), picks(2); assert len(p1) == len(p2) == nq, (len(p1), len(p2))
    cw = {}
    for b in (1, 2):
        t = open(base + f"pref_J1_pass1_b{b}.md", encoding="utf-8").read()
        for m in re.finditer(r"^=== (Q\d+) ===\n.*?^--- ANALYSIS A ---\n(.*?)^--- ANALYSIS B ---\n(.*?)(?=^=== Q|\Z)", t, re.S | re.M):
            cw[m.group(1)] = (len(m.group(2).split()), len(m.group(3).split()))
    assert len(cw) == nq
    out = {}
    for q, k in key.items():
        x, y = k["pair"]; first = k["pass1_A"]; second = y if first == x else x
        a1 = first if p1[q] == "A" else second; a2 = second if p2[q] == "A" else first
        wa, wb = cw[q]; w = {first: wa, second: wb}
        out[q] = (a1 if a1 == a2 else None, (x, y), w)
    return out
P1 = parse_pref(R7, "judge_J1", json.load(open(R7 + "key7.json"))["J1"], 114)
P2 = parse_pref(S2, "judge_J1", json.load(open(S2 + "key8.json"))["J1"], 120)
def tally(P):
    t = collections.defaultdict(lambda: [0, 0, 0]); lg = [0, 0]
    for q, (win, (x, y), w) in P.items():
        if y not in ("plain", "long") or x not in SK: continue  # excludes bedrock pairs (Study 1 extra arm), none expected in J1
        if win is None: t[(x, y)][2] += 1; continue
        t[(x, y)][0 if win == x else 1] += 1
        o = y if win == x else x
        if w[win] != w[o]: lg[1] += 1; lg[0] += w[win] > w[o]
    return t, lg
T1, L1 = tally(P1); T2, L2 = tally(P2)
print("\n== PREFERENCE (J1 Sonnet, consistent picks; skill wins, other wins, flips)")
print("Study 1 pairs in J1 key:", sorted({v[1] for v in P1.values()}), "n=", len(P1), "; Study 2 n=", len(P2))
fam = {}
for o in ("plain", "long"):
    rows = []
    for s in SK:
        a, b = T1[(s, o)], T2[(s, o)]; pw, pl = a[0] + b[0], a[1] + b[1]; rows.append((s, a, b, (pw, pl, a[2] + b[2]), sign(pw, pl)))
    hs = holm([r[4] for r in rows])
    for r, h in zip(rows, hs):
        print(f"{r[0]} vs {o}: S1 {r[1][0]}-{r[1][1]} (flips {r[1][2]}) p={sign(*r[1][:2]):.4g} | S2 {r[2][0]}-{r[2][1]} (flips {r[2][2]}) p={sign(*r[2][:2]):.4g} | pooled {r[3][0]}-{r[3][1]} (flips {r[3][2]}) p={r[4]:.4g} holm={h:.4g}")
        fam[(r[0], o)] = (r[1], r[2], r[3], r[4], h)
for n, L in (("Study 1", L1), ("Study 2", L2), ("pooled", [L1[0] + L2[0], L1[1] + L2[1]])):
    print(f"longer answer chosen, {n}: {L[0]}/{L[1]} = {L[0]/L[1]:.3f}")
# pooled decision rules
print("\n== DECISION RULES (pooled / S1 / S2)")
for scope, tt in (("pooled", None), ("S1", T1), ("S2", T2)):
    dec = {}
    for s in SK:
        if tt is None: vp = [fam[(s, "plain")][2][0], fam[(s, "plain")][2][1]]; vl = [fam[(s, "long")][2][0], fam[(s, "long")][2][1]]
        else: vp, vl = tt[(s, "plain")][:2], tt[(s, "long")][:2]
        c = cmp(scope, s, "plain"); beat = c[4] >= 3 and c[0] > c[1]
        look = vp[0] > vp[1] and sign(*vp) < .05 and not beat
        beyond = vl[0] > vl[1] and sign(*vl) < .05
        dec[s] = (look, beyond)
    print(scope, dec, "headline (look & not beyond for >=2/3):", sum(l and not b for l, b in dec.values()) >= 2)
