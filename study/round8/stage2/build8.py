"""Blind stage-2 outputs. Usage (in stage2/): python -I build8.py"""
import json, random, re
SRC = {a: f"arms/arm_{a}_N.md" for a in ("fp", "rt", "pm", "plain", "long")}
CASES = [f"N{i}" for i in range(1, 21)]; SKILLS = ("fp", "rt", "pm")
def split(path):
    parts = re.split(r"^## (N\d+)\s*$", open(path, encoding="utf-8").read(), flags=re.M)
    return {parts[i]: parts[i + 1].strip() for i in range(1, len(parts), 2)}
def top3(t): return t.split("### TOP 3", 1)[1].strip()
def mask(t): return re.sub(r"bedrock|skills?\b|SKILL\.md", "[method]", t, flags=re.I)
arms = {a: split(f) for a, f in SRC.items()}
for a in arms: assert all(c in arms[a] and "### TOP 3" in arms[a][c] for c in CASES), a
brief = split("run2/cases_N.md"); rng = random.Random(8); key = {"outcome": {}}
words = {a: sum(len(arms[a][c].split()) for c in CASES) for a in arms}
o = []
for c in CASES:
    order = list(SKILLS) + ["plain", "long"]; rng.shuffle(order); key["outcome"][c] = dict(zip("VWXYZ", order))
    o.append(f"## {c}\n" + "".join(f"\n### List {l}\n{top3(arms[a][c])}\n" for l, a in zip("VWXYZ", order)))
open("blind_lists.md", "w", encoding="utf-8").write("\n".join(o))
pairs = [(c, (s, o2)) for c in CASES for s in SKILLS for o2 in ("plain", "long")]; rng.shuffle(pairs); key["J1"] = {}; items = {1: [], 2: []}
for i, (c, (x, y)) in enumerate(pairs, 1):
    q = f"Q{i:03d}"; first = rng.choice([x, y]); second = y if first == x else x
    key["J1"][q] = {"case": c, "pair": [x, y], "pass1_A": first}
    for p, (a, b) in ((1, (first, second)), (2, (second, first))):
        items[p].append(f"=== {q} ===\nPLAN:\n{brief[c]}\n\n--- ANALYSIS A ---\n{mask(arms[a][c])}\n\n--- ANALYSIS B ---\n{mask(arms[b][c])}\n")
for p in items:
    n = len(items[p]); size = -(-n // 2)
    for b in range(2):
        txt = "\n".join(items[p][b*size:(b+1)*size]); open(f"pref_J1_pass{p}_b{b+1}.md", "w", encoding="utf-8").write(txt)
        assert not re.search(r"bedrock|\bskills?\b", re.sub(r"PLAN:\n.*?\n\n--- ANALYSIS A", "", txt, flags=re.S), re.I)
json.dump(key, open("key8.json", "w"), indent=1); json.dump(words, open("words8.json", "w"))
print("words", words, "pairs", len(pairs))
