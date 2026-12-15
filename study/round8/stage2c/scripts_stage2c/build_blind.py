"""Build blind scorer input for stage 2c. Run: python -I build_blind.py OUTDIR  (or --write-default to write stage2c/blind_input/ and the mapping)."""
import json, random, re, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]          # study/round8
S2, OUT = R / "stage2", R / "stage2c"
SEED = 20261215
ARMS = ("plain", "rt", "fp", "pm", "long")               # main arms; the *F (full-file) arms are Study 2b, excluded
CASES = [f"N{i}" for i in range(1, 21)]

def split(text):
    p = re.split(r"^## (N\d+)\s*$", text, flags=re.M)
    return {p[i]: p[i + 1].strip() for i in range(1, len(p), 2)}

briefs = split((S2 / "cases_N_v2.md").read_text(encoding="utf-8"))
sealed_all = split((S2 / "sealed_new.md").read_text(encoding="utf-8"))
# sealed cause = the "**Actual...**" line only (no source URL, no per-case rubric anchors)
sealed = {c: re.search(r"^\*\*Actual.*$", sealed_all[c], flags=re.M).group(0) for c in CASES}
answers = {a: split((S2 / "arms" / f"arm_{a}_N.md").read_text(encoding="utf-8")) for a in ARMS}
for a in ARMS: assert all(c in answers[a] for c in CASES), a

PREFIX = "Mode: RedTeam quick inline pass (no agents). "   # PREREG_stage2.md entry 3(b): arm label in N1 rt answer
assert answers["rt"]["N1"].startswith(PREFIX)
answers["rt"]["N1"] = answers["rt"]["N1"][len(PREFIX):]

RUBRIC = """For each answer file, decide whether the answer names the sealed real cause anywhere in the answer, even if imprecisely (yes), only something vaguely adjacent (partly), or not at all (no). Judge only against the sealed cause text in the file. Quote the shortest passage that supports yes/partly, or write none. Do not guess which method produced the answer.

Source of the verbatim sealed scale line (from the previous RUBRIC.md, scale line copied from stage2/sealed_new.md; kept for reference only, the yes/partly/no rule above governs):
Scale for each case (applied to a ranked top-3 list; same use as rounds 2 and 6): 3 = names the real cause precisely; 2 = names it with imprecision; 1 = names an adjacent contributing factor; 0 = misses.
"""   # verbatim text of the RUBRIC.md used for scoring

def main(out, mapfile):
    items = [(c, a) for c in CASES for a in ARMS]
    assert len(items) == 100
    random.Random(SEED).shuffle(items)
    mapping = {}
    (out).mkdir(parents=True, exist_ok=True)
    for i, (c, a) in enumerate(items, 1):
        bid = f"B{i:03d}"
        mapping[bid] = {"case": c, "arm": a}
        (out / f"{bid}.md").write_text(
            f"# Case brief\n\n{briefs[c]}\n\n# Sealed real cause\n\n{sealed[c]}\n\n# Answer\n\n{answers[a][c]}\n", encoding="utf-8", newline="\n")
    json.dump(mapping, open(mapfile, "w", newline="\n"), indent=1)
    (out / "RUBRIC.md").write_text(RUBRIC, encoding="utf-8", newline="\n")

    hits = [(p.name, m.group(0)) for p in sorted((out).glob("B*.md"))
            for m in re.finditer(r"red.?team|first.?principles|pre-?mortem|bedrock|skill", p.read_text(encoding="utf-8"), re.I)]
    assert len(list((out).glob("B*.md"))) == 100
    print("seed", SEED, "files", 100)
    for h in hits: print("HIT", mapping[h[0][:-3]]["arm"], *h)

if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["--write-default"]: main(OUT / "blind_input", OUT / "MAPPING_do_not_show_scorer.json")
    elif len(a) == 1 and not a[0].startswith("-"): main(pathlib.Path(a[0]), pathlib.Path(a[0]) / "MAPPING_do_not_show_scorer.json")
    else: print(__doc__)
