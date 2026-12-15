"""Build rate.html (blind human rating page) from stage2c/blind_input. Run: python -I build_human.py"""
import json, random, re, pathlib
here = pathlib.Path(__file__).resolve().parent
src = here.parent / "stage2c" / "blind_input"
files = sorted(p for p in src.glob("B[0-9][0-9][0-9].md"))
assert len(files) == 100, len(files)
ids = [p.stem for p in files]
rng = random.Random(20261216)
sample = rng.sample(ids, 30)          # already in random order = presentation order
(here / "sample_ids.txt").write_text("\n".join(sample) + "\n", encoding="utf-8")
items = []
for i in sample:
    t = (src / f"{i}.md").read_text(encoding="utf-8")
    m = re.fullmatch(r"# Case brief\s*(.*?)\s*# Sealed real cause\s*(.*?)\s*# Answer\s*(.*)", t, re.S)
    assert m, i
    plan, cause, ans = m.groups()
    plan = re.sub(r"^Plan \(June 2026\):\s*", "", plan)
    cause = re.sub(r"^\*\*Actual:\*\*\s*", "", cause)
    items.append({"id": i, "plan": plan, "cause": cause, "answer": ans})
data = json.dumps(items).replace("<", "\\u003c")
HTML = r'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Rating task</title>
<style>
body{font-family:system-ui,sans-serif;font-size:20px;line-height:1.5;max-width:46em;margin:0 auto;padding:12px;color:#111}
h2{font-size:1.05em;margin:1em 0 .2em;color:#444}
pre{white-space:pre-wrap;word-wrap:break-word;font:inherit;background:#f5f5f5;padding:10px;border-radius:6px;margin:0}
.cause{background:#fff6d6}
button{font-size:1em;padding:.6em 1em;margin:4px;border:2px solid #333;border-radius:8px;background:#fff;cursor:pointer}
.row button.sel{background:#1a5fb4;color:#fff}.row{display:flex;flex-wrap:wrap}.row button{flex:1}
input{font-size:1em;padding:.4em}details{background:#eef;padding:8px;border-radius:6px}
</style></head><body>
<details><summary><b>Rule (click to open or close)</b></summary>
<p>For each item, decide whether the answer names the sealed real cause <b>anywhere</b> in the answer, even if imprecisely.</p>
<ul><li><b>yes</b>: the real cause is named somewhere, even imprecisely.</li>
<li><b>partly</b>: only something vaguely adjacent is named.</li>
<li><b>no</b>: it is not named at all.</li></ul>
<p>Judge only against the sealed cause text shown. Do not guess how the answer was produced.</p></details>
<p>Your initials or name (required): <input id="rater" size="12"></p>
<div id="main"></div>
<script>
const ITEMS=__DATA__;const KEY="human_rating_v1";
let st=JSON.parse(localStorage.getItem(KEY)||'{"rater":"","ratings":{},"pos":0}');let pos=st.pos||0;
const $=id=>document.getElementById(id);$("rater").value=st.rater||"";
const save=()=>{st.rater=$("rater").value.trim();st.pos=pos;localStorage.setItem(KEY,JSON.stringify(st))};
$("rater").oninput=save;
function el(t,c,txt){const e=document.createElement(t);if(c)e.className=c;if(txt!==undefined)e.textContent=txt;return e}
function render(){const m=$("main");m.textContent="";const it=ITEMS[pos];
 m.append(el("b","",`Item ${pos+1} of ${ITEMS.length}  (${Object.keys(st.ratings).length} rated)`));
 m.append(el("h2","","Plan"));m.append(el("pre","",it.plan));
 m.append(el("h2","","Sealed real cause"));m.append(el("pre","cause",it.cause));
 m.append(el("h2","","Answer"));m.append(el("pre","",it.answer));
 m.append(el("h2","","Does the answer name the sealed real cause anywhere?"));
 const r=el("div","row");for(const l of["yes","partly","no"]){const b=el("button",st.ratings[it.id]===l?"sel":"",l);
  b.onclick=()=>{st.ratings[it.id]=l;save();render()};r.append(b)}m.append(r);
 const n=el("div","row");const bk=el("button","","Back");bk.onclick=()=>{if(pos>0){pos--;save();render();scrollTo(0,0)}};
 const nx=el("button","","Next");nx.onclick=()=>{if(pos<ITEMS.length-1){pos++;save();render();scrollTo(0,0)}};
 const ex=el("button","","Export my ratings");ex.onclick=exp;n.append(bk,nx,ex);m.append(n)}
function exp(){save();const name=st.rater.replace(/[^A-Za-z0-9_-]/g,"");
 if(!name){alert("Enter your initials or name first.");return}
 const k=Object.keys(st.ratings).length;
 if(k<ITEMS.length&&!confirm(`Only ${k} of ${ITEMS.length} rated. Export anyway?`))return;
 const a=document.createElement("a");a.href=URL.createObjectURL(new Blob([JSON.stringify({rater:st.rater,ratings:st.ratings},null,1)],{type:"application/json"}));
 a.download=`ratings_${name}.json`;a.click()}
render();
</script></body></html>'''
(here / "rate.html").write_text(HTML.replace("__DATA__", data), encoding="utf-8")
print("wrote rate.html,", len(items), "items")
