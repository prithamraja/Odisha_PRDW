import sys, json, time, re
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, str(Path(__file__).parent))
from dotenv import dotenv_values
from openai import OpenAI
import prompts, importlib
cases=importlib.import_module(sys.argv[3] if len(sys.argv)>3 else 'cases')
cl = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=dotenv_values(sys.argv[1])["OPENROUTER_API_KEY"], timeout=30, max_retries=3)
HOST=sys.argv[4]
reps, pilot = int(sys.argv[2]), False
jobs=[]
for i,(m,q,e) in enumerate(cases.READ_CASES): jobs.append(("READ",i,f"Conversation so far:\n{m}\n\nOfficer's new message: {q}",e,q))
for i,(u,a,b) in enumerate(cases.WRITE_CASES): jobs.append(("WRITE",i,u,(a,b),u.split("new words: ")[1]))
for i,(u,e) in enumerate(cases.TABLE_CASES): jobs.append(("TABLE",i,u,e,u.split("words: ")[1]))
if pilot: jobs=[jobs[0],[j for j in jobs if j[0]=="WRITE"][0],[j for j in jobs if j[0]=="TABLE"][0]]
def ok(k,e,o):
    if k=="READ":
        L=[[x.strip() for x in l.split("|")] for l in o.splitlines() if l.strip()]
        return len(L)==len(e) and all(len(l)>=3 and l[0] in a.split("|") and l[1] in b.split("|") for l,(a,b) in zip(L,e))
    t=o.lower()
    if k=="WRITE": return all(any(y in t for y in x.split('|')) for x in e[0]) and not any(x in t for x in e[1])
    return any(t.startswith(x) for x in e)
def go(j):
    k,i,u,e,q=j; s=time.time()
    r=cl.chat.completions.create(model="google/gemma-4-31b-it",messages=[{"role":"system","content":getattr(prompts,k)},{"role":"user","content":u}],max_tokens=300,temperature=0,extra_body={"provider":{"order":[HOST],"allow_fallbacks":False},"usage":{"include":True}})
    o=(r.choices[0].message.content or "").strip()
    return k,i,q,o,ok(k,e,o),r.usage.prompt_tokens,r.usage.completion_tokens,time.time()-s,getattr(r.usage,"cost",None) or 0
jobs=(jobs[:1]+[j for j in jobs if j[0]=="WRITE"][:1]+[j for j in jobs if j[0]=="TABLE"][:1]) if reps==0 else jobs*reps; assert len(jobs)<=150
with ThreadPoolExecutor(12) as ex: R=list(ex.map(go,jobs))
Path(__file__).with_name(f"gemma_{cases.__name__}.json").write_text(json.dumps(R,ensure_ascii=False,indent=1),encoding="utf8")
out=sys.stdout.reconfigure(encoding="utf8")
for k in ("READ","WRITE","TABLE"):
    r=[x for x in R if x[0]==k]; ts=sorted(x[7] for x in r)
    print(k, sum(x[4] for x in r),"/",len(r),"median s",round(ts[len(ts)//2],1))
    for i in sorted({x[1] for x in r}):
        g=[x for x in r if x[1]==i]
        if pilot or not all(x[4] for x in g): print("  ",g[0][2],"->",sum(x[4] for x in g),"/",len(g),sorted({x[3] for x in g}))
print("calls",len(R),"tokens in",sum(x[5] for x in R),"out",sum(x[6] for x in R),"cost $",round(sum(x[8] for x in R),4))
