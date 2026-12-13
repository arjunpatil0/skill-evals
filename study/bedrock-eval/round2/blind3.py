"""Round 2 blinding: extract TOP 3 from arm_plain.md, arm_v1.md, arm_v2.md, shuffle per case (seed 1) as X/Y/Z.

Usage: python -I blind3.py <round2_dir> <key_path>
Writes <round2_dir>/blind_lists.md and <key_path> (JSON: case -> {label: arm}); prints word counts.
"""
import json
import random
import re
import sys
from pathlib import Path

ARMS = ("plain", "v1", "v2")


def top3(text):
    out = {}
    for m in re.finditer(r"^## (R\d+)\s*$(.*?)(?=^## R\d+\s*$|\Z)", text, re.M | re.S):
        case, body = m.group(1), m.group(2)
        t = re.search(r"^### TOP 3\s*$(.*)", body, re.M | re.S)
        if not t:
            raise SystemExit(f"missing TOP 3 in {case}")
        items = re.findall(r"^\s*\d\.\s+(.+)$", t.group(1), re.M)[:3]
        if len(items) != 3:
            raise SystemExit(f"{case}: expected 3 items, got {len(items)}")
        out[case] = items
    return out


def main():
    d, key_path = Path(sys.argv[1]), Path(sys.argv[2])
    lists = {}
    for arm in ARMS:
        text = (d / f"arm_{arm}.md").read_text(encoding="utf-8")
        print(arm, "words:", len(text.split()))
        lists[arm] = top3(text)
    cases = sorted(lists["plain"], key=lambda c: int(c[1:]))
    for arm in ARMS:
        assert sorted(lists[arm], key=lambda c: int(c[1:])) == cases, f"case set differs in {arm}"
    rng = random.Random(1)
    key, lines = {}, ["# Anonymous top-3 lists (X, Y, Z are three methods; the order is random per case)\n"]
    for c in cases:
        order = list(ARMS)
        rng.shuffle(order)
        key[c] = dict(zip("XYZ", order))
        lines.append(f"## {c}")
        for lab, arm in zip("XYZ", order):
            lines.append(f"**{lab}**")
            lines += [f"{i}. {s}" for i, s in enumerate(lists[arm][c], 1)]
        lines.append("")
    (d / "blind_lists.md").write_text("\n".join(lines), encoding="utf-8")
    key_path.write_text(json.dumps(key, indent=1), encoding="utf-8")
    print("wrote blind_lists.md and key")


if __name__ == "__main__":
    main()
