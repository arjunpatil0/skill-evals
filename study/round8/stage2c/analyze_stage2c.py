"""Stage 2c: sealed cause named anywhere in the answer vs top-3. python -I analyze_stage2c.py"""
import json, math, collections, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
lab = {**json.load(open("scores_anywhere_batch1.json")), **json.load(open("scores_anywhere_batch2.json"))}
mp = json.load(open("MAPPING_do_not_show_scorer.json"))
key = json.load(open("../stage2/key8.json"))["outcome"]; sc = json.load(open("../stage2/scores_sonnet.json"))
ARMS = ["plain", "rt", "fp", "pm", "long"]; SK = ["rt", "fp", "pm"]
assert len(lab) == 100 and set(lab) == set(mp), (len(lab), len(mp))
assert all(v["label"] in ("yes", "partly", "no") for v in lab.values())
assert len({v["case"] for v in mp.values()}) == 20 and {v["arm"] for v in mp.values()} == set(ARMS)
assert all(sum(v["arm"] == a for v in mp.values()) == 20 for a in ARMS)
A, T, Q = {}, {}, {}   # (case,arm) -> label / top3 score / quote
for i, v in mp.items():
    A[(v["case"], v["arm"])] = lab[i]["label"]; Q[(v["case"], v["arm"])] = (i, lab[i].get("quote"))
assert len(A) == 100
for n, d in key.items():
    for L, a in d.items(): T[(n, a)] = sc[n][L]["score"]
assert set(T) == set(A)
cases = sorted({c for c, _ in A}, key=lambda s: int(s[1:]))
print("per arm: yes/partly/no | anywhere-hit(yes) | top3-hit (rubric>=2)")
top3 = {}
for a in ARMS:
    c = collections.Counter(A[(n, a)] for n in cases); top3[a] = sum(T[(n, a)] >= 2 for n in cases)
    print(f"{a:6} {c['yes']}/{c['partly']}/{c['no']} | {c['yes']}/20={c['yes']/20:.0%} | {top3[a]}/20={top3[a]/20:.0%}")
print("top3 hits by arm", top3, "(paper table: long 8, fp 9, plain 8, pm 6, rt 8)")
print("\nfound-then-buried (anywhere=yes): top3<2 | top3>=2")
for a in ARMS:
    y = [n for n in cases if A[(n, a)] == "yes"]
    print(f"{a:6} {sum(T[(n,a)]<2 for n in y)} | {sum(T[(n,a)]>=2 for n in y)}")
print("anywhere not yes but top3>=2 (contradiction check):",
      [(n, a, A[(n, a)]) for n in cases for a in ARMS if T[(n, a)] >= 2 and A[(n, a)] != "yes"])
def sign(w, l):
    n = w + l
    return 1.0 if n == 0 else min(1.0, 2 * sum(math.comb(n, i) for i in range(min(w, l) + 1)) / 2 ** n)
def holm(ps):
    o = sorted(range(len(ps)), key=lambda i: ps[i]); out = [0] * len(ps); m = 0
    for r, i in enumerate(o): m = max(m, min(1, (len(ps) - r) * ps[i])); out[i] = m
    return out
def tests(hit, title):
    print(f"\n{title}")
    ps = []; rows = []
    for s in SK:
        w = sum(hit(A[(n, s)]) and not hit(A[(n, "plain")]) for n in cases)
        l = sum(hit(A[(n, "plain")]) and not hit(A[(n, s)]) for n in cases)
        rows.append((s, w, l, 20 - w - l, sign(w, l))); ps.append(sign(w, l))
    for (s, w, l, t, p), h in zip(rows, holm(ps)):
        print(f"{s} vs plain: wins {w} losses {l} ties {t} p={p:.3f} holm={h:.3f}")
    for s in SK:
        w = sum(hit(A[(n, s)]) and not hit(A[(n, "long")]) for n in cases)
        l = sum(hit(A[(n, "long")]) and not hit(A[(n, s)]) for n in cases)
        print(f"[exploratory] {s} vs long: wins {w} losses {l} ties {20-w-l} p={sign(w,l):.3f}")
tests(lambda x: x == "yes", "CONFIRMATORY paired sign tests, hit = yes")
print("\nEXPLORATORY: partly counted as hit, rates:", {a: sum(A[(n, a)] != "no" for n in cases) for a in ARMS})
tests(lambda x: x != "no", "EXPLORATORY sensitivity, hit = yes or partly")
print("\nCONSISTENCY: per case labels (plain,rt,fp,pm,long) and top3")
for n in cases:
    print(n, " ".join(f"{A[(n,a)][0]}{T[(n,a)]}" for a in ARMS))
print("\nshared-quote check (same quote text, different labels):")
for n in cases:
    byq = collections.defaultdict(set)
    for a in ARMS:
        q = (Q[(n, a)][1] or "").strip().lower()
        if q not in ("", "none"): byq[q].add(A[(n, a)])
    for q, ls in byq.items():
        if len(ls) > 1: print(n, ls, q[:80])
