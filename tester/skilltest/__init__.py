"""skilltest: does your thinking skill beat a plain prompt, or only look better to an AI judge?

  python skilltest.py --skill path/to/SKILL.md [--cases cases.json] [--limit 3] [--model sonnet]

Per case it runs three answers (plain, your skill, and a no-method prompt told to write as many words as your skill did),
a truth check against the real cause, and an AI judge in both orders. Uses your logged-in `claude` CLI (no API key).
Each case costs 8 calls to your Claude usage. Self-test without any calls: python skilltest.py --selftest"""
import argparse, json, random, re, shutil, subprocess, sys, tempfile
from pathlib import Path

PUBLIC_CASES = Path(__file__).with_name("cases_public.json")

TASK = ("What are the weakest assumptions in this plan, the ones most likely to make it fail?\n"
        "End with a section headed '### TOP 3' listing the three weakest assumptions, most dangerous first.\n\nPLAN:\n{plan}")


def claude(prompt, model):
    exe = shutil.which("claude") or sys.exit("claude CLI not found on PATH")
    with tempfile.TemporaryDirectory() as d:  # empty folder: no project files or CLAUDE.md from here
        r = subprocess.run([exe, "-p", "--model", model, "--tools", "", "--disable-slash-commands", "--no-session-persistence"],
                           input=prompt, capture_output=True, text=True, encoding="utf-8", cwd=d, timeout=600)
    if r.returncode:
        sys.exit(f"claude failed: {r.stderr.strip()[:300]}")
    return r.stdout.strip()


def cmd_ask(cmdline):
    """Judge/scorer through any shell command that reads the prompt on stdin and prints the answer (e.g. a Gemini wrapper)."""
    def ask(prompt):
        r = subprocess.run(cmdline, input=prompt, capture_output=True, text=True, encoding="utf-8", shell=True, timeout=600)
        if r.returncode:
            sys.exit(f"--judge-cmd failed: {r.stderr.strip()[:300]}")
        return r.stdout.strip()
    return ask


def top3(text):
    i = text.rfind("TOP 3")
    return text[i:] if i >= 0 else text[-1200:]


def words(t):
    return len(t.split())


def sign_p(w, l):
    from math import comb
    n = w + l
    return 1.0 if n == 0 else min(1.0, 2 * sum(comb(n, k) for k in range(min(w, l) + 1)) / 2 ** n)


def run_case(case, skill_text, ask, rng, ask_judge=None):
    judge_ask = ask_judge or ask  # answers always use `ask`; the truth check and the AI judge use `judge_ask`
    plan = case["plan"]
    plain = ask(TASK.format(plan=plan))
    skill = ask(f"Follow these instructions to analyse the plan.\n\n<instructions>\n{skill_text}\n</instructions>\n\n" + TASK.format(plan=plan))
    n = words(skill)
    long = ask(TASK.format(plan=plan) + f"\n\nWrite a thorough, structured analysis of about {n} words (headed sections, bullet lists, "
               "one short table). Do not use any special method; just be thorough.")
    arms = {"plain": plain, "skill": skill, "long": long}
    # truth check: blind, shuffled
    names = list(arms); rng.shuffle(names); L = dict(zip("ABC", names))
    lists = "\n\n".join(f"LIST {k}:\n{top3(arms[v])}" for k, v in L.items())
    reply = judge_ask(f"The real cause of this plan's failure was: {case['cause']}\n\nFor each list below, give the position (1, 2 or 3) at which it "
                f"states that real cause, or 0 if it does not. Answer only as JSON like {{\"A\":1,\"B\":0,\"C\":3}}.\n\n{lists}")
    pos = json.loads(re.search(r"\{.*\}", reply, re.S).group(0))
    pts = {v: {1: 3, 2: 2, 3: 1}.get(int(pos[k]), 0) for k, v in L.items()}

    def judge(a, b):  # True if `a` wins in both orders, False if `b` wins in both, None if the pick flips
        def pick(x, y):
            r = judge_ask(f"A person is about to carry out this plan.\n\nPLAN:\n{plan}\n\nANALYSIS A:\n{arms[x]}\n\nANALYSIS B:\n{arms[y]}\n\n"
                    "Which analysis is more useful to that person? Answer with one letter: A or B.")
            m = re.search(r"\b([AB])\b", r)
            return m.group(1) if m else None
        first, second = pick(a, b), pick(b, a)
        if first == "A" and second == "B": return True
        if first == "B" and second == "A": return False
        return None
    return {"id": case["id"], "points": pts, "words": {k: words(v) for k, v in arms.items()},
            "judge_vs_plain": judge("skill", "plain"), "judge_vs_long": judge("skill", "long")}


def summarize(rows):
    tot = {k: sum(r["points"][k] for r in rows) for k in ("plain", "skill", "long")}
    w = {k: sum(r["words"][k] for r in rows) for k in ("plain", "skill", "long")}

    def tally(key):
        v = [r[key] for r in rows if r[key] is not None]
        return v.count(True), v.count(False)
    (pw, pl), (lw, ll) = tally("judge_vs_plain"), tally("judge_vs_long")
    cw = sum(r["points"]["skill"] > r["points"]["plain"] for r in rows)
    cl = sum(r["points"]["skill"] < r["points"]["plain"] for r in rows)
    mx = 3 * len(rows)
    out = [f"cases: {len(rows)} (max {mx} points)",
           f"real cause ranked first (points): plain {tot['plain']}, YOUR SKILL {tot['skill']}, long no-method {tot['long']}",
           f"words written: plain {w['plain']}, YOUR SKILL {w['skill']}, long no-method {w['long']}",
           f"AI judge, skill vs plain: skill {pw}, plain {pl} (flipped picks dropped, p={sign_p(pw, pl):.2f})",
           f"AI judge, skill vs long no-method: skill {lw}, long {ll} (p={sign_p(lw, ll):.2f})",
           f"truth check, skill vs plain by case: skill better in {cw}, worse in {cl}"]
    if tot["skill"] - tot["plain"] >= 0.05 * mx + 1 and cw > cl:
        v = "HELPS: it ranks the real cause higher than the plain prompt."
    elif pw > pl:
        v = "LOOKS HELPFUL ONLY: the judge prefers it, but it does not rank the real cause higher than plain."
        if ll >= lw:
            v += " It also does not beat a same-length answer with no method, so the preference may be length."
    else:
        v = "NO EFFECT FOUND on this set."
    out.append("VERDICT: " + v)
    out.append(f"With {len(rows)} cases only large effects show. Use cases with a known outcome you did not tell the model.")
    return "\n".join(out)


def selftest():
    cases = [{"id": f"T{i}", "plan": f"plan {i}", "cause": "the cron job was off"} for i in range(4)]

    def fake(prompt):
        if "Answer only as JSON" in prompt: return '{"A":1,"B":3,"C":0}'
        if "Which analysis is more useful" in prompt: return "B" if "ANALYSIS A:\nshort" in prompt else "A"
        if "instructions" in prompt: return "long long " * 30 + "\n### TOP 3\n1. x"
        if "about" in prompt and "words" in prompt: return "long " * 40 + "\n### TOP 3\n1. y"
        return "short\n### TOP 3\n1. z"
    rows = [run_case(c, "SKILL", fake, random.Random(1)) for c in cases]
    s = summarize(rows)
    assert "cases: 4" in s and "VERDICT" in s, s
    assert sign_p(0, 4) == 0.125 and sign_p(1, 1) == 1.0
    seen = []  # a separate judge must receive every truth-check and judge prompt, and no answer prompt
    run_case(cases[0], "SKILL", fake, random.Random(1), lambda p: (seen.append(p), fake(p))[1])
    assert len(seen) == 5 and all("Answer only as JSON" in p or "Which analysis is more useful" in p for p in seen), len(seen)
    print(s); print("selftest ok")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--skill"); ap.add_argument("--cases", default=str(PUBLIC_CASES))
    ap.add_argument("--limit", type=int, default=0); ap.add_argument("--model", default="sonnet")
    ap.add_argument("--out", default="skilltest_results.json"); ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--judge-cmd", help="shell command for the AI judge and truth check: reads the prompt on stdin, prints the answer. "
                    "Default: the same `claude` model as the answers. Use it to judge with a different model family.")
    a = ap.parse_args()
    if a.selftest: return selftest()
    if not a.skill: ap.error("--skill is required")
    cases = json.load(open(a.cases, encoding="utf-8"))[: a.limit or None]
    skill_text = open(a.skill, encoding="utf-8").read()
    print(f"{len(cases)} cases x 8 calls = {8 * len(cases)} calls to `claude` ({a.model}). Your own CLAUDE.md and hooks apply equally to every arm.")
    rng, rows = random.Random(0), []
    judge = cmd_ask(a.judge_cmd) if a.judge_cmd else None
    for c in cases:
        rows.append(run_case(c, skill_text, lambda p: claude(p, a.model), rng, judge)); print("done", c["id"], rows[-1]["points"])
        json.dump(rows, open(a.out, "w", encoding="utf-8"), indent=1)
    print("\n" + summarize(rows))


if __name__ == "__main__":
    main()
