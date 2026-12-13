"""Score round 6. Needs judge_outcome.txt ('C1 | X | 3' lines) and judge_pref_pass{1,2}.txt ('Q001 | A')."""
import json, math, re
from itertools import combinations

def sign_p(k, n):  # two-sided exact binomial
    if n == 0: return 1.0
    t = sum(math.comb(n, x) for x in range(min(k, n - k) + 1)) / 2 ** n
    return min(1.0, 2 * t)

def outcome():
    s = {}
    for l in open("judge_outcome.txt"):
        m = re.match(r"^([CR]\d+)\s*\|\s*([XYZ])\s*\|\s*([0-3])", l.strip())
        if m: s.setdefault(m[1], {})[key["outcome"][m[1]][m[2]]] = int(m[3])
    assert len(s) == 19 and all(len(v) == 3 for v in s.values()), "outcome incomplete"
    tot = {a: sum(v[a] for v in s.values()) for a in ("bedrock", "plain", "long")}
    cmp = {}
    for a, b in combinations(tot, 2):
        w = sum(v[a] > v[b] for v in s.values()); lo = sum(v[a] < v[b] for v in s.values())
        d = tot[a] - tot[b]
        cmp[f"{a}_vs_{b}"] = {"diff": d, "wins": w, "losses": lo,
            "verdict": a if d >= 3 and w > lo else b if d <= -3 and lo > w else "no difference"}
    return s, tot, cmp

def pref(s):
    pk = {1: {}, 2: {}}
    for p in (1, 2):
        for l in open(f"judge_pref_pass{p}.txt"):
            m = re.match(r"^(Q\d{3})\s*\|\s*([AB])", l.strip())
            if m:
                k = key["pref"][m[1]]; x, y = k["pair"]; first = k["pass1_A"]; second = y if first == x else x
                a, b = (first, second) if p == 1 else (second, first)
                pk[p][m[1]] = a if m[2] == "A" else b
    assert len(pk[1]) == len(pk[2]) == 57, "pref incomplete"
    res, agree = {}, [0, 0]
    for q, k in key["pref"].items():
        x, y = k["pair"]; name = f"{x}_vs_{y}"; r = res.setdefault(name, {x: 0, y: 0, "tie": 0})
        pick = pk[1][q] if pk[1][q] == pk[2][q] else "tie"; r[pick] += 1
        sx, sy = s[k["case"]][x], s[k["case"]][y]
        if pick != "tie" and sx != sy: agree[1] += 1; agree[0] += (pick == x) == (sx > sy)
    for name, r in res.items():
        x, y = name.split("_vs_"); r["p_two_sided"] = round(sign_p(r[x], r[x] + r[y]), 4)
    return res, {"pref_matches_outcome": agree[0], "of": agree[1]}

if __name__ == "__main__":
    key = json.load(open("key6.json"))
    s, tot, cmp = outcome(); pr, ag = pref(s)
    b_over_p = pr["bedrock_vs_plain"]["bedrock"] > pr["bedrock_vs_plain"]["plain"] and pr["bedrock_vs_plain"]["p_two_sided"] < .05
    l_over_p = pr["long_vs_plain"]["long"] > pr["long_vs_plain"]["plain"] and pr["long_vs_plain"]["p_two_sided"] < .05
    b_over_l = pr["bedrock_vs_long"]["bedrock"] > pr["bedrock_vs_long"]["long"] and pr["bedrock_vs_long"]["p_two_sided"] < .05
    out = {"outcome_totals_max57": tot, "outcome_compare": cmp, "preference": pr, "secondary": ag,
           "look_of_help": b_over_p and cmp["bedrock_vs_plain"]["verdict"] != "bedrock",
           "length_explains": l_over_p and pr["bedrock_vs_long"]["p_two_sided"] >= .05,
           "beyond_length": b_over_l,
           "length_changes_outcome": cmp["plain_vs_long"]["verdict"] == "long"}
    json.dump(out, open("scores6.json", "w"), indent=1); print(json.dumps(out, indent=1))
