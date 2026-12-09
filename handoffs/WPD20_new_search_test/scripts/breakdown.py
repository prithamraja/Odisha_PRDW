# -*- coding: utf-8 -*-
"""WP-D20: what fills the trimmed input, by role and family (code only)."""
import collections, json, pickle, sys
import duckdb, tiktoken
from common import OUT, save_json
from t2_cards import render
from t4_select import QUESTIONS
inp = sys.argv[1] if len(sys.argv) > 1 else "clean"
enc = tiktoken.get_encoding("o200k_base")
cards = {c["card_id"]: c for c in pickle.load(open(OUT / f"cards_{inp}.pkl", "rb"))}
con = duckdb.connect(str(OUT / f"index_{inp}.duckdb"), read_only=True)
sel = json.load(open(OUT / f"select_{inp}.json", encoding="utf-8"))
def tok(cid, keep): return len(enc.encode(f"[{cid}] " + " ".join(render(cards[cid], keep=keep))))
res = []
for qid, _ in QUESTIONS:
    names = [n for g in sel[qid]["names"] for n in g]
    ids = [con.execute("SELECT name_id FROM names WHERE field=? AND value=?", n.split("=", 1)).fetchone()[0] for n in names]
    rows = con.execute(f"SELECT m.card_id, m.line, m.role, m.detail, c.family, c.breakdown, c.compared FROM mentions m JOIN cards c USING(card_id) WHERE name_id IN ({','.join('?'*len(ids))}) AND role IN ('slice','leader','odd one out')", ids).fetchall()
    by = collections.defaultdict(lambda: collections.defaultdict(set))
    facts = set()
    for cid, line, role, detail, fam, bd, ext in rows:
        by[(role, fam == "across measures")][cid].add(line)
        if role == "odd one out":
            ln = cards[cid]["lines"][line]
            facts.add((ext, bd, detail, tuple(ln["base"])))
    r = {"id": qid, "odd_one_out_facts": len(facts)}
    for (role, across), cl in sorted(by.items()):
        r[f"{role}{' (across measures)' if across else ''}"] = sum(tok(c, l) for c, l in cl.items())
    # odd + leader only, no across-measures
    keep = collections.defaultdict(set)
    for (role, across), cl in by.items():
        if role != "slice" and not across:
            for c, l in cl.items(): keep[c] |= l
    r["odd+leader, no across-measures"] = sum(tok(c, l) for c, l in keep.items())
    keep2 = collections.defaultdict(set)
    for (role, across), cl in by.items():
        if not across:
            for c, l in cl.items(): keep2[c] |= l
    r["all roles, no across-measures"] = sum(tok(c, l) for c, l in keep2.items())
    keep3 = collections.defaultdict(set)
    for (role, across), cl in by.items():
        if role == "odd one out":
            for c, l in cl.items(): keep3[c] |= l
    r["odd one out only (incl. across)"] = sum(tok(c, l) for c, l in keep3.items())
    res.append(r)
save_json(OUT / f"breakdown_{inp}.json", res)
keys = sorted({k for r in res for k in r} - {"id"})
print("tokens per question by role (lines about the names, each card cut to them)")
for r in res: print(r["id"], {k: r.get(k, 0) for k in keys})
print("TOTALS", {k: sum(r.get(k, 0) for r in res) for k in keys})
