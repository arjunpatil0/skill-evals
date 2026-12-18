"""Judge/scorer for `skilltest --judge-cmd`: reads a prompt on stdin, asks Gemini, prints the answer.

    set GEMINI_API_KEY=...            (Windows)   export GEMINI_API_KEY=...   (macOS/Linux)
    skilltest --skill SKILL.md --judge-cmd "python examples/gemini_judge.py"

Standard library only. Override the model with GEMINI_JUDGE_MODEL (default gemini-3.8-flash).
"""
import json, os, sys, time, urllib.error, urllib.request

key = os.environ.get("GEMINI_API_KEY") or sys.exit("GEMINI_API_KEY is not set")
model = os.environ.get("GEMINI_JUDGE_MODEL", "gemini-3.8-flash")
url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
body = json.dumps({"contents": [{"parts": [{"text": sys.stdin.read()}]}]}).encode()

for attempt in range(5):  # exponential backoff on rate limits and overload
    req = urllib.request.Request(url, body, {"Content-Type": "application/json", "x-goog-api-key": key})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            parts = json.load(r)["candidates"][0]["content"]["parts"]
        print("".join(p.get("text", "") for p in parts).strip())
        break
    except urllib.error.HTTPError as e:
        if e.code in (429, 503) and attempt < 4:
            time.sleep(2 ** attempt * 2)
            continue
        sys.exit(f"Gemini error {e.code}: {e.read().decode()[:200]}")
