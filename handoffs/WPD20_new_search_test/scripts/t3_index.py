# -*- coding: utf-8 -*-
"""WP-D20 T3: the name index (code only), four DuckDB tables (C2).

    python DiscoverChat/experiments/wpd20/t3_index.py [--input clean|clean_gap]

  names     one row per name: field (the column it comes from), value, plain
            label, parent block / district, rows, twin group (names whose
            activities are exactly the same rows, A5)
  aliases   a word a person might type -> name (lower-case value; the
            service's plain word for a measure)
  cards     one row per card: story, size, the full text
  mentions  one row per (name, card, line, role): role is slice, leader,
            odd one out or measure; detail says what; slice_rows is the size
            of that line's slice. Sorted by name. The "one of many that
            follow" role is never written; fake odd ones out never reach it
            (removed in T1).

Writes local_only/wpd20/index_<input>.duckdb and index_<input>_counts.json.
"""
from __future__ import annotations

import argparse
import collections
import os
import pickle
import time

import duckdb
import numpy as np
import pandas as pd

from common import (FAMILY, OUT, Slices, load_table, phrase, save_json,
                    slice_name)

DIMS = ["gp_name", "block_name", "district_name", "theme", "focus_area_name",
        "remoteness", "gp_size", "has_csc", "has_panchayat_bhawan",
        "digital_readiness", "social_composition", "work_type_label",
        "output_type_label", "activity_type_label", "activity_for_label",
        "status_label", "asset_category_label", "fund_component_name",
        "tied_untied", "sanction_authority", "sanctioned_scheme_name",
        "fiscal_year", "is_costless"]


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", default="clean")
    args = ap.parse_args(argv)
    t0 = time.time()
    with open(OUT / f"cards_{args.input}.pkl", "rb") as fh:
        cards = pickle.load(fh)
    df = load_table()
    sl = Slices(df)

    names = {}

    def nid(field, value):
        k = (field, str(value))
        if k not in names:
            names[k] = len(names) + 1
        return names[k]

    for d in DIMS:
        for v in sorted({x for x in sl.col(d).tolist() if x is not None}):
            nid(d, v)
    for m in FAMILY:
        if m != "(varies)":
            nid("measure", m)
    # every value a card uses must be a name already
    missing = set()
    par = df.groupby("gp_name")[["block_name", "district_name"]].first()
    bpar = df.groupby("block_name")["district_name"].first()
    # twins: single-filter names with identical rows
    sig = {}
    for (f, v), i in names.items():
        if f != "measure":
            sig.setdefault(sl.row_sig(((f, v),)), []).append(i)
    twin = {}
    for g, ids in enumerate(v for v in sig.values()):
        for i in ids:
            twin[i] = min(ids)
    rows = []
    for (f, v), i in names.items():
        rows.append(dict(
            name_id=i, field=f, value=v,
            label=(phrase(v) if f == "measure" else slice_name(((f, v),))),
            parent_block=(names.get(("block_name", par.loc[v, "block_name"]))
                          if f == "gp_name" else None),
            parent_district=(names.get(("district_name", par.loc[v, "district_name"]))
                             if f == "gp_name" else
                             names.get(("district_name", bpar.loc[v]))
                             if f == "block_name" else None),
            rows=(sl.rows(((f, v),)) if f != "measure" else None),
            twin_group=twin.get(i, i)))
    names_df = pd.DataFrame(rows)
    alias_rows = []
    for (f, v), i in names.items():
        alias_rows.append((v.lower().strip(), i))
        if f == "measure":
            alias_rows.append((phrase(v).lower(), i))
    aliases = pd.DataFrame(sorted(set(alias_rows)), columns=["alias", "name_id"])

    M = []
    C = []
    for c in cards:
        C.append(dict(card_id=c["card_id"], breakdown=c["breakdown"],
                      compared=c["ext"], family=c["family"],
                      direction=c["direction"], lead=c["lead0"],
                      n_findings=c["n_findings"], n_lines=c["n_lines"],
                      max_rows=c["max_rows"], chars=len(" ".join(c["text"])),
                      text="\n".join(c["text"])))
        bd, ext = c["breakdown"], c["ext"]
        for li, ln in enumerate(c["lines"]):
            r = ln["rows"]
            for base in [ln["base"]] + ln["aliases"]:
                for d, v in base:
                    M.append((nid(d, v), c["card_id"], li, "slice", None, r))
            for v in ([] if ln["pattern"] == "EVENNESS" else ln["lead"]):
                if (bd, v) in names:
                    M.append((names[(bd, v)], c["card_id"], li, "leader",
                              "leads", r))
                else:
                    missing.add((bd, v))
            for e in ln["exceptions"]:
                k = (ext, e["member"])
                if k in names:
                    M.append((names[k], c["card_id"], li, "odd one out",
                              e["category"] + (" instead " + " and ".join(e["instead"])
                                               if e["instead"] else ""), r))
                else:
                    missing.add(k)
                for v in e["instead"]:
                    if (bd, v) in names:
                        M.append((names[(bd, v)], c["card_id"], li, "leader",
                                  "instead, in " + e["member"], r))
            for m in ln["measures"]:
                if m != "(varies)":
                    M.append((names[("measure", m)], c["card_id"], li,
                              "measure", None, r))
    mentions = (pd.DataFrame(M, columns=["name_id", "card_id", "line",
                                         "role", "detail", "slice_rows"])
                .drop_duplicates().sort_values(["name_id", "card_id", "line"]))
    cards_df = pd.DataFrame(C)
    db = OUT / f"index_{args.input}.duckdb"
    if db.exists():
        os.remove(db)
    con = duckdb.connect(str(db))
    for t, d in [("names", names_df), ("aliases", aliases),
                 ("cards", cards_df), ("mentions", mentions)]:
        con.register("d", d)
        con.execute(f"CREATE TABLE {t} AS SELECT * FROM d")
        con.unregister("d")
    con.close()
    counts = {
        "input": args.input,
        "build_seconds": round(time.time() - t0, 1),
        "file_mb": round(os.path.getsize(db) / 1e6, 1),
        "rows": {"names": len(names_df), "aliases": len(aliases),
                 "cards": len(cards_df), "mentions": len(mentions)},
        "mentions_by_role": dict(collections.Counter(mentions.role)),
        "twin_groups_with_more_than_one_name": int(
            (names_df.groupby("twin_group").size() > 1).sum()),
        "values_on_cards_not_in_names": sorted(map(str, missing))[:20],
    }
    save_json(OUT / f"index_{args.input}_counts.json", counts)
    import json
    print(json.dumps(counts, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
