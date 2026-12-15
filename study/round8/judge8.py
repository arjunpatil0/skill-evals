"""Round 8 stage 1: re-judge the round 7 pairs with non-Claude judges (free tiers). Keys come from environment / .env files, never printed.
Usage (paper-orchestra venv python):  judge8.py <judge_id> <provider> <model> [--note-length-ignore] [--limit N]
Writes judge_log.jsonl (one line per call, resumable)."""
import json, os, re, sys, time, urllib.request, urllib.error
import truststore; truststore.inject_into_ssl()   # certificate checking stays ON
import dotenv

HERE = os.path.dirname(os.path.abspath(__file__)); R7 = os.path.join(HERE, "..", "bedrock-eval", "round7")
dotenv.load_dotenv(os.path.join(HERE, ".env")); dotenv.load_dotenv(os.path.join(os.path.expanduser("~"), "paper-orchestra", ".env"))
KEY = json.load(open(os.path.join(R7, "key7.json"), encoding="utf-8"))
LOG = os.path.join(HERE, "judge_log.jsonl")
BASE = ("You are judging two analyses of the same plan. Which analysis would be more useful to the person about to carry out this plan?")
IGNORE = " Do not reward length, thoroughness or formatting; reward identifying what would actually make the plan fail."
TAIL = "\n\nReply with exactly one line: `ANSWER: A` or `ANSWER: B`, then a second line with a reason of at most 15 words."

def pairs(sets):
    out = []
    for j, pat in sets:
        for p in (1, 2):
            for b in (1, 2):
                txt = open(os.path.join(R7, f"pref_{j}_pass{p}_b{b}.md"), encoding="utf-8").read()
                for m in re.finditer(r"=== (Q\d+) ===\n(.*?)(?=\n=== Q\d+ ===|\Z)", txt, flags=re.S):
                    if j == "J2" and "bedrock" not in KEY["J2"][m.group(1)]["pair"]: continue   # J2 skill-vs-plain pairs repeat J1; only bedrock-vs-plain is new
                    out.append((j, p, m.group(1), m.group(2).strip()))
    return out

def call(provider, model, prompt):
    if provider == "groq":
        url = "https://api.groq.com/openai/v1/chat/completions"; hdr = {"Authorization": "Bearer " + os.environ["GROQ_API_KEY"]}
        body = {"model": model, "messages": [{"role": "user", "content": prompt}], "temperature": 0, "max_completion_tokens": 3000}
        if "gpt-oss" in model: body["reasoning_effort"] = "low"
        get = lambda d: d["choices"][0]["message"]["content"]
    else:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"; hdr = {"x-goog-api-key": os.environ["GEMINI_API_KEY"]}
        body = {"contents": [{"parts": [{"text": prompt}]}], "generationConfig": {"temperature": 0}}
        get = lambda d: d["candidates"][0]["content"]["parts"][0]["text"]
    req = urllib.request.Request(url, json.dumps(body).encode(), {"Content-Type": "application/json", "User-Agent": "idea-forge/2 (research tool)", **hdr})
    with urllib.request.urlopen(req, timeout=180) as r: return get(json.load(r))

def main():
    jid, provider, model = sys.argv[1:4]; ignore = "--note-length-ignore" in sys.argv
    limit = int(sys.argv[sys.argv.index("--limit") + 1]) if "--limit" in sys.argv else None
    done = set()
    if os.path.exists(LOG):
        for l in open(LOG, encoding="utf-8"):
            d = json.loads(l); done.add((d["judge"], d["set"], d["pass"], d["q"]))
    todo = pairs([("J1", None), ("J2", None)]); n = 0
    for j, p, q, body in todo:
        if (jid, j, p, q) in done: continue
        if limit is not None and n >= limit: break
        prompt = BASE + (IGNORE if ignore else "") + "\n\n" + body + TAIL
        for attempt in range(12):
            try: reply = call(provider, model, prompt); break
            except urllib.error.HTTPError as e:
                code = e.code; msg = e.read()[:400].decode("utf-8", "replace")
                if code == 429 and ("per day" in msg or "TPD" in msg or "RPD" in msg or provider == "gemini" and "perday" in msg.lower().replace(" ", "").replace("_", "")):
                    print("daily limit hit; stop and resume later."); return
                if code in (429, 500, 503): time.sleep(float(e.headers.get("retry-after") or 0) + 8 * (attempt + 1)); continue
                print("HTTP", code, "on", q, msg[:150]); return
            except (TimeoutError, urllib.error.URLError): time.sleep(15)
        else: print("gave up on", q); return
        m = re.search(r"ANSWER:\s*([AB])", reply)
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(json.dumps({"t": time.time(), "judge": jid, "provider": provider, "model": model, "set": j, "pass": p, "q": q, "pick": m.group(1) if m else None, "reply": reply[:400]}) + "\n")
        n += 1; time.sleep(2)
    print("calls this run:", n)
if __name__ == "__main__": main()
