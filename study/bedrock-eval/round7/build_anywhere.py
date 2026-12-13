"""Exploratory (post-hoc): blind files asking whether the real cause appears ANYWHERE in each full output."""
import json, random, re, sys
sys.path.insert(0, "."); from build7 import load, mask, CASES
arms = load(); A = ["fp", "rt", "pm", "plain", "long", "bedrock"]
rng = random.Random(77); key = {}
for part in ("C", "R"):
    out = []
    for c in [x for x in CASES if x[0] == part]:
        order = A[:]; rng.shuffle(order); key[c] = dict(zip("UVWXYZ", order))
        out.append(f"## {c}\n" + "".join(f"\n### Output {l}\n{mask(arms[a][c])}\n" for l, a in zip("UVWXYZ", order)))
    open(f"anywhere_{part}.md", "w", encoding="utf-8").write("\n".join(out))
json.dump(key, open("key_anywhere.json", "w"), indent=1); print("ok")
