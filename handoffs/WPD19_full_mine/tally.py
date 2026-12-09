"""WP-D19 T3: counts over one view1 candidates file. Counts only, no findings.

    python handoffs/WPD19_full_mine/tally.py --candidates PATH --label NAME
        [--committed Insights/metainsights/view1_candidates.json]
        [--out handoffs/WPD19_full_mine/tallies.json]
        [--samples-out local_only/samples.json]
        [--check-reference]

Everything is read with the engine's own code: `load_candidates`
(phase2_engine), `merge_twin_candidates` and `generate_nl_summary`
(phase5_ranking). Nothing is written next to the engine.

`--out` merges this run's numbers into the JSON under `--label`, so running
the script twice (committed 5,000, then the full list) leaves both side by
side. `--samples-out` is the only output that holds findings; point it at
local_only/.

How a highlight is read: the engine stores it as the text of a Python tuple,
e.g. "('Code 101',)" or "('2,500 to 5,000', '5,000 to 10,000')". It is read
with ast.literal_eval, so commas inside a value are kept; each element of the
tuple is one value. A highlight that does not parse as a tuple is counted under
`highlight_unparsed` and contributes nothing. EVENNESS findings carry the
highlight "('EVEN',)", which is not a value of any dimension; it parses, matches
no name, and is counted in `role_values_not_in_parquet` under "named:<dim>" (on
the committed 5,000 that count is exactly the 1,141 EVENNESS findings).

Medians in table 4 are given twice: over every name of the dimension (names
with no finding count as 0), and over only the names that have at least one.
"""
import argparse
import ast
import json
import os
import statistics
import sys
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "Insights", "src"))

from phase2_engine import load_candidates  # noqa: E402
from phase5_ranking import merge_twin_candidates, generate_nl_summary  # noqa: E402

PARQUET = os.path.join(ROOT, "Insights", "views_prdw", "view1_activity_lifecycle.parquet")

FAMILIES = {
    "Place": ["gp_name", "block_name", "district_name"],
    "Money source": ["sanctioned_scheme_name", "fund_component_name", "tied_untied",
                     "sanction_authority"],
    "Kind of work": ["focus_area_name", "theme", "asset_category_label", "work_type_label",
                     "output_type_label", "activity_type_label", "activity_for_label"],
    "Stage of work": ["status_label", "is_costless"],
    "Year": ["fiscal_year"],
    "Kind of GP": ["social_composition", "gp_size", "remoteness", "digital_readiness",
                   "has_panchayat_bhawan", "has_csc"],
}
DIM_FAMILY = {d: f for f, ds in FAMILIES.items() for d in ds}
ALL_DIMS = [d for ds in FAMILIES.values() for d in ds]
ROLES = ["inside", "exception", "follows", "named"]
IMPACT_BANDS = [("under 0.05", 0.0, 0.05), ("0.05 to 0.20", 0.05, 0.20),
                ("0.20 to 0.50", 0.20, 0.50), ("0.50 to 0.64", 0.50, 0.64),
                ("0.64 or more", 0.64, float("inf"))]
CAPS = [5, 10, 25, 50, 100]
# Table 7: the slice kinds sampled. "Sector" is read as focus_area_name (roads,
# drinking water, sanitation ...); theme is reported beside it in the counts.
SAMPLE_DIMS = [("sector", "focus_area_name"), ("scheme", "sanctioned_scheme_name"),
               ("fiscal year", "fiscal_year"), ("Gram Panchayat", "gp_name"),
               ("block", "block_name"), ("district", "district_name")]


def load_names() -> dict:
    """{dimension: sorted list of distinct non-empty values} from the view1 parquet."""
    import pandas as pd
    df = pd.read_parquet(PARQUET, columns=ALL_DIMS)
    names = {}
    for d in ALL_DIMS:
        vals = df[d].dropna().astype(str)
        vals = vals[vals.str.strip() != ""]
        names[d] = sorted(set(vals))
    return names


def median(xs):
    return statistics.median(xs) if xs else None


def parse_highlight(h, bad: Counter):
    if h is None:
        return []
    try:
        t = ast.literal_eval(h)
    except (ValueError, SyntaxError):
        bad["highlight_unparsed"] += 1
        return []
    if not isinstance(t, tuple):
        bad["highlight_unparsed"] += 1
        return []
    return [str(v) for v in t]


def roles_of(c, bad: Counter) -> dict:
    """{role: set of (dimension, value)} for one finding."""
    out = {r: set() for r in ROLES}
    for d, v in c.base_subspace.filters:
        out["inside"].add((d, str(v)))
    if c.extending_strategy == "subspace":
        d = c.extending_dimension
        for e in c.exceptions:
            out["exception"].add((d, str(e["member_label"])))
        for cs in c.commonness_sets:
            for m in cs["members"]:
                out["follows"].add((d, str(m)))
    hl = [cs["highlight"] for cs in c.commonness_sets] + [e["highlight"] for e in c.exceptions]
    for h in hl:
        for v in parse_highlight(h, bad):
            out["named"].add((c.breakdown, v))
    return out


def order_key(c):
    return (-c.score, c.canonical_key())


def tally(path: str, committed_keys: set, names: dict, want_samples: bool):
    raw = load_candidates(path)
    T = {"file": os.path.basename(path)}
    bad = Counter()

    # ---- Table 1: how many
    T["t1"] = {"findings": len(raw),
               "by_pattern_type": dict(sorted(Counter(c.pattern_type for c in raw).items()))}

    # ---- Reference rows (raw list)
    imp = [c.impact for c in raw]
    sc = [c.score for c in raw]
    T["reference"] = {
        "impact_lowest": min(imp), "impact_middle": median(imp),
        "score_lowest": min(sc), "score_middle": median(sc),
        "filters_in_base": dict(sorted(Counter(len(c.base_subspace.filters) for c in raw).items())),
        "base_by_dimension": dict(Counter(d for c in raw for d, _ in c.base_subspace.filters).most_common()),
        "extending_dimension": dict(Counter(c.extending_dimension for c in raw).most_common()),
    }

    # ---- Table 2: by size of slice (raw list)
    t2 = []
    for label, lo, hi in IMPACT_BANDS:
        s = [c.score for c in raw if lo <= c.impact < hi]
        t2.append({"band": label, "findings": len(s),
                   "score_lowest": min(s) if s else None, "score_middle": median(s)})
    T["t2"] = t2

    # ---- Table 3: base slice and compared group, grouped by family (raw list)
    def by_family(counter):
        fam = {f: {"total": 0, "dims": {}} for f in FAMILIES}
        other = {}
        for d, n in counter.items():
            f = DIM_FAMILY.get(d)
            if f is None:
                other[d] = n
            else:
                fam[f]["total"] += n
                fam[f]["dims"][d] = n
        return {"families": fam, "other": other}
    T["t3"] = {"base_slice": by_family(T["reference"]["base_by_dimension"]),
               "compared_group": by_family(T["reference"]["extending_dimension"])}

    # ---- Twin merge, the search store's own
    merged, n_merged = merge_twin_candidates(raw)
    merged.sort(key=order_key)
    T["t1"]["after_twin_merge"] = len(merged)
    T["t1"]["twins_merged"] = n_merged

    # ---- Roles, on the merged list
    name_set = {(d, v) for d in ALL_DIMS for v in names[d]}
    per_name = {r: defaultdict(list) for r in ROLES}   # (d,v) -> [finding index]
    unmatched = Counter()
    for i, c in enumerate(merged):
        for r, pairs in roles_of(c, bad).items():
            for p in pairs:
                if p in name_set:
                    per_name[r][p].append(i)
                elif p[0] in DIM_FAMILY:
                    unmatched[f"{r}:{p[0]}"] += 1
    T["role_values_not_in_parquet"] = dict(unmatched)
    T["parse"] = dict(bad)

    # ---- Table 4: names with something to say
    def name_row(dims):
        ns = [(d, v) for d in dims for v in names[d]]
        row = {"names": len(ns)}
        for r in ROLES:
            row[f"with_{r}"] = sum(1 for p in ns if per_name[r].get(p))
        for r in ("inside", "exception"):
            counts = [len(per_name[r].get(p, [])) for p in ns]
            pos = [n for n in counts if n]
            row[f"{r}_middle_all_names"] = median(counts)
            row[f"{r}_middle_names_with_any"] = median(pos)
        return row
    T["t4"] = {"by_dimension": {d: name_row([d]) for d in ALL_DIMS},
               "by_family": {f: name_row(ds) for f, ds in FAMILIES.items()}}

    # ---- Table 5: names with nothing (no Inside, no Exception, no Named)
    empty = {}
    for f, ds in FAMILIES.items():
        lst = [[d, v] for d in ds for v in names[d]
               if not per_name["inside"].get((d, v))
               and not per_name["exception"].get((d, v))
               and not per_name["named"].get((d, v))]
        empty[f] = lst
    T["t5"] = {"count_by_family": {f: len(v) for f, v in empty.items()}, "names": empty}

    # ---- Table 6: what a cap per name would keep
    no_filter = {i for i, c in enumerate(merged) if not c.base_subspace.filters}
    t6 = []
    for N in CAPS:
        kept = set(no_filter)
        fam_kept = {f: set() for f in FAMILIES}
        for (d, v) in name_set:
            for r in ("inside", "exception"):
                idx = per_name[r].get((d, v), [])[:N]   # merged is in score order
                kept.update(idx)
                fam_kept[DIM_FAMILY[d]].update(idx)
        t6.append({
            "N": N, "kept": len(kept), "no_filter": len(no_filter),
            "by_family": {f: len(s) for f, s in fam_kept.items()},
            "not_in_committed_5000": sum(1 for i in kept
                                         if merged[i].canonical_key() not in committed_keys),
        })
    T["t6"] = t6

    # ---- Plain statements
    def inside_dim(dims):
        ds = set(dims)
        return sum(1 for c in merged if any(d in ds for d, _ in c.base_subspace.filters))
    T["statements"] = {
        "inside_sector_focus_area": inside_dim(["focus_area_name"]),
        "inside_theme": inside_dim(["theme"]),
        "inside_scheme": inside_dim(["sanctioned_scheme_name"]),
        "inside_fiscal_year": inside_dim(["fiscal_year"]),
        "inside_place": inside_dim(FAMILIES["Place"]),
        # distinct findings where at least one value of the dimension is an Exception
        "findings_with_sector_exception": len({i for v in names["focus_area_name"]
                                               for i in per_name["exception"].get(("focus_area_name", v), [])}),
        "findings_with_theme_exception": len({i for v in names["theme"]
                                              for i in per_name["exception"].get(("theme", v), [])}),
        "findings_with_scheme_exception": len({i for v in names["sanctioned_scheme_name"]
                                               for i in per_name["exception"].get(("sanctioned_scheme_name", v), [])}),
        "findings_with_fund_component_exception": len({i for v in names["fund_component_name"]
                                                       for i in per_name["exception"].get(("fund_component_name", v), [])}),
        # (finding, name) pairs: a finding with four sectors as Exception counts four times
        "sector_exception_pairs": sum(len(per_name["exception"].get(("focus_area_name", v), []))
                                      for v in names["focus_area_name"]),
        "scheme_exception_pairs": sum(len(per_name["exception"].get(("sanctioned_scheme_name", v), []))
                                      for v in names["sanctioned_scheme_name"]),
        "names_with_some_role": {
            f: [[d, v] for d in ds for v in names[d]
                if per_name["inside"].get((d, v)) or per_name["exception"].get((d, v))
                or per_name["named"].get((d, v))]
            for f, ds in FAMILIES.items()},
    }

    # ---- Table 7: samples (findings; only to --samples-out)
    samples = []
    if want_samples:
        def describe(c, why):
            return {"why": why, "sentence": generate_nl_summary(c), "score": c.score,
                    "impact": c.impact, "hdp_size": c.hdp_size,
                    "pattern_type": c.pattern_type, "breakdown": c.breakdown,
                    "measure": c.measure, "extending_dimension": c.extending_dimension,
                    "base_subspace": sorted([d, v] for d, v in c.base_subspace.filters),
                    "exceptions": c.exceptions,
                    "in_committed_5000": c.canonical_key() in committed_keys}
        for label, d in SAMPLE_DIMS:
            cands = [(len(per_name["inside"].get((d, v), [])), v) for v in names[d]]
            cands = [x for x in cands if x[0]]
            if not cands:
                samples.append({"why": f"inside one {label}: none found"})
                continue
            n, v = sorted(cands, key=lambda x: (-x[0], x[1]))[0]
            for i in per_name["inside"][(d, v)][:3]:
                samples.append(describe(merged[i], f"inside {label} {v!r} ({n} findings)"))
        exc = sorted({i for d in ("focus_area_name", "sanctioned_scheme_name")
                      for v in names[d] for i in per_name["exception"].get((d, v), [])})
        for i in exc[:5]:
            samples.append(describe(merged[i], "a sector or a scheme is the Exception"))
        if not exc:
            samples.append({"why": "sector or scheme as Exception: none found"})
    return T, samples, merged


REFERENCE = {
    "impact_lowest": 0.640, "impact_middle": 0.955,
    "score_lowest": 0.556, "score_middle": 0.687,
    "filters_in_base": {0: 1108, 1: 3889, 2: 3},
    "base_by_dimension": {"activity_type_label": 1063, "is_costless": 1009,
                          "work_type_label": 772, "activity_for_label": 508,
                          "social_composition": 317, "status_label": 204,
                          "asset_category_label": 9, "remoteness": 7,
                          "has_panchayat_bhawan": 4, "has_csc": 2},
    "extending_dimension": {"fiscal_year": 988, "social_composition": 926, "gp_size": 705,
                            "theme": 596, "district_name": 437, "work_type_label": 399,
                            "gp_name": 283, "block_name": 262, "activity_for_label": 159,
                            "asset_category_label": 81, "output_type_label": 81,
                            "status_label": 48, "measure": 19, "focus_area_name": 16},
    "after_twin_merge": 4028, "twins_merged": 972,
}


def check_reference(T) -> list:
    got, fails = T["reference"], []
    for k in ("impact_lowest", "impact_middle", "score_lowest", "score_middle"):
        if round(got[k], 3) != REFERENCE[k]:
            fails.append(f"{k}: {got[k]} != {REFERENCE[k]}")
    for k in ("filters_in_base", "base_by_dimension", "extending_dimension"):
        if dict(got[k]) != REFERENCE[k]:
            fails.append(f"{k}: {got[k]} != {REFERENCE[k]}")
    for k in ("after_twin_merge", "twins_merged"):
        if T["t1"][k] != REFERENCE[k]:
            fails.append(f"{k}: {T['t1'][k]} != {REFERENCE[k]}")
    return fails


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--candidates", required=True)
    ap.add_argument("--label", required=True)
    ap.add_argument("--committed", default=os.path.join(ROOT, "Insights", "metainsights",
                                                         "view1_candidates.json"))
    ap.add_argument("--out", default=os.path.join(ROOT, "handoffs", "WPD19_full_mine",
                                                   "tallies.json"))
    ap.add_argument("--samples-out")
    ap.add_argument("--check-reference", action="store_true")
    a = ap.parse_args()

    names = load_names()
    committed_keys = {c.canonical_key() for c in load_candidates(a.committed)}
    T, samples, _ = tally(a.candidates, committed_keys, names, bool(a.samples_out))
    T["names_per_dimension"] = {d: len(v) for d, v in names.items()}

    if a.check_reference:
        fails = check_reference(T)
        T["reference_check"] = "PASS" if not fails else fails
        print("reference check:", "PASS" if not fails else "FAIL")
        for f in fails:
            print("  ", f)
        if fails:
            sys.exit(1)

    allT = {}
    if os.path.exists(a.out):
        with open(a.out, encoding="utf-8") as f:
            allT = json.load(f)
    allT[a.label] = T
    with open(a.out, "w", encoding="utf-8") as f:
        json.dump(allT, f, indent=1, ensure_ascii=False, default=str)
    print(f"wrote {a.label} -> {a.out}")
    if a.samples_out:
        with open(a.samples_out, "w", encoding="utf-8") as f:
            json.dump(samples, f, indent=1, ensure_ascii=False, default=str)
        print(f"wrote {len(samples)} samples -> {a.samples_out}")


if __name__ == "__main__":
    main()
