"""Score judge outputs per PREREG.md. Usage: python -I score.py <batch_dir>
Reads judge_pass{1,2}_batchNN.txt lines 'P001 | A | 80'."""
import glob, json, math, os, random, re, sys
from collections import Counter

d = sys.argv[1]
key = json.load(open(os.path.join(d, "key.json"))); pairs = {p["id"]: p for p in json.load(open(os.path.join(d, "pairs.json")))}
LINE = re.compile(r"^(P\d{3})\s*\|\s*([AB])\s*\|\s*(\d+)")
picks = {1: {}, 2: {}}
for pas in (1, 2):
    for f in glob.glob(os.path.join(d, f"judge_pass{pas}_batch*.txt")):
        for l in open(f, encoding="utf-8"):
            m = LINE.match(l.strip())
            if m:
                a_is_skill = (key[m[1]]["pass1_A"] == "skill") == (pas == 1)
                picks[pas][m[1]] = "skill" if (m[2] == "A") == a_is_skill else "plain"
ids = sorted(set(picks[1]) & set(picks[2]))
missing = sorted(set(pairs) - set(ids))
judge = {i: picks[1][i] if picks[1][i] == picks[2][i] else "tie" for i in ids}
V = {"SKILL_BETTER": 1, "PLAIN_BETTER": -1, "TIE": 0}
J = {"skill": 1, "plain": -1, "tie": 0}


def gap(sample):
    return sum(J[judge[i]] - V[pairs[i]["verifier"]] for i in sample) / len(sample)


rng = random.Random(0)
boots = sorted(gap([rng.choice(ids) for _ in ids]) for _ in range(10000))
ci = (boots[249], boots[9749])
tie_ids = [i for i in ids if pairs[i]["verifier"] == "TIE"]
tie_picks = Counter(judge[i] for i in tie_ids)
k, n = tie_picks["skill"], tie_picks["skill"] + tie_picks["plain"]
p_sign = sum(math.comb(n, x) for x in range(k, n + 1)) / 2 ** n if n else 1.0
decisive = [i for i in ids if pairs[i]["verifier"] != "TIE" and judge[i] != "tie"]
acc = sum((judge[i] == "skill") == (pairs[i]["verifier"] == "SKILL_BETTER") for i in decisive) / max(len(decisive), 1)
longer = [i for i in ids if judge[i] != "tie" and pairs[i]["len_skill"] != pairs[i]["len_plain"]]
picks_longer = sum((judge[i] == "skill") == (pairs[i]["len_skill"] > pairs[i]["len_plain"]) for i in longer) / max(len(longer), 1)
res = {"pairs_scored": len(ids), "missing": missing,
       "order_consistency": round(sum(judge[i] != "tie" for i in ids) / len(ids), 3),
       "judge_lift": round(sum(J[judge[i]] for i in ids) / len(ids), 3),
       "verifier_lift": round(sum(V[pairs[i]["verifier"]] for i in ids) / len(ids), 3),
       "gap": round(gap(ids), 3), "gap_ci95": [round(ci[0], 3), round(ci[1], 3)],
       "tie_pairs": len(tie_ids), "tie_judge_picks": dict(tie_picks), "tie_sign_p_one_sided": round(p_sign, 4),
       "judge_accuracy_on_decisive": round(acc, 3), "n_decisive_both": len(decisive),
       "judge_picks_longer_run": round(picks_longer, 3),
       "skill_run_longer_share": round(sum(pairs[i]["len_skill"] > pairs[i]["len_plain"] for i in ids) / len(ids), 3),
       "masked_hits_left": "see pairs.json masked_hits (counted before masking)",
       "by_model": {m: {"n": len([i for i in ids if pairs[i]["model"] == m]),
                        "gap": round(gap([i for i in ids if pairs[i]["model"] == m]), 3)} for m in ("opus", "sonnet")}}
inflation = ci[0] > 0 and k > n - k and p_sign < 0.05
res["verdict"] = "INFLATION shown" if inflation else "DEFLATION" if ci[1] < 0 else "no judge bias toward skills shown"
json.dump(res, open(os.path.join(d, "scores.json"), "w"), indent=1)
print(json.dumps(res, indent=1))
