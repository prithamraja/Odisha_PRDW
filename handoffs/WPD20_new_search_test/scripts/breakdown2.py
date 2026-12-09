# -*- coding: utf-8 -*-
"""WP-D20: size if each line about the names shows only the named names' own
odd ones out (others counted, not listed). Code only."""
import collections, copy, json, pickle, sys
import duckdb, tiktoken
from common import OUT, save_json
from t2_cards import render
from t4_select import QUESTIONS
inp = sys.argv[1] if len(sys.argv) > 1 else "clean"
enc = tiktoken.get_encoding("o200k_base")
cards = {c["card_id"]: c for c in pickle.load(open(OUT / f"cards_{inp}.pkl", "rb"))}
con = duckdb.connect(str(OUT / f"index_{inp}.duckdb"), read_only=True)
sel = json.load(open(OUT / f"select_{inp}.json", encoding="utf-8"))
out = []
for qid, _ in QUESTIONS:
    vals = {tuple(n.split("=", 1)) for g in sel[qid]["names"] for n in g}
    tot = 0; tot_noacross = 0
    for cid in sel[qid]["cards"]:
        c = copy.deepcopy(cards[cid])
        keep = set(sel[qid]["lines"][cid])
        for i, ln in enumerate(c["lines"]):
            mine = [e for e in ln["exceptions"] if (c["ext"], e["member"]) in vals]
            others = len(ln["exceptions"]) - len(mine)
            ln["exceptions"] = mine
            if others:
                ln["m"] = ln["m"]  # n of m unchanged; others only counted
                ln["others"] = others
        t = len(enc.encode(f"[{cid}] " + " ".join(render(c, keep=keep))))
        tot += t
        if c["family"] != "across measures":
            tot_noacross += t
    out.append({"id": qid, "tokens": tot, "tokens_no_across_measures": tot_noacross})
save_json(OUT / f"breakdown2_{inp}.json", out)
for r in out: print(r)
print("TOTAL", sum(r["tokens"] for r in out), sum(r["tokens_no_across_measures"] for r in out))
