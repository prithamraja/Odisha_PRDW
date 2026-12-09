# -*- coding: utf-8 -*-
"""WP-D20 T4: the cards each held question gets from the name index.

    python DiscoverChat/experiments/wpd20/t4_select.py [--input clean|clean_gap]

Names come from the brief's fixed table, each widened to its twins (names with
exactly the same rows, A5: Kalimela GP = Kalimela block). A card is taken when
a named name is a slice, a leader or an odd one out on any of its lines
(the "measure" role alone does not take a card). Order (C2):
  one name   the name is a slice; then the rest
  two names  cards that mention both (both slices; one a slice and the other
             leads or is odd; the rest), then each name's own cards (slices,
             then the rest)
  GEO-06     cards in the money family first
Within a level, the smaller slice first. No cap.

Two sizes are measured per question, no model called:
  whole     every taken card in full (the brief's arm B)
  trimmed   each taken card cut to its headline and the lines where a named
            name is slice, leader or odd one out (not in the brief; measured
            because whole cards are too large)

Writes local_only/wpd20/select_<input>.json (card ids per question, local only)
and select_<input>_counts.json.
"""
from __future__ import annotations

import argparse
import collections
import json
import pickle
import time

import duckdb
import tiktoken

from common import OUT, save_json
from t2_cards import render

QUESTIONS = [
    ("L01", [[("district_name", "Kandhamal")]]),
    ("L04", [[("district_name", "Cuttack")]]),
    ("L06", [[("gp_name", "Kalimela")]]),
    ("T02", [[("gp_name", "Chikilli")]]),
    ("T04", [[("block_name", "Barpali")]]),
    ("T14", [[("district_name", "Ganjam")]]),
    ("GEO-06", [[("gp_name", "Biswamathpur")]]),
    ("GEO-07", [[("gp_name", "Boipariguda")]]),
    ("GEO-12", [[("gp_name", "Haldikudar")]]),
    ("GEO-18", [[("gp_name", "Laxmipur")]]),
    ("GEO-19", [[("gp_name", "Mendarajpur")]]),
    ("GEO-20", [[("gp_name", "Sharagada")]]),
    ("GEO-22", [[("block_name", "Attabira")]]),
    ("GEO-24", [[("block_name", "Lahunipara")]]),
    ("GEO-26", [[("block_name", "Sheragada")]]),
    ("GEO-29", [[("district_name", "Khordha")]]),
    ("GEO-30", [[("district_name", "Koraput")]]),
    ("GEO-32", [[("district_name", "Sundargarh")]]),
    ("TWO-01", [[("gp_name", "Kalimela")], [("gp_name", "Bheden")]]),
    ("TWO-02", [[("gp_name", "Chikilli")], [("gp_name", "Hirlipali")]]),
    ("TWO-03", [[("district_name", "Khordha")], [("district_name", "Cuttack")]]),
    ("OPN-01", [[("sanctioned_scheme_name", "XV Finance Commission")]]),
    ("OPN-03", [[("focus_area_name", "Drinking water")]]),
    ("T13", [[("tied_untied", "Untied")]]),
]
MONEY_FIRST = {"GEO-06"}
TAKE_ROLES = ("slice", "leader", "odd one out")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", default="clean")
    args = ap.parse_args(argv)
    t0 = time.time()
    enc = tiktoken.get_encoding("o200k_base")
    with open(OUT / f"cards_{args.input}.pkl", "rb") as fh:
        cards = {c["card_id"]: c for c in pickle.load(fh)}
    con = duckdb.connect(str(OUT / f"index_{args.input}.duckdb"), read_only=True)

    def ids_for(field, value):
        r = con.execute("SELECT name_id, twin_group FROM names WHERE field=? "
                        "AND value=?", [field, value]).fetchone()
        if r is None:
            raise SystemExit(f"STOP: no name {field}={value}")
        twins = con.execute("SELECT name_id, field, value FROM names "
                            "WHERE twin_group=?", [r[1]]).fetchall()
        return {t[0] for t in twins}, [f"{t[1]}={t[2]}" for t in twins]

    per_q = {}
    summary = []
    for qid, groups in QUESTIONS:
        t1 = time.time()
        gids, twins_used = [], []
        for g in groups:
            ids, labels = set(), []
            for f, v in g:
                i, lab = ids_for(f, v)
                ids |= i
                labels += lab
            gids.append(ids)
            twins_used.append(labels)
        allids = sorted(set().union(*gids))
        rows = con.execute(
            "SELECT m.name_id, m.card_id, m.line, m.role, m.slice_rows, "
            "c.family FROM mentions m JOIN cards c USING (card_id) "
            f"WHERE m.name_id IN ({','.join('?' * len(allids))}) "
            "AND m.role IN ('slice','leader','odd one out')", allids).fetchall()
        ms = time.time() - t1
        # per card: per group, roles and smallest slice
        info = collections.defaultdict(lambda: {
            "roles": [set() for _ in gids], "rows": [10 ** 9 for _ in gids],
            "slice_rows": [10 ** 9 for _ in gids], "lines": set(),
            "family": None})
        for nid, cid, line, role, srows, fam in rows:
            d = info[cid]
            d["family"] = fam
            d["lines"].add(line)
            for k, ids in enumerate(gids):
                if nid in ids:
                    d["roles"][k].add(role)
                    d["rows"][k] = min(d["rows"][k], srows)
                    if role == "slice":
                        d["slice_rows"][k] = min(d["slice_rows"][k], srows)

        def level(d):
            sl = [("slice" in r) for r in d["roles"]]
            other = [bool(r - {"slice"}) for r in d["roles"]]
            present = [bool(r) for r in d["roles"]]
            if len(gids) == 1:
                return (0, min(d["slice_rows"])) if sl[0] else (2, d["rows"][0])
            if all(present):
                if all(sl):
                    return (0, max(d["slice_rows"]))
                if any(sl) and any(o for o, s in zip(other, sl) if not s):
                    return (1, min(d["rows"]))
                return (2, min(d["rows"]))
            # one name's own card
            k = present.index(True)
            return (3, d["slice_rows"][k]) if sl[k] else (4, d["rows"][k])

        order = sorted(info, key=lambda cid: (
            (0 if info[cid]["family"] == "money" else 1)
            if qid in MONEY_FIRST else 0,
            level(info[cid]), cid))
        whole = trimmed = 0
        whole_chars = trimmed_chars = 0
        lines_kept = lines_all = 0
        for cid in order:
            c = cards[cid]
            w = f"[{cid}] " + " ".join(c["text"])
            t = f"[{cid}] " + " ".join(render(c, keep=info[cid]["lines"]))
            whole += len(enc.encode(w))
            trimmed += len(enc.encode(t))
            whole_chars += len(w)
            trimmed_chars += len(t)
            lines_kept += len(info[cid]["lines"] | {0})
            lines_all += c["n_lines"]
        lv = collections.Counter(level(info[c])[0] for c in order)
        per_q[qid] = {"names": twins_used,
                      "cards": order,
                      "lines": {cid: sorted(info[cid]["lines"]) for cid in order}}
        summary.append({
            "id": qid, "names": twins_used, "cards": len(order),
            "cards_by_level": dict(sorted(lv.items())),
            "lines_all": lines_all, "lines_about_names": lines_kept,
            "tokens_whole": whole, "tokens_trimmed": trimmed,
            "query_ms": round(ms * 1000, 1)})
    con.close()
    save_json(OUT / f"select_{args.input}.json", per_q)
    tot_w = sum(s["tokens_whole"] for s in summary)
    tot_t = sum(s["tokens_trimmed"] for s in summary)
    counts = {"input": args.input, "questions": summary,
              "total_tokens_whole": tot_w, "total_tokens_trimmed": tot_t,
              "seconds": round(time.time() - t0, 1)}
    save_json(OUT / f"select_{args.input}_counts.json", counts)
    print(f"{'id':<7}{'cards':>6}{'lines':>8}{'about':>7}{'tok whole':>11}"
          f"{'tok trim':>10}  levels  names")
    for s in summary:
        print(f"{s['id']:<7}{s['cards']:>6}{s['lines_all']:>8}"
              f"{s['lines_about_names']:>7}{s['tokens_whole']:>11,}"
              f"{s['tokens_trimmed']:>10,}  {s['cards_by_level']}  "
              f"{s['names']}")
    print(f"total tokens: whole {tot_w:,}  trimmed {tot_t:,}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
