# -*- coding: utf-8 -*-
"""WP-D20 T1: clean the full list of findings (code only).

    python DiscoverChat/experiments/wpd20/t1_clean.py [--measure-gap]

Steps, in order, each counted:
  1. drop every finding ON overspend_vs_plan / overspend_vs_sanction;
     1b. in findings that compare across measures, take those two measures
         out of the compared group (followers and odd ones out) and recount
  2. drop fake odd ones out: a compared member (place, or any other compared
     column) with NO ROWS in the finding's slice; recount "n of m"
     2b. (only with --measure-gap) also a member whose rows in the slice have
         no non-zero value of the finding's measure (A3's first form:
         Chikilli has 0 of 640 rows with a sanction record)
  3. drop empty measures as odd ones out (compared group = measures): a
     measure with no non-zero value in the slice; recount
  4. merge findings identical in pattern, split, measure, compared group whose
     slices hold exactly the same rows; every slice name kept as an alias
  then drop a finding where fewer than half the compared members follow.

Writes local_only/wpd20/clean.pkl and clean_counts.json.
"""
from __future__ import annotations

import argparse
import collections
import pickle
import time

from common import (OUT, OVERSPEND, PLACES, Slices, base_key, highlight,
                    load_findings, load_table, save_json)


def canonical_order(key: tuple):
    """Which of several same-row slice names leads: fewest filters, no code
    value, places from small to large, then by name."""
    field_rank = {"gp_name": 0, "block_name": 1, "district_name": 2}
    return (len(key),
            sum(1 for _, v in key if str(v).startswith("Code ")),
            [field_rank.get(d, 3) for d, _ in key],
            key)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--measure-gap", action="store_true",
                    help="step 2b: also drop members with no data for the "
                         "measure in the slice")
    args = ap.parse_args(argv)
    t0 = time.time()
    c = load_findings()
    df = load_table()
    sl = Slices(df)
    counts = collections.OrderedDict()
    counts["input_findings"] = len(c)

    # sanity: every slice in the list has rows
    empty = sum(1 for x in c if sl.rows(base_key(x["base_subspace"])) == 0)
    counts["slices_with_no_rows_in_table"] = empty

    out = []
    s1 = s1b_f = s1b_m = s1b_e = 0
    s2 = collections.Counter()
    s2_findings = collections.Counter()
    s2b = collections.Counter()
    s2b_findings = 0
    s3 = s3_findings = 0
    for i, x in enumerate(c, start=1):
        if x["measure"] in OVERSPEND:
            s1 += 1
            continue
        key = base_key(x["base_subspace"])
        cs = x["commonness_sets"][0]
        ext = x["extending_dimension"]
        members = [str(m) for m in cs["members"]]
        exc = [dict(member=str(e["member_label"]), category=e["category"],
                    instead=highlight(e["highlight"])) for e in x["exceptions"]]
        removed = []
        # 1b
        if ext == "measure":
            mm = [m for m in members if m in OVERSPEND]
            ee = [e for e in exc if e["member"] in OVERSPEND]
            if mm or ee:
                s1b_f += 1
                s1b_m += len(mm)
                s1b_e += len(ee)
                members = [m for m in members if m not in OVERSPEND]
                exc = [e for e in exc if e["member"] not in OVERSPEND]
        # 2 / 2b
        if ext != "measure":
            present = sl.present(key, ext)
            kind = "place" if ext in PLACES else "other"
            fake = [e for e in exc if e["member"] not in present]
            if fake:
                s2[kind] += len(fake)
                s2_findings[kind] += 1
                removed += [dict(e, why="no rows in slice") for e in fake]
                exc = [e for e in exc if e["member"] in present]
            if args.measure_gap and exc:
                nz = sl.nonzero(key, ext, x["measure"])
                gap = [e for e in exc if e["member"] not in nz]
                if gap:
                    s2b[kind] += len(gap)
                    s2b_findings += 1
                    removed += [dict(e, why="no data for the measure")
                                for e in gap]
                    exc = [e for e in exc if e["member"] in nz]
        # 3
        if ext == "measure":
            empty_m = [e for e in exc
                       if not sl.measure_nonzero(key, e["member"])]
            if empty_m:
                s3 += len(empty_m)
                s3_findings += 1
                removed += [dict(e, why="measure empty in slice")
                            for e in empty_m]
                exc = [e for e in exc if sl.measure_nonzero(key, e["member"])]
        out.append(dict(
            fid=i, pattern=x["pattern_type"], breakdown=x["breakdown"],
            measure=x["measure"], ext=ext, base=key, aliases=[],
            rows=sl.rows(key), lead=highlight(cs["highlight"]),
            n=len(members), m=len(members) + len(exc), members=members,
            exceptions=exc, removed=removed, score=x["score"],
            hdp_size=x["hdp_size"], merged_fids=[]))
    counts["step1_dropped_overspend_findings"] = s1
    counts["step1b_across_measure_findings_touched"] = s1b_f
    counts["step1b_overspend_followers_removed"] = s1b_m
    counts["step1b_overspend_odd_ones_removed"] = s1b_e
    counts["step2_fake_odd_ones_removed"] = dict(s2)
    counts["step2_findings_touched"] = dict(s2_findings)
    if args.measure_gap:
        counts["step2b_no_data_odd_ones_removed"] = dict(s2b)
        counts["step2b_findings_touched"] = s2b_findings
    counts["step3_empty_measure_odd_ones_removed"] = s3
    counts["step3_findings_touched"] = s3_findings
    counts["after_steps_1_to_3"] = len(out)

    # 4: merge same-row slices
    groups = collections.defaultdict(list)
    for f in out:
        groups[(f["pattern"], f["breakdown"], f["measure"], f["ext"],
                sl.row_sig(f["base"]))].append(f)
    merged = []
    disagree = 0
    for g in groups.values():
        g.sort(key=lambda f: canonical_order(f["base"]))
        head = g[0]
        for other in g[1:]:
            same = (other["lead"] == head["lead"]
                    and sorted(other["members"]) == sorted(head["members"])
                    and sorted((e["member"], e["category"], e["instead"])
                               for e in other["exceptions"])
                    == sorted((e["member"], e["category"], e["instead"])
                              for e in head["exceptions"]))
            if not same:
                disagree += 1
                # keep the odd one apart rather than lose what it says
                merged.append(other)
                continue
            head["aliases"].append(other["base"])
            head["merged_fids"].append(other["fid"])
        merged.append(head)
    counts["step4_findings_merged_away"] = len(out) - len(merged)
    counts["step4_same_rows_but_different_result_kept_apart"] = disagree
    counts["after_step4"] = len(merged)

    kept = [f for f in merged if not (f["n"] < f["m"] / 2)]
    counts["dropped_fewer_than_half_follow"] = len(merged) - len(kept)
    counts["dropped_exactly_half_kept"] = sum(1 for f in kept
                                              if f["n"] * 2 == f["m"])
    counts["clean_findings"] = len(kept)
    counts["clean_by_pattern"] = dict(collections.Counter(
        f["pattern"] for f in kept))
    real = sum(len(f["exceptions"]) for f in kept)
    counts["real_odd_ones_out"] = real
    counts["real_odd_ones_by_kind"] = dict(collections.Counter(
        e["category"] for f in kept for e in f["exceptions"]))
    counts["seconds"] = round(time.time() - t0, 1)

    name = "clean_gap" if args.measure_gap else "clean"
    with open(OUT / f"{name}.pkl", "wb") as fh:
        pickle.dump(kept, fh)
    save_json(OUT / f"{name}_counts.json", counts)
    import json
    print(json.dumps(counts, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
