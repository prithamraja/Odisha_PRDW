# -*- coding: utf-8 -*-
"""WP-D20 Part 0d: today's search vs the new search with plain facts, both on
gpt-6.2-sol, side by side, as one local HTML page (no model call).

    python DiscoverChat/experiments/wpd20/compare_pf_html.py

Writes local_only/wpd20/WPD20_sol_plainfacts_compare.html (local only: it
quotes the answers). Left: Part 0b's today's-search answers (matched run).
Right: Part 0d's new search with plain facts. The verdict per question is
the coding agent's reading (Part 0d of the report).
"""
from __future__ import annotations

import html
import json
import re

import common  # noqa: F401
from common import OUT

A_LABELS = ["m_A_pilot", "m_A_rest"]
B_LABELS = ["pf_B_pilot2", "pf_B_pilot", "pf_B_rest1", "pf_B_two02", "pf_B_two03"]
ORDER = ["L01", "L04", "L06", "T02", "T04", "T14", "GEO-06", "GEO-07", "GEO-12",
         "GEO-18", "GEO-19", "GEO-20", "GEO-22", "GEO-24", "GEO-26", "GEO-29",
         "GEO-30", "GEO-32", "TWO-01", "TWO-02", "TWO-03", "OPN-01", "OPN-03", "T13"]
VERDICT = {
    "OPN-01": ("new", "a full answer on implementation: status, gap against sanction, districts and sectors; today's is thinner"),
    "GEO-24": ("new", "explains the exceptions in plain words; today's says them in codes"),
    "L06": ("new", "has the gap split (drinking water 52.6% of the gap) and Kalimela's water-theme difference"),
    "T13": ("new", "a real overview of untied grants; today's is mostly about missing sanction records"),
    "GEO-12": ("new", "adds the gap, the 'no work type' exception and the photo concentration"),
    "GEO-07": ("new", "has today's gap point (2023-2024: 79.7% of the gap) plus two exceptions"),
    "GEO-20": ("new", "has the maintenance difference and its share of the gap"),
    "GEO-18": ("new", "slightly: everything today's has, plus one difference"),
    "L04": ("new", "slightly: the block contrast and the roads exception"),
    "GEO-29": ("new", "slightly: maintenance's 52.2% of the gap"),
    "T04": ("today", "the new answer has a false sentence caused by the plain-fact renderer (fixed since)"),
    "GEO-26": ("today", "the new answer has a false sentence caused by the plain-fact renderer (fixed since)"),
}
FALSE = ["covering 2 of its 4 Gram Panchayats",
         "The sample covers only 1 of Sheragada block’s 4 GPs, Sharagada, so it does not show how the other GPs are doing."]


def load(labels):
    out = {}
    for lab in labels:
        d = json.loads((OUT / "writer_trials" / f"{lab}.json").read_text(encoding="utf-8"))
        for r in d["results"]:
            out.setdefault(r["id"], r)
    return out


def body(text: str) -> str:
    esc = html.escape(text.strip())
    for f in FALSE:
        esc = esc.replace(html.escape(f), f'<mark title="false: see verdict">{html.escape(f)}</mark>')
    esc = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", esc)
    paras = [p.strip() for p in esc.split("\n\n") if p.strip()]
    return "".join(f"<p>{p.replace(chr(10), '<br>')}</p>" for p in paras)


def main() -> int:
    A, B = load(A_LABELS), load(B_LABELS)
    counts = {"new": 0, "today": 0, "equal": 0}
    rows = []
    for q in ORDER:
        a, b = A[q], B[q]
        v, why = VERDICT.get(q, ("equal", "about equal"))
        counts[v] += 1
        tag = {"new": "New search better", "today": "Today's better",
               "equal": "About equal"}[v]
        rows.append(f"""
<section id="{q}">
  <h2>{q}: {html.escape(a['question'])}</h2>
  <div class="verdict {v}"><b>{tag}</b> — {html.escape(why)}</div>
  <div class="pair">
    <div class="col"><h3>Today's search <span>(held judge picks, {a['findings']} records)</span></h3>{body(a['shown_text'] if not a['lost'] else a['attempt_prose'][-1])}</div>
    <div class="col"><h3>New search + plain facts <span>({b['findings']} fact lines + plain facts)</span></h3>{body(b['shown_text'] if not b['lost'] else b['attempt_prose'][-1])}</div>
  </div>
</section>""")
    toc = " · ".join(f'<a href="#{q}">{q}</a>' for q in ORDER)
    page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>WP-D20: today's search vs new search with plain facts (gpt-6.2-sol)</title>
<style>
 body {{ font-family: Georgia, 'Times New Roman', serif; margin: 0 auto; max-width: 1400px; padding: 24px; color: #222; background: #fafaf7; }}
 h1 {{ font-size: 1.5em; margin-bottom: 4px; }}
 .sub {{ color: #555; margin-bottom: 16px; line-height: 1.5; }}
 .toc {{ font-family: system-ui, sans-serif; font-size: .85em; margin: 12px 0 24px; line-height: 1.8; }}
 .toc a {{ color: #2a5d8f; text-decoration: none; }}
 section {{ border-top: 1px solid #ccc; padding-top: 14px; margin-top: 24px; }}
 h2 {{ font-size: 1.15em; margin: 0 0 8px; }}
 .verdict {{ font-family: system-ui, sans-serif; font-size: .9em; padding: 6px 10px; border-radius: 4px; margin-bottom: 10px; }}
 .verdict.new {{ background: #e6f2e6; }} .verdict.today {{ background: #fbe9e7; }} .verdict.equal {{ background: #eee; }}
 .pair {{ display: grid; grid-template-columns: 1fr 1fr; gap: 20px; }}
 .col {{ background: #fff; border: 1px solid #ddd; border-radius: 6px; padding: 4px 16px 10px; line-height: 1.5; font-size: .95em; }}
 .col h3 {{ font-family: system-ui, sans-serif; font-size: .9em; color: #444; }}
 .col h3 span {{ font-weight: normal; color: #777; }}
 mark {{ background: #ffd6d6; }}
 @media print {{ .toc {{ display: none; }} section {{ break-inside: avoid-page; }} }}
 @media (max-width: 900px) {{ .pair {{ grid-template-columns: 1fr; }} }}
</style></head><body>
<h1>Today's search vs the new search with plain facts</h1>
<div class="sub">Both on gpt-6.2-sol, live writer prompt, same number of records per question, whole place sheets and the calculator on both sides (WP-D20 Parts 0b and 0d, 2026-12-09). Answers as the officer would see them; all 48 passed the number check. Verdicts are one reader's judgement, one run per question: <b>new search better {counts['new']}</b>, <b>today's better {counts['today']}</b>, <b>about equal {counts['equal']}</b>. Highlighted sentences are false, caused by the plain-fact renderer (fixed since, not rerun).</div>
<div class="toc">{toc}</div>
{''.join(rows)}
</body></html>"""
    path = OUT / "WPD20_sol_plainfacts_compare.html"
    path.write_text(page, encoding="utf-8")
    print(path, counts)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
