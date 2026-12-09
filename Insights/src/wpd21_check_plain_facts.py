"""WP-D21 Step 3.4: checks on Odisha's plain-fact file (checks 1, 2, 3, 5).

Odisha-specific on purpose: this is the acceptance check for one deployment,
not the step. The step itself (describe_view.py) holds no Odisha name; its
made-up-table proof (check 4) is Insights/tests/test_describe_view.py.

  1  reference figures from the brief, checked on the activities table
  2  the same figures as today's place sheets, for all 45 places and the
     whole, read through DiscoverChat/profile_store.py
  3  every make-up fact adds up to the name's total
  +  every gap equals the stored gap column (brief 3.2)
  5  sizes

Run from the repository root:
  python Insights/src/wpd21_check_plain_facts.py \
      --facts local_only/view1_plain_facts_d21.json \
      --names handoffs/WPD21_clean_mine_describe/names_view1.csv \
      --out handoffs/WPD21_clean_mine_describe/plain_facts_checks.json
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import os
import sys
from collections import OrderedDict

CR = 1e7
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def load(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


class Facts:
    def __init__(self, doc):
        self.doc = doc
        self.by_name = {}
        for s in doc["sheets"]:
            self.by_name[(s["name"]["column"], s["name"]["value"])] = s

    def sheet(self, col, val):
        return self.by_name[(col, val)]

    def find(self, col, val, ftype, split=None, measure=None, key=None):
        hits = [f for f in self.sheet(col, val)["facts"] if f["type"] == ftype
                and (split is None or f["split"] == split)
                and (measure is None or f["measure"] == measure)
                and (key is None or key(f))]
        if len(hits) != 1:
            raise KeyError(f"{len(hits)} facts for {col}={val} {ftype} {split} {measure}")
        return hits[0]


def close(a, b, tol):
    return a is not None and b is not None and abs(float(a) - float(b)) <= tol


def reference_checks(F: Facts) -> list:
    out = []
    DW = ("focus_area_name", "Drinking water")
    WC = ("focus_area_name", "Water Conservation")
    W = (None, "(whole table)")

    def add(name, fact, want, got, tol):
        ok = all(close(g, w, t) for g, w, t in zip(got, want, tol))
        out.append(OrderedDict(name=name, fact=fact, want=want,
                               got=[None if g is None else round(float(g), 4) for g in got],
                               ok=ok))

    f = F.find(*DW, "size")["figures"]
    add("Drinking water", "size: activities, planned cr, spent cr", [1381, 17.40, 6.71],
        [f["rows"], f["totals"]["total_cost"] / CR, f["totals"]["total_expenditure"] / CR],
        [0, 0.005, 0.005])

    a = F.find(*DW, "share", measure="n_activities")["figures"]
    g = F.find(*DW, "share", measure="gen_amount")["figures"]
    add("Drinking water", f"share of {a['parent']}: activities %, general spending %",
        [87.7, 95.8], [a["share"] * 100, g["share"] * 100], [0.05, 0.05])

    m = F.find(*DW, "make_up", split="activity_type_label", measure="n_activities")["figures"]
    add("Drinking water", "make-up, kind of work: top group share %", [99.5],
        [m["top"][0]["share"] * 100 if m["top"][0]["group"] == "Public Works" else None], [0.05])

    m = F.find(*DW, "make_up", split="gp_name", measure="n_activities")["figures"]
    top = {d["group"]: d["value"] for d in m["top"]}
    add("Drinking water", "make-up, GP, activities: Bandhpali, Kalimela, Bheden",
        [214, 166, 140], [top.get("Bandhpali"), top.get("Kalimela"), top.get("Bheden")], [0, 0, 0])

    m = F.find(*DW, "make_up", split="gp_name", measure="total_cost")["figures"]
    top = {d["group"]: d["value"] for d in m["top"][:2]}
    add("Drinking water", "make-up, GP, planned cr: Kalimela, Boipariguda", [3.74, 1.65],
        [top.get("Kalimela", 0) / CR or None, top.get("Boipariguda", 0) / CR or None],
        [0.005, 0.005])

    st = F.find(*DW, "stages", split="status_label")["figures"]["stages"]
    ab = F.find(*DW, "share", measure="fund_abandoned_total")["figures"]
    add("Drinking water", "stages: ongoing, completed; abandoned money cr", [546, 2, 1.02],
        [st["WORK ONGOING"]["rows"], st["WORK COMPLETED"]["rows"], ab["value"] / CR],
        [0, 0, 0.005])

    gk = "total_expenditure - total_cost"
    gp = F.find(*DW, "gap", measure=gk)["figures"]
    gm = F.find(*DW, "gap_members", split="gp_name", measure=gk)["figures"]
    kal = [d for d in gm["adds_most_below"] if d["group"] == "Kalimela"]
    add("Drinking water", "gap against plan: below cr; Kalimela below cr", [10.69, 3.13],
        [gp["size"] / CR if gp["direction"] == "below" else None,
         kal[0]["size"] / CR if kal else None], [0.005, 0.005])

    bl = F.find(*DW, "blanks", split="tied_untied",
                key=lambda f: f["figures"]["label"] == "No sanction record")["figures"]
    gg = bl["gaps"][gk]
    add("Drinking water", "blanks: no-sanction rows; their gap cr; share %", [841, -9.35, 87.5],
        [bl["rows"], gg["value"] / CR, gg["share"] * 100], [0, 0.005, 0.05])

    ot = F.find(*DW, "over_time", split="fiscal_year", measure="total_expenditure")["figures"]
    add("Drinking water", "over time, spending: years with rows; largest year; its value cr",
        [6, 2024, 1.33],
        [ot["periods_with_rows"], int(ot["largest"]["period"][:4]), ot["largest"]["value"] / CR],
        [0, 0, 0.005])

    mm = F.find(*WC, "mismatch")["figures"]
    ben = [d for d in mm["furthest"] if d["measure"] == "beneficiaries_expected"]
    add("Water Conservation", "mismatch: activities %, expected beneficiaries %, parent rows with figure",
        [12.3, 69.5, 36],
        [mm["count_share"] * 100, ben[0]["share"] * 100 if ben else None,
         ben[0]["parent_rows_with_figure"] if ben else None], [0.05, 0.05, 0])

    f = F.find(*W, "size")["figures"]
    add("Whole table", "size: activities; planned, sanctioned, spent cr",
        [12704, 77.31, 28.84, 25.35],
        [f["rows"], f["totals"]["total_cost"] / CR, f["totals"]["fund_sanctioned_total"] / CR,
         f["totals"]["total_expenditure"] / CR], [0, 0.005, 0.005, 0.005])

    bl = F.find(*W, "blanks", split="tied_untied",
                key=lambda f: f["figures"]["label"] == "No sanction record")["figures"]
    add("Whole table", "blanks: rows, share %, planned cr, spent cr, gap cr, whole gap cr",
        [10603, 83.5, 48.4, 1.5, 46.9, 52.0],
        [bl["rows"], bl["share_of_rows"] * 100, bl["measures"]["total_cost"]["value"] / CR,
         bl["measures"]["total_expenditure"]["value"] / CR, -bl["gaps"][gk]["value"] / CR,
         -bl["gaps"][gk]["of"] / CR], [0, 0.05, 0.05, 0.05, 0.05, 0.05])
    return out


PAIRS = [  # (what, place-sheet row and field, how to read the plain facts)
    ("activities", "A1", "size:rows"),
    ("planned cost", "A3", "size:total_cost"),
    ("sanctioned", "A4", "size:fund_sanctioned_total"),
    ("spent", "A5", "size:total_expenditure"),
    ("gap against plan", "A7", "gap:total_expenditure - total_cost"),
    ("ongoing", "E1", "stage:WORK ONGOING"),
    ("completed", "E2", "stage:WORK COMPLETED"),
    ("abandoned", "E3", "stage:WORK ABANDONED"),
    ("with evidence", "E4", "share:has_progress_evidence"),
]


def read_fact(F: Facts, col, val, how):
    kind, what = how.split(":", 1)
    if kind == "size":
        f = F.find(col, val, "size")["figures"]
        return f["rows"] if what == "rows" else f["totals"][what]
    if kind == "gap":
        f = F.find(col, val, "gap", measure=what)["figures"]
        return f["above_total"] - f["below_total"]
    if kind == "stage":
        return F.find(col, val, "stages", split="status_label")["figures"]["stages"][what]["rows"]
    if kind == "share":
        if col is None:   # the whole table has no share fact: its size fact has the total
            return F.find(col, val, "size")["figures"]["other_totals"][what]["value"]
        return F.find(col, val, "share", measure=what)["figures"]["value"]
    raise ValueError(how)


def sheet_checks(F: Facts, names_csv: str) -> dict:
    sys.path.insert(0, ROOT)
    from DiscoverChat import profile_store as ps
    level_of = {"gp_name": "gp", "block_name": "block", "district_name": "district"}
    places = []
    with open(names_csv, encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if r["column"] in level_of:
                places.append((r["column"], r["name"], level_of[r["column"]], r["code"]))
    places.append((None, "(whole table)", "all", "all"))
    compared, mismatches, skipped = 0, [], []
    for col, name, level, code in places:
        sheet = ps.get(level, code)
        if sheet is None:
            skipped.append({"place": name, "level": level, "why": "no sheet in the store"})
            continue
        for what, row, how in PAIRS:
            want = (sheet["rows"].get(row) or {}).get("value")
            got = read_fact(F, col, name, how)
            compared += 1
            if got is None and want == 0:
                # A blank-aware sum: no row of the place has a figure, so the
                # plain facts say "no figure" where the sheet says 0.
                mismatches.append({"place": name, "level": level, "pair": what,
                                   "sheet": want, "plain_facts": None,
                                   "explained": "no row of the place has a figure for "
                                                "this measure: the sheet writes 0, the "
                                                "plain facts write no figure"})
                continue
            if (got is None or want is None or
                    not math.isclose(float(want), float(got), rel_tol=1e-9, abs_tol=0.01)):
                mismatches.append({"place": name, "level": level, "pair": what,
                                   "sheet": want, "plain_facts": got, "explained": None})
    return OrderedDict(places=len(places), pairs_per_place=[p[0] for p in PAIRS],
                       compared=compared, mismatches=mismatches, skipped=skipped)


def add_up_checks(doc) -> dict:
    n, bad = 0, []
    for s in doc["sheets"]:
        for f in s["facts"]:
            if f["type"] != "make_up" or "rest" not in f["figures"]:
                continue
            fg = f["figures"]
            parts = sum(d["value"] for d in fg["top"])
            parts += fg["smallest"]["value"] if fg["smallest"] else 0
            parts += sum(d["value"] for d in fg["not_recorded"])
            parts += fg["rest"]
            n += 1
            if not math.isclose(parts, fg["total"], rel_tol=1e-9, abs_tol=0.01):
                bad.append({"id": f["id"], "name": f["name"], "split": f["split"],
                            "measure": f["measure"], "parts": parts, "total": fg["total"]})
    return {"make_up_facts": n, "not_adding_up": bad}


def stored_gap_checks(doc) -> dict:
    n, bad = 0, []
    for s in doc["sheets"]:
        for f in s["facts"]:
            if f["type"] != "gap" or "stored_column" not in f["figures"]:
                continue
            fg = f["figures"]
            net = (fg["above_total"] or 0) - (fg["below_total"] or 0)
            n += 1
            if not math.isclose(net, fg["stored_total"] or 0, rel_tol=1e-9, abs_tol=0.01):
                bad.append({"name": f["name"], "gap": f["measure"], "chain": net,
                            "stored": fg["stored_total"]})
    return {"gap_facts": n, "differ_from_stored": bad}


def sizes(doc, path) -> dict:
    per = sorted(len(s["facts"]) for s in doc["sheets"])
    by_type = OrderedDict()
    for s in doc["sheets"]:
        for f in s["facts"]:
            by_type[f["type"]] = by_type.get(f["type"], 0) + 1
    tagged = sum(1 for s in doc["sheets"] for f in s["facts"] if f.get("tags"))
    return OrderedDict(file_bytes=os.path.getsize(path), sheets=len(doc["sheets"]),
                       facts=sum(per), facts_per_name_middle=per[len(per) // 2],
                       facts_per_name_largest=per[-1], facts_per_name_smallest=per[0],
                       facts_by_type=by_type, facts_tagged_basic_insight=tagged)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--facts", required=True)
    ap.add_argument("--names", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    doc = load(a.facts)
    F = Facts(doc)
    res = OrderedDict()
    res["reference"] = reference_checks(F)
    res["place_sheets"] = sheet_checks(F, a.names)
    res["add_up"] = add_up_checks(doc)
    res["stored_gaps"] = stored_gap_checks(doc)
    res["sizes"] = sizes(doc, a.facts)
    with open(a.out, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(res, fh, indent=1, ensure_ascii=False)
        fh.write("\n")
    ok_ref = sum(r["ok"] for r in res["reference"])
    print(f"reference: {ok_ref}/{len(res['reference'])} ok")
    for r in res["reference"]:
        if not r["ok"]:
            print("  MISS", r["name"], r["fact"], "want", r["want"], "got", r["got"])
    ps_ = res["place_sheets"]
    print(f"place sheets: {ps_['compared']} pairs compared over {ps_['places']} places, "
          f"{len(ps_['mismatches'])} differ ({sum(1 for m in ps_['mismatches'] if m['explained'])} "
          f"explained), {len(ps_['skipped'])} skipped")
    print(f"add up: {res['add_up']['make_up_facts']} make-up facts, "
          f"{len(res['add_up']['not_adding_up'])} do not add up")
    print(f"stored gaps: {res['stored_gaps']['gap_facts']} gap facts, "
          f"{len(res['stored_gaps']['differ_from_stored'])} differ")
    print("sizes:", json.dumps(res["sizes"]))
    unexplained = [m for m in ps_["mismatches"] if not m["explained"]]
    bad = (ok_ref < len(res["reference"]) or unexplained
           or res["add_up"]["not_adding_up"] or res["stored_gaps"]["differ_from_stored"])
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
