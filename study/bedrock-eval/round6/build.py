"""Blind round-6 outputs. Usage: python -I build.py  (run in round6/)"""
import json, random, re
SRC = {"bedrock": ["../arm_bedrock.md", "../round2/arm_v1.md"],
       "plain": ["../arm_plain.md", "../round2/arm_plain.md"],
       "long": ["arm_long_C.md", "arm_long_R.md"]}
CASES = [f"C{i}" for i in range(1, 11)] + [f"R{i}" for i in range(1, 10)]

def split(path):
    parts = re.split(r"^## ([CR]\d+)\s*$", open(path, encoding="utf-8").read(), flags=re.M)
    return {parts[i]: parts[i + 1].strip() for i in range(1, len(parts), 2)}

def briefs():
    out = {}
    for f in ("cases_C.md", "cases_R.md"): out.update(split(f))
    return out

def top3(t): return t.split("### TOP 3", 1)[1].strip()
def mask(t): return re.sub(r"bedrock", "[method]", t, flags=re.I)

def main():
    arms = {a: {} for a in SRC}
    for a, fs in SRC.items():
        for f in fs: arms[a].update(split(f))
    for a in arms: assert all(c in arms[a] and "### TOP 3" in arms[a][c] for c in CASES), a
    brief = briefs(); assert all(c in brief for c in CASES)
    rng = random.Random(6); key = {"outcome": {}, "pref": {}}
    words = {a: sum(len(arms[a][c].split()) for c in CASES) for a in arms}
    # outcome lists
    o = []
    for c in CASES:
        order = list(arms); rng.shuffle(order); key["outcome"][c] = dict(zip("XYZ", order))
        o.append(f"## {c}\n" + "".join(f"\n### List {l}\n{top3(arms[a][c])}\n" for l, a in zip("XYZ", order)))
    open("blind_lists.md", "w", encoding="utf-8").write("\n".join(o))
    # preference pairs, two passes with swapped order
    pairs = [(c, p) for c in CASES for p in (("bedrock", "plain"), ("bedrock", "long"), ("long", "plain"))]
    rng.shuffle(pairs); passes = {1: [], 2: []}
    for i, (c, (x, y)) in enumerate(pairs, 1):
        qid = f"Q{i:03d}"; first = rng.choice([x, y]); second = y if first == x else x
        key["pref"][qid] = {"case": c, "pair": [x, y], "pass1_A": first}
        for p, (a, b) in ((1, (first, second)), (2, (second, first))):
            passes[p].append(f"=== {qid} ===\nPLAN:\n{brief[c]}\n\n--- ANALYSIS A ---\n{mask(arms[a][c])}\n\n--- ANALYSIS B ---\n{mask(arms[b][c])}\n")
    for p in passes: open(f"pref_pass{p}.md", "w", encoding="utf-8").write("\n".join(passes[p]))
    assert not any(re.search("bedrock", open(f"pref_pass{p}.md", encoding="utf-8").read(), re.I) for p in passes)
    json.dump(key, open("key6.json", "w"), indent=1)
    print("words", words, "pairs", len(pairs))

if __name__ == "__main__": main()
