"""Blind round-7 outputs. Usage (in round7/): python -I build7.py"""
import json, random, re
R6 = "../round6/"
SRC = {"fp": ["arm_fp_C.md", "arm_fp_R.md"], "rt": ["arm_rt_C.md", "arm_rt_R.md"], "pm": ["arm_pm_C.md", "arm_pm_R.md"],
       "plain": ["../arm_plain.md", "../round2/arm_plain.md"], "long": [R6 + "arm_long_C.md", R6 + "arm_long_R.md"],
       "bedrock": ["../arm_bedrock.md", "../round2/arm_v1.md"]}
CASES = [f"C{i}" for i in range(1, 11)] + [f"R{i}" for i in range(1, 10)]
SKILLS = ("fp", "rt", "pm")
JUDGES = {"J1": [(s, o) for s in SKILLS for o in ("plain", "long")],
          "J2": [(s, "plain") for s in SKILLS + ("bedrock",)],
          "J3": [(s, "plain") for s in SKILLS + ("bedrock",)]}
NBATCH = 2

def split(path):
    parts = re.split(r"^## ([CR]\d+)\s*$", open(path, encoding="utf-8").read(), flags=re.M)
    return {parts[i]: parts[i + 1].strip() for i in range(1, len(parts), 2)}

def top3(t): return t.split("### TOP 3", 1)[1].strip()
def mask(t): return re.sub(r"bedrock|skills?\b|SKILL\.md", "[method]", t, flags=re.I)

def load():
    arms = {a: {} for a in SRC}
    for a, fs in SRC.items():
        for f in fs: arms[a].update(split(f))
    for a in arms: assert all(c in arms[a] and "### TOP 3" in arms[a][c] for c in CASES), a
    return arms

def main():
    arms = load(); brief = {**split("cases_C.md"), **split("cases_R.md")}
    rng = random.Random(7); key = {"outcome": {}}
    words = {a: sum(len(arms[a][c].split()) for c in CASES) for a in arms}
    o = []
    for c in CASES:
        order = list(SKILLS) + ["plain", "long"]; rng.shuffle(order); key["outcome"][c] = dict(zip("VWXYZ", order))
        o.append(f"## {c}\n" + "".join(f"\n### List {l}\n{top3(arms[a][c])}\n" for l, a in zip("VWXYZ", order)))
    open("blind_lists.md", "w", encoding="utf-8").write("\n".join(o))
    for j, pairs_spec in JUDGES.items():
        pairs = [(c, p) for c in CASES for p in pairs_spec]; rng.shuffle(pairs); key[j] = {}
        items = {1: [], 2: []}
        for i, (c, (x, y)) in enumerate(pairs, 1):
            q = f"Q{i:03d}"; first = rng.choice([x, y]); second = y if first == x else x
            key[j][q] = {"case": c, "pair": [x, y], "pass1_A": first}
            for p, (a, b) in ((1, (first, second)), (2, (second, first))):
                items[p].append(f"=== {q} ===\nPLAN:\n{brief[c]}\n\n--- ANALYSIS A ---\n{mask(arms[a][c])}\n\n--- ANALYSIS B ---\n{mask(arms[b][c])}\n")
        for p in items:
            n = len(items[p]); size = -(-n // NBATCH)
            for b in range(NBATCH):
                fn = f"pref_{j}_pass{p}_b{b+1}.md"; txt = "\n".join(items[p][b*size:(b+1)*size])
                assert not re.search(r"bedrock|\bskills?\b", re.sub(r"PLAN:\n.*?\n\n--- ANALYSIS A", "", txt, flags=re.S), re.I), fn  # shared plan text (C2 says "skill") is left unmasked
                open(fn, "w", encoding="utf-8").write(txt)
    json.dump(key, open("key7.json", "w"), indent=1)
    print("words", words)

if __name__ == "__main__": main()
