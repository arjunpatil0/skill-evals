"""Agreement of human ratings with AI scorers. Run: python -I kappa_human.py ratings_AB.json [...]  |  --selftest"""
import json, sys, random, pathlib
S = pathlib.Path(__file__).resolve().parent.parent / "stage2c"
L = ["yes", "partly", "no"]

def kappa(a, b, labs=L):
    n = len(a)
    if n == 0: return float("nan")
    po = sum(x == y for x, y in zip(a, b)) / n
    pe = sum((a.count(l) / n) * (b.count(l) / n) for l in labs)
    return float("nan") if pe == 1 else (po - pe) / (1 - pe)

def binar(a): return ["yes" if x == "yes" else "not" for x in a]

def boot(a, b, labs=L, k=2000):
    rng = random.Random(1); n = len(a); out = []
    for _ in range(k):
        ix = [rng.randrange(n) for _ in range(n)]
        v = kappa([a[i] for i in ix], [b[i] for i in ix], labs)
        if v == v: out.append(v)
    out.sort()
    return (out[int(.025 * len(out))], out[int(.975 * len(out)) - 1]) if out else (float("nan"),) * 2

def report(name, a, b):
    n = len(a)
    print(f"\n== {name}: n={n}")
    if n == 0: print("no shared ids"); return
    print(f"exact agreement {sum(x == y for x, y in zip(a, b))}/{n} = {sum(x == y for x, y in zip(a, b)) / n:.3f}")
    lo, hi = boot(a, b)
    print(f"kappa (3-label) {kappa(a, b):.3f}  rough 95% bootstrap [{lo:.2f}, {hi:.2f}]")
    ba, bb = binar(a), binar(b); lo, hi = boot(ba, bb, ["yes", "not"])
    print(f"kappa (yes vs not-yes) {kappa(ba, bb, ['yes', 'not']):.3f}  rough 95% bootstrap [{lo:.2f}, {hi:.2f}]")
    print("confusion (rows first rater, cols second):\n          " + "  ".join(f"{l:>6}" for l in L))
    for r in L: print(f"{r:>8}  " + "  ".join(f"{sum(x == r and y == c for x, y in zip(a, b)):>6}" for c in L))

def load_refs():
    sonnet = {}
    for f in ("scores_anywhere_batch1.json", "scores_anywhere_batch2.json"):
        sonnet.update({k: v["label"] for k, v in json.load(open(S / f)).items()})
    ext = json.load(open(S / "external_rescore" / "external_labels.json"))
    return {"Sonnet scorer": sonnet, "External scorer": ext}

def compare(raters, refs):
    print("WARNING: n=30 gives wide uncertainty; intervals are rough bootstraps (seed fixed). Exploratory only.")
    for rn, r in raters.items():
        for fn, ref in refs.items():
            ids = sorted(set(r) & set(ref))
            report(f"{rn} vs {fn}", [r[i] for i in ids], [ref[i] for i in ids])
    names = list(raters)
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            ids = sorted(set(raters[names[i]]) & set(raters[names[j]]))
            report(f"{names[i]} vs {names[j]}", [raters[names[i]][k] for k in ids], [raters[names[j]][k] for k in ids])

def selftest():
    assert kappa(["yes", "no"], ["yes", "no"]) == 1
    assert abs(kappa(["yes", "yes", "no", "no"], ["yes", "no", "yes", "no"])) < 1e-9
    refs = load_refs(); ids = [l.strip() for l in open(pathlib.Path(__file__).parent / "sample_ids.txt")]
    ref = refs["External scorer"]; rng = random.Random(5)
    r1 = {i: ref[i] for i in ids}                                   # perfect copy -> kappa 1
    r2 = {i: rng.choice(L) if rng.random() < .3 else ref[i] for i in ids}  # noisy
    assert kappa([r1[i] for i in ids], [ref[i] for i in ids]) == 1
    compare({"synthA": r1, "synthB": r2}, refs)
    print("\nSELFTEST OK")

if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]: selftest()
    elif len(sys.argv) > 1:
        raters = {}
        for f in sys.argv[1:]:
            d = json.load(open(f)); raters[d["rater"] or f] = d["ratings"]
        compare(raters, load_refs())
    else: print(__doc__)
