"""Download selected files of benchflow/skillsbench-trajectories-apr2026 into data/ (untrusted). Usage: python -I fetch.py <data_dir> <suffix> [<suffix> ...]"""
import json, os, sys, urllib.request, urllib.parse
UA = {"User-Agent": "idea-forge/2 (research tool)"}
REPO = "benchflow/skillsbench-trajectories-apr2026"
out, suffixes = sys.argv[1], sys.argv[2:]
d = json.loads(urllib.request.urlopen(urllib.request.Request(f"https://huggingface.co/api/datasets/{REPO}", headers=UA), timeout=30).read())
want = [s["rfilename"] for s in d["siblings"] if s["rfilename"].startswith("jobs/") and any(s["rfilename"].endswith(x) for x in suffixes)]
n = 0
for f in want:
    dst = os.path.join(out, *f.split("/"))
    if os.path.exists(dst):
        continue
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    url = f"https://huggingface.co/datasets/{REPO}/resolve/main/" + urllib.parse.quote(f)
    data = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read()
    open(dst, "wb").write(data); n += 1
print(f"{len(want)} matched, {n} downloaded")
