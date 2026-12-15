"""Check that the Groq and Gemini keys work. Prints status and model counts only, never a key.
Run with the paper-orchestra venv python:  keys_check.py"""
import json, os, urllib.request
import truststore; truststore.inject_into_ssl()   # certificate checking stays ON
import dotenv

HERE = os.path.dirname(os.path.abspath(__file__))
dotenv.load_dotenv(os.path.join(HERE, ".env"))                      # GROQ_API_KEY
dotenv.load_dotenv(os.path.join(os.path.expanduser("~"), "paper-orchestra", ".env"))           # GEMINI_API_KEY (loaded into memory only)

def get(url, headers):
    req = urllib.request.Request(url, headers={"User-Agent": "idea-forge/2 (research tool)", **headers})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

for name, url, hdr in [
    ("groq", "https://api.groq.com/openai/v1/models", {"Authorization": "Bearer " + os.environ.get("GROQ_API_KEY", "")}),
    ("gemini", "https://generativelanguage.googleapis.com/v1beta/models", {"x-goog-api-key": os.environ.get("GEMINI_API_KEY", "")}),
]:
    try:
        d = get(url, hdr)
        ids = [m.get("id") or m.get("name") for m in d.get("data", d.get("models", []))]
        print(name, "OK", len(ids), "models:", ", ".join(sorted(ids))[:700])
    except Exception as e:
        print(name, "FAILED", type(e).__name__, str(e)[:150])
