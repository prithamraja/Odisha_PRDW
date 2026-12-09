# -*- coding: utf-8 -*-
"""WP-D20: one local HTML page to read the two arms' answers side by side.

    python DiscoverChat/experiments/wpd20/compare_html.py

Writes local_only/wpd20/WPD20_compare.html (local only: the answers are built
from the full list of findings). No model is called.

Per question: the question, the two answers (the kept answer, or the writer's
last try when it was lost), a few numbers, and round 1's left-out lines.
Sentences that carry an odd-one-out point about the named place (T6's
matching rule) can be highlighted; source tags can be shown.
"""
from __future__ import annotations

import html
import json
import pickle
import re

import common  # noqa: F401
from common import OUT, phrase
from t6_measures import SPLIT_WORDS, forms

ORDER = ["L01", "L04", "L06", "T02", "T04", "T14", "GEO-06", "GEO-07", "GEO-12",
         "GEO-18", "GEO-19", "GEO-20", "GEO-22", "GEO-24", "GEO-26", "GEO-29",
         "GEO-30", "GEO-32", "TWO-01", "TWO-02", "TWO-03", "OPN-01", "OPN-03",
         "T13"]
LABELS = {"A": ["wpd20_A_pilot", "wpd20_A_rest"],
          "B": ["wpd20_B_pilot", "wpd20_B_rest"]}
TAG = re.compile(r"\[([^\[\]\n]{1,60})\]")


def facts_for(q, by_fid):
    out = []
    twin = {}
    for g in q["names"]:
        fs = set()
        for f, v in g:
            fs |= set(forms(f, v))
        for nm in g:
            twin[nm] = fs
    for ln in q["lines"]:
        if not ln["kind"].startswith("differs"):
            continue
        does = ln["instead"] or ln["category"]
        bases = {by_fid[fid]["base"] for fid in ln["fids"]}
        out.append((twin[ln["name"]], does, ln["breakdown"], bases))
    return out


def matches(sentence: str, facts) -> bool:
    s = TAG.sub(" ", sentence).lower()
    for place_forms, does, bd, bases in facts:
        if not any(f in s for f in place_forms):
            continue
        if isinstance(does, tuple) and does and all(
                any(f in s for f in forms(bd, v)) for v in does):
            return True
        if any(w in s for w in SPLIT_WORDS.get(bd, [phrase(bd)])):
            for base in bases:
                if not base or any(any(f in s for f in forms(d, v)) for d, v in base):
                    return True
    return False


def inline(text: str) -> str:
    """Escape, then bold and source tags."""
    t = html.escape(text)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = TAG.sub(lambda m: f'<span class="tag">{m.group(1)}</span>', t)
    return t


def render(text: str, facts) -> tuple:
    """Markdown-ish answer -> HTML, each sentence wrapped; count marked."""
    out, in_list, marked = [], False, 0
    for raw in (text or "").splitlines():
        line = raw.rstrip()
        if not line.strip():
            if in_list:
                out.append("</ul>")
                in_list = False
            continue
        bullet = re.match(r"^\s*[-*]\s+(.*)$", line)
        body = bullet.group(1) if bullet else line
        lead = ""
        head = re.match(r"^\*\*(.+?)\*\*\s*(.*)$", body)
        if head:
            lead = f"<strong>{inline(head.group(1))}</strong> "
            body = head.group(2)
        protected = re.sub(r"(?<=\d)\.(?=\d)", "\x00", body)
        parts = [p.replace("\x00", ".") for p in re.split(r"(?<=[.!?])\s+(?=\S)", protected)]
        # a run of tags after a full stop belongs to the sentence before
        sents = []
        for p in parts:
            m = re.match(r"^((?:\s*\[[^\[\]\n]{1,60}\])+)\s*(.*)$", p)
            if m and sents:
                sents[-1] += " " + m.group(1).strip()
                if m.group(2).strip():
                    sents.append(m.group(2))
            else:
                sents.append(p)
        pieces = []
        for s in sents:
            if not s.strip():
                continue
            hit = matches(s, facts)
            marked += hit
            pieces.append(f'<span class="s{" hit" if hit else ""}">{inline(s)}</span>')
        content = lead + " ".join(p for p in pieces if p.strip())
        if bullet:
            if not in_list:
                out.append("<ul>")
                in_list = True
            out.append(f"<li>{content}</li>")
        else:
            if in_list:
                out.append("</ul>")
                in_list = False
            out.append(f"<p>{content}</p>")
    if in_list:
        out.append("</ul>")
    return "\n".join(out), marked


def main() -> int:
    Q = pickle.load(open(OUT / "fact_lines_by_q.pkl", "rb"))
    by_fid = {f["fid"]: f for f in pickle.load(open(OUT / "clean.pkl", "rb"))}
    t6 = json.load(open(OUT / "t6_all.json", encoding="utf-8"))
    runs = {arm: {r["id"]: r for lab in labs for r in json.load(
        open(OUT / "writer_trials" / f"{lab}.json", encoding="utf-8"))["results"]}
        for arm, labs in LABELS.items()}
    tot = t6["totals"]

    nav, sections = [], []
    for qid in ORDER:
        q, m = Q[qid], t6["questions"][qid]
        facts = facts_for(q, by_fid)
        nav.append(f'<a href="#{qid}">{qid}</a>')
        cols = []
        for arm, title in (("A", "Today's search"), ("B", "New search")):
            r, s = runs[arm][qid], m[arm]
            lost = r["lost"]
            text = r["tagged"] if not lost else (r["attempt_prose"][-1] if r["attempt_prose"] else "")
            body, marked = render(text, facts)
            cost = s["writer_usd"] + (s.get("round1_usd", 0) if arm == "B" else 0)
            sub = ("held judge picks, 8 handed to the writer" if arm == "A"
                   else "20 fact lines picked by round 1")
            state = ('<span class="badge lost">Lost on the number check: the officer would see the plain sentences. Shown: the writer\'s last try.</span>'
                     if lost else '<span class="badge kept">Kept</span>')
            stats = (f'<div class="stats"><span><b>{s["fact_groups_matched"]}</b> odd-one-out points</span>'
                     f'<span><b>{marked}</b> highlighted sentences</span>'
                     f'<span><b>{s["records_cited"]}</b> records cited</span>'
                     f'<span><b>{s["words"]}</b> words</span>'
                     f'<span>USD {cost:.2f}</span></div>')
            cols.append(f'<article class="arm arm{arm}"><header><h3>{title}</h3>'
                        f'<div class="sub">{sub}</div>{state}{stats}</header>'
                        f'<div class="answer">{body}</div></article>')
        left = m["B"].get("left_out") or []
        lo = ""
        if left:
            items = "".join(f"<li>{html.escape(x['sentence'])}</li>" for x in left)
            n10 = min(10, sum(1 for ln in q["lines"] if ln["kind"] == "differs-instead"))
            lo = (f'<details><summary>Round 1 left out {len(left)} of the {n10} broadest '
                  f'"does something else instead" lines for this question</summary><ul class="lo">{items}</ul></details>')
        sections.append(
            f'<section id="{qid}"><h2><span class="qid">{qid}</span> {html.escape(q["question"])}</h2>'
            f'<div class="meta">The analysis holds {m["fact_groups"]} odd-one-out points '
            f'({m["facts"]:,} findings\' worth) about what this question names.</div>'
            f'<div class="cols">{"".join(cols)}</div>{lo}</section>')

    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>WP-D20: today's search and the new search, side by side</title>
<style>
:root {{
  --bg: #fbfaf8; --fg: #1d1d1b; --muted: #6b6a66; --line: #e4e1db; --card: #ffffff;
  --a: #4a6fa5; --b: #2f8a6b; --hit: #fff1b8; --lost: #fde8e4; --lostfg: #9a3412;
  --kept: #e3f4ea; --keptfg: #1f6f47; --tag: #8a8780;
}}
@media (prefers-color-scheme: dark) {{
  :root {{ --bg: #161615; --fg: #ecebe8; --muted: #a3a19b; --line: #33322f; --card: #1f1f1d;
    --a: #8fb0e0; --b: #6fc8a6; --hit: #5a4a12; --lost: #3b1d17; --lostfg: #f3a58e;
    --kept: #173126; --keptfg: #8fd9b1; --tag: #8a8780; }}
}}
* {{ box-sizing: border-box; }}
body {{ margin: 0; background: var(--bg); color: var(--fg);
  font: 16px/1.6 system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; }}
.top {{ position: sticky; top: 0; z-index: 5; background: var(--bg); border-bottom: 1px solid var(--line);
  padding: 10px 24px; display: flex; flex-wrap: wrap; gap: 6px 14px; align-items: center; }}
.top nav {{ display: flex; flex-wrap: wrap; gap: 4px; }}
.top nav a {{ font-size: 13px; padding: 2px 8px; border: 1px solid var(--line); border-radius: 999px;
  color: var(--fg); text-decoration: none; }}
.top nav a:hover {{ border-color: var(--muted); }}
.top label {{ font-size: 14px; color: var(--muted); white-space: nowrap; cursor: pointer; }}
main {{ max-width: 1400px; margin: 0 auto; padding: 8px 24px 80px; }}
h1 {{ font-size: 26px; margin: 28px 0 6px; }}
.intro {{ color: var(--muted); max-width: 70ch; }}
table.sum {{ border-collapse: collapse; margin: 18px 0 8px; font-size: 15px; }}
table.sum td, table.sum th {{ padding: 6px 14px; border-bottom: 1px solid var(--line); text-align: left; }}
table.sum th {{ font-weight: 600; color: var(--muted); }}
table.sum td.num {{ text-align: right; font-variant-numeric: tabular-nums; }}
section {{ margin-top: 44px; scroll-margin-top: 70px; }}
h2 {{ font-size: 21px; margin: 0 0 4px; }}
.qid {{ display: inline-block; font-size: 13px; font-weight: 600; color: var(--muted);
  border: 1px solid var(--line); border-radius: 6px; padding: 1px 7px; margin-right: 6px; vertical-align: 3px; }}
.meta {{ color: var(--muted); font-size: 14px; margin-bottom: 14px; }}
.cols {{ display: grid; grid-template-columns: 1fr 1fr; gap: 18px; }}
@media (max-width: 900px) {{ .cols {{ grid-template-columns: 1fr; }} }}
.arm {{ background: var(--card); border: 1px solid var(--line); border-radius: 10px; padding: 18px 22px; }}
.armA {{ border-top: 4px solid var(--a); }} .armB {{ border-top: 4px solid var(--b); }}
.arm h3 {{ margin: 0; font-size: 17px; }}
.armA h3 {{ color: var(--a); }} .armB h3 {{ color: var(--b); }}
.sub {{ color: var(--muted); font-size: 13px; margin-bottom: 8px; }}
.badge {{ display: block; font-size: 13px; padding: 5px 10px; border-radius: 6px; margin: 6px 0; }}
.badge.lost {{ background: var(--lost); color: var(--lostfg); }}
.badge.kept {{ background: var(--kept); color: var(--keptfg); display: inline-block; }}
.stats {{ display: flex; flex-wrap: wrap; gap: 4px 16px; font-size: 13px; color: var(--muted);
  padding-bottom: 10px; border-bottom: 1px solid var(--line); }}
.stats b {{ color: var(--fg); }}
.answer p {{ margin: 0.7em 0; }}
.answer ul {{ margin: 0.4em 0 0.8em; padding-left: 1.3em; }}
.answer li {{ margin: 0.25em 0; }}
body.hl .s.hit {{ background: var(--hit); border-radius: 3px; box-decoration-break: clone; -webkit-box-decoration-break: clone; }}
.tag {{ display: none; font-size: 11px; color: var(--tag); border: 1px solid var(--line); border-radius: 4px;
  padding: 0 4px; margin-left: 2px; vertical-align: 1px; font-family: ui-monospace, Consolas, monospace; }}
body.tags .tag {{ display: inline; }}
details {{ margin-top: 12px; font-size: 14px; }}
summary {{ cursor: pointer; color: var(--muted); }}
ul.lo li {{ margin: 6px 0; }}
.key {{ background: var(--hit); padding: 0 4px; border-radius: 3px; }}
</style>
</head>
<body class="hl">
<div class="top">
  <nav>{"".join(nav)}</nav>
  <label><input type="checkbox" id="hl" checked> Highlight odd-one-out points</label>
  <label><input type="checkbox" id="tg"> Show sources</label>
</div>
<main>
<h1>Today's search and the new search, side by side</h1>
<p class="intro">The same 24 questions, the same writer (Claude Sonnet 5.5) and the same place sheets.
<b>Today's search</b> hands the writer the held judge picks. <b>The new search</b> hands it 20 fact lines
that a first model call picked from everything the analysis holds about the names asked, with code-added findings and rupee figures.
<span class="key">Highlighted</span> sentences carry a point where the named place does something different from most places,
by the test's matching rule (it can miss paraphrases).</p>
<table class="sum">
<tr><th></th><th>Today's search</th><th>New search</th></tr>
<tr><td>Odd-one-out points kept, all 24 questions</td><td class="num">{int(tot["A_fact_groups_matched"])}</td><td class="num">{int(tot["B_fact_groups_matched"])}</td></tr>
<tr><td>Answers lost on the number check</td><td class="num">{int(tot["A_lost"])} of 24</td><td class="num">{int(tot["B_lost"])} of 24</td></tr>
<tr><td>Records cited</td><td class="num">{int(tot["A_records_cited"])}</td><td class="num">{int(tot["B_records_cited"])}</td></tr>
<tr><td>Cost (USD)</td><td class="num">{tot["A_writer_usd"]:.2f}</td><td class="num">{tot["B_writer_usd"] + tot["B_round1_usd"]:.2f}</td></tr>
</table>
<p class="intro">A lost answer is shown as the writer's last try; an officer would see the plain fall-back sentences instead.</p>
{"".join(sections)}
</main>
<script>
const b = document.body;
document.getElementById('hl').addEventListener('change', e => b.classList.toggle('hl', e.target.checked));
document.getElementById('tg').addEventListener('change', e => b.classList.toggle('tags', e.target.checked));
</script>
</body>
</html>
"""
    path = OUT / "WPD20_compare.html"
    path.write_text(page, encoding="utf-8")
    print(f"wrote {path} ({len(page):,} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
