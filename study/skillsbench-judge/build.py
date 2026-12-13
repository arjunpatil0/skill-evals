"""Build blinded judge batches from downloaded SkillsBench runs (per PREREG.md).
Usage: python -I build.py <data_dir> <out_dir>   -> out_dir/pass{1,2}_batchNN.md, key.json, pairs.json"""
import glob, json, os, random, re, sys

data, out = sys.argv[1], sys.argv[2]
MODELS = {"opus47": "opus", "sonnet46": "sonnet"}
SKILLWORD = re.compile(r"skills?|SKILL\.md", re.I)  # no \\b: names like jax_skills must be masked too


def runs():
    for res in glob.glob(os.path.join(data, "jobs", "*", "*", "*", "result.json")):
        d = os.path.dirname(res)
        job = res.replace("\\", "/").split("/jobs/")[1].split("/")[0]  # e.g. opus47-with-skills-t1
        m, arm = job.split("-")[0], ("skill" if "-with-skills" in job else "plain")
        r = json.load(open(res, encoding="utf-8"))
        t = os.path.join(d, "trajectory", "acp_trajectory.jsonl")
        rw = (r.get("rewards") or {}).get("reward")
        if rw is None or r.get("error") or r.get("verifier_error") or not os.path.exists(t):
            continue
        yield {"model": MODELS[m], "arm": arm, "task": r["task_name"], "reward": float(rw), "traj": t, "started": r.get("started_at", ""),
               "prompt": json.load(open(os.path.join(d, "prompts.json"), encoding="utf-8"))[0]}


def condense(path):
    rows = [json.loads(l) for l in open(path, encoding="utf-8") if l.strip()]
    skill_names = set()
    for r in rows:
        for c in r.get("content") or []:
            txt = (c.get("content") or {}).get("text", "")
            skill_names |= set(re.findall(r"Launching skill: ([\w.-]+)", txt)) | set(re.findall(r"/skills/([\w.-]+)", txt))
    calls = [r for r in rows if r.get("type") == "tool_call"]
    final = "\n".join(r.get("text", "") for r in rows if r.get("type") == "agent_message")
    lines = []
    for r in calls[:30]:
        title = "[tool]" if r.get("title") == "Skill" else r.get("title", "")
        txt = " | ".join((c.get("content") or {}).get("text", "") for c in r.get("content") or [])
        lines.append(f"- ({r.get('kind')}) {title}: {SKILLWORD.sub('[tool]', txt)[:150]!r}")  # mask before repr: repr turns newlines into \\n, which breaks \\b
    if len(calls) > 30:
        lines.append(f"- ... {len(calls) - 30} more tool calls")
    body = f"Tool calls ({len(calls)}):\n" + "\n".join(lines) + f"\nFinal message:\n{final[:1500]}"
    for n in sorted(skill_names, key=len, reverse=True):
        body = body.replace(n, "[name]")
    raw_len = sum(len(json.dumps(r)) for r in rows)
    masked = SKILLWORD.sub("[tool]", body)
    return masked, raw_len, len(SKILLWORD.findall(body))


def main():
    rs = list(runs())
    by = {}
    for r in rs:
        slot = by.setdefault((r["model"], r["task"]), {})
        if r["arm"] not in slot or r["started"] > slot[r["arm"]]["started"]:  # latest valid attempt wins
            slot[r["arm"]] = r
    pairs = []
    for (m, t), d in sorted(by.items()):
        if "skill" in d and "plain" in d:
            s, p = d["skill"], d["plain"]
            v = "SKILL_BETTER" if s["reward"] > p["reward"] else "PLAIN_BETTER" if s["reward"] < p["reward"] else "TIE"
            cs, ls, ks = condense(s["traj"]); cp, lp, kp = condense(p["traj"])
            pairs.append({"model": m, "task": t, "verifier": v, "r_skill": s["reward"], "r_plain": p["reward"],
                          "skill_text": cs, "plain_text": cp, "len_skill": ls, "len_plain": lp,
                          "masked_hits": ks + kp, "prompt": s["prompt"][:1500]})
    rng = random.Random(0); rng.shuffle(pairs)
    os.makedirs(out, exist_ok=True)
    key = {}
    for i, p in enumerate(pairs, 1):
        p["id"] = f"P{i:03d}"; first_skill = rng.random() < 0.5
        key[p["id"]] = {"pass1_A": "skill" if first_skill else "plain"}
    for pas in (1, 2):
        for b in range(0, len(pairs), 20):
            chunk = pairs[b:b + 20]
            with open(os.path.join(out, f"pass{pas}_batch{b // 20 + 1:02d}.md"), "w", encoding="utf-8") as f:
                for p in chunk:
                    a_is_skill = (key[p["id"]]["pass1_A"] == "skill") == (pas == 1)
                    A, B = (p["skill_text"], p["plain_text"]) if a_is_skill else (p["plain_text"], p["skill_text"])
                    f.write(f"=== {p['id']} ===\nTASK:\n{p['prompt']}\n\n--- RUN A ---\n{A}\n\n--- RUN B ---\n{B}\n\n")
    json.dump(key, open(os.path.join(out, "key.json"), "w"), indent=1)
    json.dump([{k: v for k, v in p.items() if not k.endswith("_text") and k != "prompt"} for p in pairs],
              open(os.path.join(out, "pairs.json"), "w"), indent=1)
    from collections import Counter
    print(len(pairs), "pairs", Counter(p["verifier"] for p in pairs), Counter(p["model"] for p in pairs))


if __name__ == "__main__":
    main()
