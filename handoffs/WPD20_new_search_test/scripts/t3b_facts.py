# -*- coding: utf-8 -*-
"""WP-D20 T3b (revision 2): fact lines for every name (code only).

    python DiscoverChat/experiments/wpd20/t3b_facts.py [--input clean] [--no-instead]

A fact line groups the cleaned findings that say the same thing about one name.
Three kinds, by the name's role in the finding:
  differs  the name is a real odd one out.
           key = split, compared group, top/bottom/even, the rule's leader(s),
           what the name does instead (or "different kind of pattern" /
           "no clear leader")
  leads    the name is a leader of the rule, or what another member does
           instead.  key = split, compared group, top/bottom/even
  inside   the name is in the slice (its own name or a same-rows alias).
           key = split, compared group, top/bottom/even, the rule's leader(s)
Ignored in every key: measure, slice, kind of pattern. Top/bottom/even is kept
in the keys of "differs" and "inside" as well: "A is the largest" and "A is the
smallest" are not the same thing (the brief names it for "leads" only).
Never filed: "one of many that follow"; findings removed in T1.

Names: every value of every grouping column, every measure, and the whole
table. Order within a name: differs with an "instead", other differs, leads,
inside; within each the broadest first (largest broadest slice, then most
measures, then most slices).

--no-instead leaves out the "what another member does instead" case of
"leads" (to compare with the PM's figures, which were made without it).

Writes local_only/wpd20/facts_<input>[_noinstead].pkl and *_counts.json.
"""
from __future__ import annotations

import argparse
import collections
import pickle
import statistics
import time

from common import (BOTTOM, FAMILY, OUT, TOP, group_word, member_name,
                    phrase, save_json, slice_name, value_label)
from t3_index import DIMS

KIND_ORDER = {"differs-instead": 0, "differs": 1, "leads": 2, "inside": 3}
WHOLE = ("all", "whole table")


def direction(p):
    return "top" if p in TOP else ("bottom" if p in BOTTOM else "even")


def rule_words(dirn: str, lead: tuple, bd: str) -> str:
    v = [value_label(bd, x) for x in lead]
    if dirn == "even":
        return "it is spread evenly"
    if dirn == "top":
        return (f"the top is {v[0]}" if len(v) == 1
                else f"the top two are {v[0]} and {v[1]}")
    return (f"the smallest is {v[0]}" if len(v) == 1
            else f"the two smallest are {v[0]} and {v[1]}")


def name_label(name):
    f, v = name
    if name == WHOLE:
        return "all work"
    if f == "measure":
        return phrase(v)
    return slice_name(((f, v),))


def holds(line) -> str:
    ms = sorted(line["measures"])
    if ms == ["(varies)"]:
        mtxt = "across measures"
    else:
        real = [m for m in ms if m != "(varies)"]
        mtxt = (f"on {len(real)} measure{'s' if len(real) != 1 else ''}"
                + (" and across measures" if "(varies)" in ms else ""))
    b = line["broadest"]
    return (f"Holds {mtxt}, in {len(line['slices'])} "
            f"slice{'s' if len(line['slices']) != 1 else ''}, including "
            f"{b['name']} ({b['n']} of {b['m']} {group_word(line['ext'])}).")


def sentence(line) -> str:
    bd, ext, dirn = line["breakdown"], line["ext"], line["direction"]
    who = name_label(line["name"])
    split = phrase(bd)[0].upper() + phrase(bd)[1:]
    grp = group_word(ext)
    k = line["kind"]
    if k.startswith("differs"):
        rule = rule_words(dirn, line["lead"], bd)
        if line["instead"]:
            vals = " and ".join(value_label(bd, v) for v in line["instead"])
            does = f"{vals} instead"
        else:
            does = {"TYPE_CHANGE": "a different kind of pattern",
                    "NO_PATTERN": ("no clear leader" if dirn != "even"
                                   else "not spread evenly")}[line["category"]]
        return (f"{split}: in most {grp} {rule}; in {who}, {does}. "
                + holds(line))
    if k == "leads":
        b = line["broadest_finding"]
        parts = []
        if line["n_rule"]:
            parts.append(f"{who} leads the rule in {line['n_rule']} "
                         f"finding{'s' if line['n_rule'] != 1 else ''} "
                         f"(broadest: {rule_words(dirn, b['lead'], bd)} in "
                         f"{b['n']} of {b['m']} {grp}, {b['slice']})")
        if line["n_instead"]:
            ins = line["instead_of"]
            parts.append(f"{who} is what "
                         + ", ".join(member_name(ext, m) for m in ins[:5])
                         + (f" and {len(ins) - 5} more" if len(ins) > 5 else "")
                         + f" {'has' if len(ins) == 1 else 'have'} instead, in "
                         f"{line['n_instead']} finding"
                         f"{'s' if line['n_instead'] != 1 else ''}")
        return f"{split}, compared across {grp}: " + "; ".join(parts) + ". " \
            + holds(line)
    rule = rule_words(dirn, line["lead"], bd)
    return (f"Inside {who}, by {phrase(bd)}: {rule} in most {grp}. "
            + holds(line))


def build(findings: list, with_instead: bool = True):
    lines = {}

    def add(name, kind, key, f, extra=None):
        k = (name, kind) + key
        ln = lines.get(k)
        if ln is None:
            ln = lines[k] = dict(
                name=name, kind=kind, breakdown=f["breakdown"], ext=f["ext"],
                direction=direction(f["pattern"]), lead=f["lead"],
                instead=(), category=None, fids=[], measures=set(),
                slices={}, n_rule=0, n_instead=0, instead_of=[],
                broadest_finding=None)
            if extra:
                ln.update(extra)
        ln["fids"].append(f["fid"])
        ln["measures"].add(f["measure"])
        sk = f["base"]
        s = ln["slices"].get(sk)
        if s is None or f["n"] / f["m"] > s["n"] / s["m"]:
            ln["slices"][sk] = dict(base=f["base"], aliases=f["aliases"],
                                    rows=f["rows"], n=f["n"], m=f["m"])
        bf = ln["broadest_finding"]
        if bf is None or (f["rows"], f["n"] / f["m"]) > (bf["rows"], bf["n"] / bf["m"]):
            ln["broadest_finding"] = dict(rows=f["rows"], n=f["n"], m=f["m"],
                                          lead=f["lead"],
                                          slice=slice_name(f["base"]))
        return ln

    for f in findings:
        dirn = direction(f["pattern"])
        lead = () if f["pattern"] == "EVENNESS" else f["lead"]
        # inside
        names_in = set()
        if not f["base"]:
            names_in.add(WHOLE)
        for base in [f["base"]] + f["aliases"]:
            for d, v in base:
                names_in.add((d, v))
        for nm in names_in:
            add(nm, "inside", (f["breakdown"], f["ext"], dirn, lead), f)
        # leads: rule leaders, and what others do instead
        leads = collections.defaultdict(lambda: {"rule": False, "of": []})
        for v in lead:
            leads[(f["breakdown"], v)]["rule"] = True
        if with_instead:
            for e in f["exceptions"]:
                for v in e["instead"]:
                    leads[(f["breakdown"], v)]["of"].append(e["member"])
        for nm, how in leads.items():
            ln = add(nm, "leads", (f["breakdown"], f["ext"], dirn), f)
            if how["rule"]:
                ln["n_rule"] += 1
            if how["of"]:
                ln["n_instead"] += 1
                for m in how["of"]:
                    if m not in ln["instead_of"]:
                        ln["instead_of"].append(m)
        # differs
        afield = "measure" if f["ext"] == "measure" else f["ext"]
        for e in f["exceptions"]:
            nm = (afield, e["member"])
            kind = "differs-instead" if e["instead"] else "differs"
            add(nm, kind, (f["breakdown"], f["ext"], dirn, lead,
                           e["instead"], None if e["instead"] else e["category"]),
                f, extra=dict(instead=e["instead"],
                              category=None if e["instead"] else e["category"]))
    out = collections.defaultdict(list)
    for ln in lines.values():
        b = max(ln["slices"].values(), key=lambda s: (s["rows"], s["n"] / s["m"]))
        ln["broadest"] = dict(b, name=slice_name(b["base"]))
        ln["families"] = sorted({FAMILY[m] for m in ln["measures"]})
        ln["slices"] = sorted(ln["slices"].values(), key=lambda s: -s["rows"])
        ln["measures"] = sorted(ln["measures"])
        out[ln["name"]].append(ln)
    for nm, lns in out.items():
        lns.sort(key=lambda ln: (KIND_ORDER[ln["kind"]],
                                 -ln["broadest"]["rows"],
                                 -len(ln["measures"]), -len(ln["slices"])))
    n = 0
    for nm in sorted(out, key=str):
        for ln in out[nm]:
            n += 1
            ln["line_id"] = f"fl-{n:05d}"
            ln["sentence"] = sentence(ln)
    return dict(out)


def check(findings, facts, with_instead=True) -> dict:
    """Every finding where a name is slice / leader / odd one out / what
    another member does instead sits in exactly one of that name's lines per
    role."""
    where = collections.defaultdict(collections.Counter)
    for nm, lns in facts.items():
        for ln in lns:
            role = "differs" if ln["kind"].startswith("differs") else ln["kind"]
            for fid in ln["fids"]:
                where[(nm, role)][fid] += 1
    checked = bad = 0
    examples = []
    for f in findings:
        exp = []
        names_in = {WHOLE} if not f["base"] else set()
        for base in [f["base"]] + f["aliases"]:
            names_in |= {(d, v) for d, v in base}
        exp += [(nm, "inside") for nm in names_in]
        lead = () if f["pattern"] == "EVENNESS" else f["lead"]
        ld = {(f["breakdown"], v) for v in lead}
        if with_instead:
            ld |= {(f["breakdown"], v) for e in f["exceptions"] for v in e["instead"]}
        exp += [(nm, "leads") for nm in ld]
        afield = "measure" if f["ext"] == "measure" else f["ext"]
        exp += [((afield, e["member"]), "differs") for e in f["exceptions"]]
        for key in exp:
            checked += 1
            if where[key][f["fid"]] != 1:
                bad += 1
                if len(examples) < 10:
                    examples.append((f["fid"], key, where[key][f["fid"]]))
    return {"name_role_findings_checked": checked, "failures": bad,
            "examples": examples}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", default="clean")
    ap.add_argument("--no-instead", action="store_true")
    args = ap.parse_args(argv)
    t0 = time.time()
    with open(OUT / f"{args.input}.pkl", "rb") as fh:
        findings = pickle.load(fh)
    facts = build(findings, with_instead=not args.no_instead)
    secs = round(time.time() - t0, 1)
    chk = check(findings, facts, with_instead=not args.no_instead)

    # every grouping-column value and measure is a name, even with no line
    from common import Slices, load_table
    sl = Slices(load_table())
    all_names = {(d, v) for d in DIMS for v in sl.col(d).tolist() if v is not None}
    all_names |= {("measure", m) for m in FAMILY if m != "(varies)"}
    all_names.add(WHOLE)

    kind_of = lambda nm: ("whole table" if nm == WHOLE else nm[0])
    per_kind = collections.defaultdict(list)
    for nm in all_names:
        per_kind[kind_of(nm)].append(len(facts.get(nm, [])))
    lines_per_kind = {k: {"names": len(v), "fewest": min(v),
                          "middle": statistics.median(v), "most": max(v)}
                      for k, v in sorted(per_kind.items())}
    tot = sum(len(v) for v in facts.values())
    kal = [("gp_name", "Kalimela"), ("block_name", "Kalimela"),
           ("district_name", "Malkangiri")]
    kal_lines = [ln for nm in kal for ln in facts.get(nm, [])]
    kal_top = [ln["sentence"] for ln in facts.get(("gp_name", "Kalimela"), [])
               if ln["kind"] == "differs-instead"][:3]
    counts = {
        "input": args.input, "with_instead": not args.no_instead,
        "build_seconds": secs,
        "names": len(all_names), "names_with_lines": len(facts),
        "lines": tot,
        "lines_by_kind": dict(collections.Counter(
            ln["kind"] for v in facts.values() for ln in v)),
        "lines_per_kind_of_name": lines_per_kind,
        "kalimela_gp_lines": len(facts.get(("gp_name", "Kalimela"), [])),
        "kalimela_gp_block_district_lines": len(kal_lines),
        "kalimela_gp_block_district_findings": len({fid for ln in kal_lines
                                                    for fid in ln["fids"]}),
        "kalimela_three_broadest_differs_instead": kal_top,
        "check": chk,
    }
    name = f"facts_{args.input}" + ("_noinstead" if args.no_instead else "")
    with open(OUT / f"{name}.pkl", "wb") as fh:
        pickle.dump(facts, fh)
    save_json(OUT / f"{name}_counts.json", counts)
    import json
    print(json.dumps(counts, indent=1, ensure_ascii=False, default=str))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
