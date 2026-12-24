"""Turn ask_conversations.json into ask_conversations.html, the page a person reviews."""
import html, json, sys
from pathlib import Path

e = html.escape
DO = dict(answer="Answer", calculate="Work out from the table", ask="Ask back", show_again="Show again",
          reply="Short reply", research="Send to Research", no_data="Say it has no data", already_shown="Say it is already shown")
YEARS = lambda v: ", ".join(f"{y[:4]}-{y[7:]}" for y in (v if isinstance(v, list) else [v]))

CSS = """
:root{--ink:#1d2330;--soft:#5b6475;--line:#dfe3ea;--bg:#f5f6f9;--card:#fff;--me:#e3ecfb;--kept:#e5f3ea;--keptink:#1c6237;--ask:#fdf1dc;--askink:#7a4d00}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 system-ui,Segoe UI,sans-serif}
main{max-width:1040px;margin:0 auto;padding:28px 20px 90px}h1{font-size:27px;margin:0 0 6px}h2{font-size:21px;margin:40px 0 10px}
p{margin:6px 0;max-width:72ch}nav{display:flex;flex-wrap:wrap;gap:8px;margin:16px 0}nav a{border:1px solid var(--line);background:var(--card);border-radius:16px;padding:4px 12px;color:var(--ink);text-decoration:none;font-size:14px}
section.c{background:var(--card);border:1px solid var(--line);border-radius:10px;margin:14px 0;overflow:hidden}section.c h3{font-size:17px;margin:0;padding:11px 16px;border-bottom:1px solid var(--line)}
h3 span{color:var(--soft);font-weight:400;margin-right:8px}.r{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,8fr) 92px;gap:16px;padding:11px 16px;border-top:1px solid var(--line)}
.r:first-of-type{border-top:0}.q{background:var(--me);border-radius:10px;padding:7px 11px;align-self:start;overflow-wrap:anywhere}.q small{color:var(--soft);margin-right:6px}
.p+.p{margin-top:10px}.p b{font-weight:600}.t{color:var(--soft)}.t strong{color:var(--ink);font-weight:600}.k{display:inline-block;border-radius:4px;padding:0 7px;font-size:13px;background:var(--kept);color:var(--keptink);margin-right:6px}
.o{display:inline-block;border-radius:4px;padding:0 7px;font-size:13px;background:var(--ask);color:var(--askink);margin-right:6px}.n{color:var(--soft);font-size:14.5px;margin-top:4px}.gap{padding:6px 16px;background:var(--bg);color:var(--soft);font-size:14px;border-top:1px solid var(--line)}
label{font-size:13px;color:var(--soft);display:block;cursor:pointer}textarea{grid-column:1/-1;width:100%;font:inherit;padding:7px;border:1px solid var(--line);border-radius:6px;display:none}.bad textarea{display:block}.bad{background:#fff8f6}
#bar{position:fixed;bottom:0;left:0;right:0;background:var(--card);border-top:1px solid var(--line);padding:10px 20px;display:flex;gap:14px;align-items:center;justify-content:center}
button{font:inherit;padding:6px 14px;border:1px solid var(--ink);border-radius:6px;background:var(--ink);color:#fff;cursor:pointer}
@media(max-width:720px){.r{grid-template-columns:1fr}}
"""
JS = """
const K='ask-conv-notes';let s={};try{s=JSON.parse(localStorage.getItem(K)||'{}')}catch(e){}
const rows=[...document.querySelectorAll('.r')],n=document.getElementById('n');
function save(){try{localStorage.setItem(K,JSON.stringify(s))}catch(e){}const c=Object.keys(s).length;n.textContent=c?c+(c==1?' message marked':' messages marked'):'Nothing marked yet'}
rows.forEach(r=>{const b=r.querySelector('input'),t=r.querySelector('textarea'),i=r.id;if(i in s){b.checked=true;t.value=s[i];r.classList.add('bad')}
b.onchange=()=>{r.classList.toggle('bad',b.checked);if(b.checked){s[i]=t.value;t.focus()}else delete s[i];save()};t.oninput=()=>{s[i]=t.value;save()}});save();
document.getElementById('copy').onclick=async()=>{const x=Object.keys(s).sort().map(i=>i.replace('-',' message ')+' ('+document.getElementById(i).dataset.q+'): '+(s[i]||'not right')).join('\\n');
try{await navigator.clipboard.writeText(x||'No changes');n.textContent='Copied. Paste it into the chat.'}catch(e){prompt('Copy this:',x)}};
"""


def part(p):
    if p["do"] == "answer":
        d, f, tags = p["details"], p["from"], []
        if f.get("place") == "kept":
            tags.append(" and ".join(f["kept"]))
        if f.get("year") == "kept": tags.append(YEARS(d["date_range"]))
        chips = "".join(f'<span class="k">{e(t)} carried over</span>' for t in tags)
        return f'<div class="p"><b>{e(p["means"])}</b><div class="t">{chips}From the data: <strong>{e(p["truth"])}</strong></div></div>'
    s = f'<div class="p"><span class="o">{DO[p["do"]]}</span><b>{e(p["means"])}</b>'
    if p.get("truth"): s += f'<div class="t">From the table: <strong>{e(p["truth"])}</strong></div>'
    if p.get("why"): s += f'<div class="n">{e(p["why"])}</div>'
    return s + "</div>"


def write(here):
    data = json.loads((here / "ask_conversations.json").read_text(encoding="utf8"))
    cs = data["conversations"]; groups = list(dict.fromkeys(c["group"] for c in cs))
    total = sum(len(c["messages"]) for c in cs)
    o = [f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Ask test conversations</title><style>{CSS}</style></head><body><main>',
         "<h1>Ask test conversations</h1>",
         f"<p>{len(cs)} conversations, {total} messages. On the left is what the officer types. On the right is what Ask should understand, and the true answer from the sample data.</p>",
         "<p>Tick <em>Not right</em> beside anything you disagree with and say why. Then use the button at the bottom to copy your notes into the chat. Today's date is taken as 23 December 2026, so \"last year\" is 2025-26.</p>", "<nav>"]
    o += [f'<a href="#g{i}">{e(g)} ({sum(c["group"] == g for c in cs)})</a>' for i, g in enumerate(groups)] + ["</nav>"]
    for i, g in enumerate(groups):
        o.append(f'<h2 id="g{i}">{e(g)}</h2>')
        for c in (c for c in cs if c["group"] == g):
            o.append(f'<section class="c"><h3><span>{c["id"]}</span>{e(c["title"])}</h3>')
            for m in c["messages"]:
                if m["gap_minutes"]: o.append(f'<div class="gap">{m["gap_minutes"]} minutes later</div>')
                note = f'<div class="n">{e(m["note"])}</div>' if m["note"] else ""
                o.append(f'<div class="r" id="{c["id"]}-{m["n"]}" data-q="{e(m["text"])}"><div class="q"><small>{m["n"]}</small>{e(m["text"])}</div>'
                         f'<div>{"".join(map(part, m["expect"]))}{note}</div><label><input type="checkbox"> Not right</label><textarea rows="2" aria-label="What should it be?" placeholder="What should it be?"></textarea></div>')
            o.append("</section>")
    o.append(f'</main><div id="bar"><span id="n"></span><button id="copy">Copy my notes</button></div><script>{JS}</script></body></html>')
    (here / "ask_conversations.html").write_text("\n".join(o), encoding="utf8", newline="\n")


if __name__ == "__main__":
    write(Path(__file__).resolve().parent)
