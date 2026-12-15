"""Stage 2b blinding (seed 9). Run in stage2/: python -I build8b.py"""
import json, random, re
SRC = {a: f"arms/arm_{a}_N.md" for a in ("fpF", "rtF", "pmF", "plain", "long")}
CASES = [f"N{i}" for i in range(1, 21)]; SK = ("fpF", "rtF", "pmF")
def split(p):
    t = re.split(r"^## (N\d+)\s*$", open(p, encoding="utf-8").read(), flags=re.M)
    return {t[i]: t[i+1].strip() for i in range(1, len(t), 2)}
top3 = lambda t: t.split("### TOP 3", 1)[1].strip()
mask = lambda t: re.sub(r"bedrock|skills?\b|SKILL\.md", "[method]", t, flags=re.I)
arms = {a: split(f) for a, f in SRC.items()}
for a in arms: assert all(c in arms[a] and "### TOP 3" in arms[a][c] for c in CASES), a
brief = split("run2/cases_N.md"); rng = random.Random(9); key = {"outcome": {}, "J1": {}}
words = {a: sum(len(arms[a][c].split()) for c in CASES) for a in arms}
o = []
for c in CASES:
    order = list(SK) + ["plain"]; rng.shuffle(order); key["outcome"][c] = dict(zip("VWXY", order))
    o.append(f"## {c}\n" + "".join(f"\n### List {l}\n{top3(arms[a][c])}\n" for l, a in zip("VWXY", order)))
open("blind_lists_b.md", "w", encoding="utf-8").write("\n".join(o))
pairs = [(c, (s, o2)) for c in CASES for s in SK for o2 in ("plain", "long")]; rng.shuffle(pairs); items = {1: [], 2: []}
for i, (c, (x, y)) in enumerate(pairs, 1):
    q = f"Q{i:03d}"; first = rng.choice([x, y]); second = y if first == x else x
    key["J1"][q] = {"case": c, "pair": [x, y], "pass1_A": first}
    for p, (a, b) in ((1, (first, second)), (2, (second, first))):
        items[p].append(f"=== {q} ===\nPLAN:\n{brief[c]}\n\n--- ANALYSIS A ---\n{mask(arms[a][c])}\n\n--- ANALYSIS B ---\n{mask(arms[b][c])}\n")
for p in items:
    size = -(-len(items[p]) // 2)
    for b in range(2):
        open(f"prefB_J1_pass{p}_b{b+1}.md", "w", encoding="utf-8").write("\n".join(items[p][b*size:(b+1)*size]))
json.dump(key, open("key8b.json", "w"), indent=1); json.dump(words, open("words8b.json", "w"))
print(words, len(pairs))
