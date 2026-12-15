"""Compare external re-score labels with the Stage 2c labels. python -I compare_rescore.py"""
import json, math, collections, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
P = ".."
ref = {**json.load(open(P + "/scores_anywhere_batch1.json")), **json.load(open(P + "/scores_anywhere_batch2.json"))}
ref = {i: v["label"] for i, v in ref.items()}
ext = json.load(open("external_labels.json"))
mp = json.load(open(P + "/MAPPING_do_not_show_scorer.json"))
L = ["yes", "partly", "no"]
ids = sorted(ref)
assert ids == sorted(ext) == sorted(mp) and len(ids) == 100
assert set(ref.values()) | set(ext.values()) <= set(L)
def kappa(a, b, cats, w):
    n = len(a); k = len(cats); ix = {c: i for i, c in enumerate(cats)}
    o = [[0] * k for _ in range(k)]
    for x, y in zip(a, b): o[ix[x]][ix[y]] += 1
    r = [sum(row) for row in o]; c = [sum(o[i][j] for i in range(k)) for j in range(k)]
    num = sum(w(i, j, k) * o[i][j] for i in range(k) for j in range(k))
    den = sum(w(i, j, k) * r[i] * c[j] / n for i in range(k) for j in range(k))
    return 1 - num / den
unw = lambda i, j, k: 0 if i == j else 1
lin = lambda i, j, k: abs(i - j) / (k - 1)
a = [ref[i] for i in ids]; b = [ext[i] for i in ids]
print(f"exact agreement {sum(x == y for x, y in zip(a, b))}/100")
print(f"Cohen kappa unweighted {kappa(a, b, L, unw):.4f}; linear-weighted {kappa(a, b, L, lin):.4f}")
ba = [x == "yes" for x in a]; bb = [x == "yes" for x in b]
print(f"binary yes vs not-yes agreement {sum(x == y for x, y in zip(ba, bb))}/100, kappa {kappa(ba, bb, [True, False], unw):.4f}")
print("\nconfusion (rows = Stage 2c labels, cols = external)")
print("        " + " ".join(f"{c:>6}" for c in L))
for r in L: print(f"{r:>7} " + " ".join(f"{sum(ref[i] == r and ext[i] == c for i in ids):>6}" for c in L))
print("\nexternal labels per arm (yes/partly/no); Stage 2c in brackets")
ARMS = ["plain", "rt", "fp", "pm", "long"]
for arm in ARMS:
    m = [i for i in ids if mp[i]["arm"] == arm]
    ce = collections.Counter(ext[i] for i in m); cr = collections.Counter(ref[i] for i in m)
    print(f"{arm:6} {ce['yes']}/{ce['partly']}/{ce['no']}  [{cr['yes']}/{cr['partly']}/{cr['no']}]")
dis = [i for i in ids if ref[i] != ext[i]]
print(f"\n{len(dis)} disagreements; adjacent (differ by one step): {sum(abs(L.index(ref[i]) - L.index(ext[i])) == 1 for i in dis)}")
for i in dis: print(f"  {i} {mp[i]['case']}/{mp[i]['arm']}: stage2c={ref[i]} external={ext[i]}")
# sign tests, logic from analyze_stage2c.py
A = {(mp[i]["case"], mp[i]["arm"]): ext[i] for i in ids}
cases = sorted({c for c, _ in A}, key=lambda s: int(s[1:]))
def sign(w, l):
    n = w + l
    return 1.0 if n == 0 else min(1.0, 2 * sum(math.comb(n, i) for i in range(min(w, l) + 1)) / 2 ** n)
def holm(ps):
    o = sorted(range(len(ps)), key=lambda i: ps[i]); out = [0] * len(ps); m = 0
    for r, i in enumerate(o): m = max(m, min(1, (len(ps) - r) * ps[i])); out[i] = m
    return out
print("\nCONFIRMATORY paired sign tests vs plain, external labels, hit = yes (two-sided exact, Holm over 3)")
rows = []
for s in ["rt", "fp", "pm"]:
    w = sum(A[(n, s)] == "yes" and A[(n, "plain")] != "yes" for n in cases)
    l = sum(A[(n, "plain")] == "yes" and A[(n, s)] != "yes" for n in cases)
    rows.append((s, w, l, sign(w, l)))
for (s, w, l, p), h in zip(rows, holm([r[3] for r in rows])):
    print(f"{s} vs plain: wins {w} losses {l} ties {20 - w - l} p={p:.3f} holm={h:.3f}")
