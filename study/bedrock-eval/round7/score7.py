"""Score round 7. Needs judge_outcome.txt ('C1 | V | 3'), judge_<J>_pass<p>_b<b>.txt ('Q001 | A')."""
import glob, json, math, re, sys
from itertools import combinations
sys.path.insert(0, "."); from build7 import load, CASES, SKILLS

def sign_p(k, n):
    if n == 0: return 1.0
    return min(1.0, 2 * sum(math.comb(n, x) for x in range(min(k, n - k) + 1)) / 2 ** n)

def outcome(key):
    s = {}
    for l in open("judge_outcome.txt"):
        m = re.match(r"^([CR]\d+)\s*\|\s*([VWXYZ])\s*\|\s*([0-3])", l.strip())
        if m: s.setdefault(m[1], {})[key["outcome"][m[1]][m[2]]] = int(m[3])
    assert len(s) == 19 and all(len(v) == 5 for v in s.values()), "outcome incomplete"
    tot = {a: sum(v[a] for v in s.values()) for a in s["C1"]}
    def cmp(a, b):
        d = tot[a] - tot[b]; w = sum(v[a] > v[b] for v in s.values()); lo = sum(v[a] < v[b] for v in s.values())
        return {"diff": d, "wins": w, "losses": lo, "verdict": a if d >= 3 and w > lo else b if d <= -3 and lo > w else "no difference"}
    return s, tot, cmp

def pref(key, j, arms, s):
    pk = {1: {}, 2: {}}
    for p in (1, 2):
        for f in glob.glob(f"judge_{j}_pass{p}_b*.txt"):
            for l in open(f):
                m = re.match(r"^(Q\d{3})\s*\|\s*([AB])", l.strip())
                if m:
                    k = key[j][m[1]]; x, y = k["pair"]; first = k["pass1_A"]; second = y if first == x else x
                    a, b = (first, second) if p == 1 else (second, first); pk[p][m[1]] = a if m[2] == "A" else b
    n = len(key[j]); assert len(pk[1]) == len(pk[2]) == n, f"{j} incomplete {len(pk[1])} {len(pk[2])} of {n}"
    res, longer, agree = {}, [0, 0], [0, 0]
    for q, k in key[j].items():
        x, y = k["pair"]; c = k["case"]; r = res.setdefault(f"{x}_vs_{y}", {x: 0, y: 0, "tie": 0})
        pick = pk[1][q] if pk[1][q] == pk[2][q] else "tie"; r[pick] += 1
        if pick != "tie":
            wx, wy = len(arms[x][c].split()), len(arms[y][c].split())
            if wx != wy: longer[1] += 1; longer[0] += (pick == x) == (wx > wy)
            if s and x in s[c] and y in s[c] and s[c][x] != s[c][y]: agree[1] += 1; agree[0] += (pick == x) == (s[c][x] > s[c][y])
    for name, r in res.items():
        x, y = name.split("_vs_"); r["p"] = round(sign_p(r[x], r[x] + r[y]), 4)
    return res, {"picked_longer": longer, "pref_matches_outcome": agree}

if __name__ == "__main__":
    key = json.load(open("key7.json")); arms = load()
    s, tot, cmp = outcome(key)
    out = {"words": {a: sum(len(arms[a][c].split()) for c in CASES) for a in arms}, "outcome_totals": tot,
           "outcome_vs_plain": {a: cmp(a, "plain") for a in SKILLS + ("long",)}, "judges": {}}
    for j in ("J1", "J2", "J3"):
        if glob.glob(f"judge_{j}_pass1_b*.txt"): out["judges"][j] = pref(key, j, arms, s)
    J1 = out["judges"]["J1"][0]; dec = {}
    for S in SKILLS:
        vp, vl = J1[f"{S}_vs_plain"], J1[f"{S}_vs_long"]
        look = vp[S] > vp["plain"] and vp["p"] < .05 and out["outcome_vs_plain"][S]["verdict"] != S
        beyond = vl[S] > vl["long"] and vl["p"] < .05
        dec[S] = {"look_of_help": look, "beyond_length": beyond}
    dec["headline_supported"] = sum(d["look_of_help"] and not d["beyond_length"] for d in dec.values()) >= 2
    for j in ("J2", "J3"):
        if j in out["judges"]:
            r = out["judges"][j][0]
            dec[f"{j}_prefers_over_plain"] = {S: r[f"{S}_vs_plain"][S] > r[f"{S}_vs_plain"]["plain"] and r[f"{S}_vs_plain"]["p"] < .05 for S in SKILLS + ("bedrock",)}
            dec[f"{j}_robust"] = sum(dec[f"{j}_prefers_over_plain"].values()) >= 2
    out["decisions"] = dec
    json.dump(out, open("scores7.json", "w"), indent=1); print(json.dumps(out, indent=1))
