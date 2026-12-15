"""Second (non-Claude) outcome scorer for stage 2 / 2b. Usage (key from paper-orchestra .env loaded by judge8-style env): python -I score_gemini.py"""
import json, os, re, time, urllib.request, urllib.error, truststore
truststore.inject_into_ssl()
import dotenv
dotenv.load_dotenv(os.path.join(os.path.expanduser("~"), "paper-orchestra", ".env"))
MODEL = "gemini-3.1-flash-lite"; S2 = "stage2/"
sealed = {m.group(1): m.group(2).strip() for m in re.finditer(r"^## (N\d+)\s*\n(.*?)(?=^## N\d+|\Z)", open(S2 + "sealed_new.md", encoding="utf-8").read(), flags=re.M | re.S)}
def cases(p): return {m.group(1): m.group(2).strip() for m in re.finditer(r"^## (N\d+)\s*\n(.*?)(?=^## N\d+|\Z)", open(p, encoding="utf-8").read(), flags=re.M | re.S)}
def ask(prompt):
    body = {"contents": [{"parts": [{"text": prompt}]}], "generationConfig": {"temperature": 0, "responseMimeType": "application/json"}}
    req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent", json.dumps(body).encode(),
        {"Content-Type": "application/json", "User-Agent": "idea-forge/2 (research tool)", "x-goog-api-key": os.environ["GEMINI_API_KEY"]})
    for a in range(8):
        try:
            with urllib.request.urlopen(req, timeout=120) as r: return json.load(r)["candidates"][0]["content"]["parts"][0]["text"]
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 503): time.sleep(10 * (a + 1)); continue
            raise
    raise RuntimeError("gave up")
out = {}
for name, path in (("main", S2 + "blind_lists.md"), ("b", S2 + "blind_lists_b.md")):
    out[name] = {}
    for c, txt in cases(path).items():
        letters = re.findall(r"### List (\w)", txt)
        p = (f"Score anonymous top-3 lists against the true cause.\nTRUE CAUSE AND RUBRIC:\n{sealed[c]}\n\nLISTS:\n{txt}\n\n"
             "For each list give a score 0-3 using the rubric scale (3 names the real cause precisely; 2 imprecisely; 1 an adjacent contributing factor; 0 misses). "
             f"Reply as JSON only: {{{', '.join(chr(34)+l+chr(34)+': <0-3>' for l in letters)}}}")
        out[name][c] = json.loads(ask(p)); print(name, c, out[name][c], flush=True)
json.dump(out, open("scores_gemini.json", "w"), indent=1)
