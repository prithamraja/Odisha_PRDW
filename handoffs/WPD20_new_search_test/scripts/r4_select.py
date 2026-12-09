# -*- coding: utf-8 -*-
"""WP-D20 revision 4, arm B steps 1-4 (code only): clean each question's
fact lines, score them with the engine's own score, choose 60, and attach
the whole place sheet of every named place.

    python DiscoverChat/experiments/wpd20/r4_select.py

Step 1, clean (per asked name, with its same-row twins):
  merge copies   lines that say the same fact become one, whichever twin or
                 compared group they came from. Same fact = same kind
                 (differs-instead / differs / leads / inside), split,
                 top-bottom-even, leader(s), and what the name does instead
                 (or its category). Every source line id is kept.
  drop           "differs" lines whose only content is "no clear leader"
                 (category NO_PATTERN on a top/bottom rule)
  drop           lines where the asked name has fewer than 30 activities in
                 the line's broadest slice
Step 2, score: per finding, conciseness x impact as phase2_engine.
  score_candidate, conciseness recomputed on the cleaned finding
  (compute_conciseness: n of m and the exceptions left after T1) and impact
  as stored in the full list. A line's score = its best finding's.
Step 3, choose 60:
  two names  cross lines first (lines resting on a finding that mentions both
             names; of a same-fact pair seen from both sides, the "inside"
             side is dropped, as in T4), in score order
  GEO-06     money-family lines first (greedy within them)
  then       greedy as phase5_ranking.rank_metainsights: the line with the
             highest score minus its overlap with the lines already taken
             (compute_pairwise_overlap, paper eq. 20, on each line's
             best-scoring finding). Stop at 60 or when the lines run out (not
             when the margin turns negative: the brief says stop at 60).
  No embedding step.
Step 4: the whole sheet of every named place (the service hands rows A1-A7
  only when two places are named; here every line). Sector, scheme and fund
  questions have no sheet (Part E not built): noted, none stood in.

Writes local_only/wpd20/r4_lines_by_q.pkl (the 60 per question, with the
sheet) and r4_select_counts.json.
"""
from __future__ import annotations

import collections
import json
import math
import pickle
import time
from types import SimpleNamespace

import common  # noqa: F401  (sys.path)
from common import OUT, Slices, group_word, load_table, save_json, slice_name
from t3b_facts import KIND_ORDER, sentence
from t4_select import QUESTIONS
from t4b_fact_select import group_lines, twins_of

TAKE = 60
MIN_ACTIVITIES = 30


def merge_key(ln):
    k = ln["kind"]
    if k.startswith("differs"):
        return (k, ln["breakdown"], ln["direction"], tuple(ln["lead"]),
                tuple(ln["instead"]), ln["category"])
    if k == "leads":
        return (k, ln["breakdown"], ln["direction"])
    return (k, ln["breakdown"], ln["direction"], tuple(ln["lead"]))


def merge_copies(lines, names):
    groups = collections.OrderedDict()
    for ln in lines:
        groups.setdefault(merge_key(ln), []).append(ln)
    out = []
    for key, lns in groups.items():
        lns = sorted(lns, key=lambda x: (-x["broadest"]["rows"],
                                         -len(x["measures"])))
        p = lns[0]
        m = dict(p)
        m["source_ids"] = [i for x in lns for i in x["source_ids"]]
        m["fids"] = sorted({f for x in lns for f in x["fids"]})
        m["measures"] = sorted({ms for x in lns for ms in x["measures"]})
        m["families"] = sorted({f for x in lns for f in x["families"]})
        seen, sl = set(), []
        for x in lns:
            for s in x["slices"]:
                if s["base"] not in seen:
                    seen.add(s["base"])
                    sl.append(s)
        m["slices"] = sorted(sl, key=lambda s: -s["rows"])
        m["exts"] = list(dict.fromkeys(x["ext"] for x in lns))
        m["n_rule"] = sum(x.get("n_rule", 0) for x in lns)
        m["n_instead"] = sum(x.get("n_instead", 0) for x in lns)
        m["instead_of"] = list(dict.fromkeys(
            v for x in lns for v in x.get("instead_of", [])))
        # sentence: the primary line's, with the merged extent
        s = sentence(m)
        if len(names) > 1:
            own = m["name"] if m["kind"] != "inside" else names[0]
            others = "; ".join(slice_name(((f, v),)) for f, v in names
                               if (f, v) != own)
            label = slice_name((own,))
            s = s.replace(label, f"{label} (same activities as {others})", 1)
        if len(m["exts"]) > 1:
            s += (" Also seen when compared across "
                  + " and ".join(group_word(e) for e in m["exts"][1:]) + ".")
        m["sentence"] = s
        m["line_id"] = m["source_ids"][0]
        out.append(m)
    out.sort(key=lambda ln: (KIND_ORDER[ln["kind"]], -ln["broadest"]["rows"],
                             -len(ln["measures"]), -len(ln["slices"])))
    return out


class Scorer:
    def __init__(self):
        from phase2_engine import VIEW1_CONFIG, compute_conciseness
        from phase5_ranking import compute_pairwise_overlap
        self.cfg = VIEW1_CONFIG
        self.conc = compute_conciseness
        self.overlap_fn = compute_pairwise_overlap
        with open(OUT / "clean.pkl", "rb") as fh:
            self.clean = {f["fid"]: f for f in pickle.load(fh)}
        with open(OUT / "_full.pkl", "rb") as fh:
            self.full = pickle.load(fh)
        self._cache = {}

    def finding(self, fid):
        if fid not in self._cache:
            f, x = self.clean[fid], self.full[fid - 1]   # T1 numbers findings from 1
            cand = SimpleNamespace(
                hdp_size=f["m"],
                commonness_sets=[{"proportion": f["n"] / f["m"]}],
                exceptions=[{"category": e["category"]}
                            for e in f["exceptions"]])
            c = self.conc(cand, self.cfg)
            score = c * x["impact"]
            mi = SimpleNamespace(
                extending_strategy=x["extending_strategy"],
                extending_dimension=x["extending_dimension"],
                pattern_type=x["pattern_type"], measure=x["measure"],
                breakdown=x["breakdown"],
                base_subspace=SimpleNamespace(filters=frozenset(
                    tuple(p) for p in x["base_subspace"])),
                score=score)
            self._cache[fid] = (c, x["impact"], score, mi)
        return self._cache[fid]

    def line(self, ln):
        best = max(ln["fids"], key=lambda fid: self.finding(fid)[2])
        c, imp, s, mi = self.finding(best)
        ln["score"] = s
        ln["best_fid"] = best
        ln["best_conciseness"] = c
        ln["best_impact"] = imp
        ln["_mi"] = mi
        return s

    def overlap(self, a, b):
        return self.overlap_fn(a["_mi"], b["_mi"])


def greedy(pool, taken, k, sc):
    pool = sorted(pool, key=lambda ln: -ln["score"])
    margins = []
    while pool and len(taken) < k:
        best_i, best_m = None, -math.inf
        for i, ln in enumerate(pool):
            m = ln["score"] - sum(sc.overlap(ln, t) for t in taken)
            if m > best_m:
                best_m, best_i = m, i
        taken.append(pool.pop(best_i))
        margins.append(best_m)
    return margins


def name_rows(sl, ln, name):
    base = tuple(ln["broadest"]["base"])
    f, v = name
    if f == "measure" or name == ("all", "whole table"):
        return sl.rows(base)
    key = tuple(sorted(set(base) | {(f, v)}))
    return sl.rows(key)


def full_sheet(question, service):
    from DiscoverChat import place
    geo = service["extractor"].geography(question)
    plan = place.resolve(question, geo["mentions"], service["store"])
    if not plan.places:
        return "", [], 0
    plan.mode = place.FULL
    groups = place.groups_for(plan, service["store"])
    return (place.render_for_writer(groups),
            [p.get("name") for p in plan.places],
            sum(len(g.facts) for g in groups))


def main(argv=None) -> int:
    t0 = time.time()
    import duckdb
    with open(OUT / "facts_clean.pkl", "rb") as fh:
        facts = pickle.load(fh)
    con = duckdb.connect(str(OUT / "index_clean.duckdb"), read_only=True)
    names_df = con.execute("SELECT field, value, twin_group FROM names").df()
    con.close()
    sl = Slices(load_table())
    sc = Scorer()

    from DiscoverChat import llm, place
    from DiscoverChat.slots import SlotExtractor
    store, why = place.open_store()
    service = {"extractor": SlotExtractor(), "store": store}
    held = json.load(open(OUT.parent.parent / "DiscoverChat" / "experiments"
                          / "judge_picks.json", encoding="utf-8"))
    question = {e["id"]: e["question"] for e in held["entries"]}
    old = pickle.load(open(OUT / "fact_lines_by_q.pkl", "rb"))

    out, rows = {}, []
    for qid, groups in QUESTIONS:
        gnames = [twins_of(names_df, *g[0]) for g in groups]
        raw = [group_lines(facts, n) for n in gnames]
        merged = [merge_copies(r, n) for r, n in zip(raw, gnames)]
        row = {"id": qid, "lines_t4": len(old[qid]["lines"]),
               "lines_raw_per_name": [len(r) for r in raw],
               "after_merge_per_name": [len(m) for m in merged]}
        kept, dropped_ncl, dropped_small = [], 0, 0
        for gi, (lines, names) in enumerate(zip(merged, gnames)):
            for ln in lines:
                if (ln["kind"].startswith("differs")
                        and ln["category"] == "NO_PATTERN"
                        and ln["direction"] != "even"):
                    dropped_ncl += 1
                    continue
                nm = names[0]
                ln["asked_rows"] = name_rows(sl, ln, nm)
                if ln["asked_rows"] < MIN_ACTIVITIES:
                    dropped_small += 1
                    continue
                ln["group"] = gi
                sc.line(ln)
                kept.append(ln)
        row.update(dropped_no_clear_leader=dropped_ncl,
                   dropped_under_30=dropped_small, after_step1=len(kept))
        taken, info = [], {}
        if len(gnames) == 2:
            fa = {f for ln in kept if ln["group"] == 0 for f in ln["fids"]}
            fb = {f for ln in kept if ln["group"] == 1 for f in ln["fids"]}
            both = fa & fb
            ca = [ln for ln in kept if ln["group"] == 0 and set(ln["fids"]) & both]
            cb = [ln for ln in kept if ln["group"] == 1 and set(ln["fids"]) & both]
            drop = set()
            for x in ca:
                for y in cb:
                    if set(x["fids"]) & set(y["fids"]):
                        if x["kind"] == "inside" and y["kind"] != "inside":
                            drop.add(id(x))
                        elif y["kind"] == "inside" and x["kind"] != "inside":
                            drop.add(id(y))
            cross = sorted([ln for ln in ca + cb if id(ln) not in drop],
                           key=lambda ln: -ln["score"])
            for ln in cross:
                ln["cross"] = True
            taken += cross[:TAKE]
            rest = [ln for ln in kept if id(ln) not in {id(c) for c in ca + cb}]
            info = {"findings_mentioning_both": len(both),
                    "cross_lines": len(cross),
                    "inside_side_dropped": len(drop)}
            margins = greedy(rest, taken, TAKE, sc)
        elif qid == "GEO-06":
            money = [ln for ln in kept if "money" in ln["families"]]
            other = [ln for ln in kept if "money" not in ln["families"]]
            margins = greedy(money, taken, TAKE, sc)
            margins += greedy(other, taken, TAKE, sc)
            info = {"money_lines": len(money)}
        else:
            margins = greedy(list(kept), taken, TAKE, sc)
        row.update(chosen=len(taken), cut_by_step3=len(kept) - len(taken),
                   margins_not_positive=sum(1 for m in margins if m <= 0),
                   chosen_by_kind=dict(collections.Counter(
                       ln["kind"] for ln in taken)), **info)
        # the 10 broadest "does X instead" lines (after merging): in the 60?
        inst = [ln for ln in kept if ln["kind"] == "differs-instead"]
        for g in sorted({ln["group"] for ln in inst}):
            pass
        inst = sorted(inst, key=lambda ln: (-ln["broadest"]["rows"],
                                            -len(ln["measures"]),
                                            -len(ln["slices"])))[:10]
        ids = {id(ln) for ln in taken}
        row["broadest_instead_in_60"] = [sum(1 for ln in inst if id(ln) in ids),
                                         len(inst)]
        # for comparison: the top 60 by score alone (no overlap, no tiers)
        so = {id(ln) for ln in sorted(kept, key=lambda ln: -ln["score"])[:TAKE]}
        row["broadest_instead_in_top60_by_score_alone"] = [
            sum(1 for ln in inst if id(ln) in so), len(inst)]
        # the same against revision 3's T4 lines (before merging)
        r3 = [ln for ln in old[qid]["lines"] if ln["kind"] == "differs-instead"]
        r3 = sorted(r3, key=lambda ln: (-ln["broadest"]["rows"],
                                        -len(ln["measures"]),
                                        -len(ln["slices"])))[:10]
        src = {s for ln in taken for s in ln["source_ids"]}
        row["r3_broadest_instead_covered"] = [
            sum(1 for ln in r3 if set(ln["source_ids"]) & src), len(r3)]
        sheet, places, n_sheet = full_sheet(question[qid], service)
        text = "\n".join(f"[{ln['line_id']}] {ln['sentence']}" for ln in taken)
        row.update(sheet_places=places, sheet_lines=n_sheet,
                   tokens_lines=llm.count_tokens(text),
                   tokens_sheet=llm.count_tokens(sheet),
                   score_top=round(taken[0]["score"], 4) if taken else None,
                   score_60th=round(taken[-1]["score"], 4) if taken else None)
        for ln in taken:
            ln.pop("_mi", None)
        out[qid] = {"question": question[qid], "names": gnames,
                    "lines": taken, "sheet": sheet}
        rows.append(row)
        print(f"{qid:<7} t4 {row['lines_t4']:>4}  merged {sum(row['after_merge_per_name']):>4}"
              f"  -ncl {dropped_ncl:>3}  -<30 {dropped_small:>3}  step1 {len(kept):>4}"
              f"  chosen {len(taken):>2}  broad10 {row['broadest_instead_in_60']}"
              f"  r3broad {row['r3_broadest_instead_covered']}  sheet {n_sheet:>3}"
              f"  tok {row['tokens_lines']:>5}+{row['tokens_sheet']:>5}  {info}")
    with open(OUT / "r4_lines_by_q.pkl", "wb") as fh:
        pickle.dump(out, fh)
    tot = {k: sum(r[k] for r in rows) for k in
           ("lines_t4", "dropped_no_clear_leader", "dropped_under_30",
            "after_step1", "chosen", "cut_by_step3", "tokens_lines",
            "tokens_sheet")}
    tot["after_merge"] = sum(sum(r["after_merge_per_name"]) for r in rows)
    tot["broadest_instead_in_60"] = [sum(r["broadest_instead_in_60"][0] for r in rows),
                                     sum(r["broadest_instead_in_60"][1] for r in rows)]
    tot["broadest_instead_in_top60_by_score_alone"] = [
        sum(r["broadest_instead_in_top60_by_score_alone"][0] for r in rows),
        sum(r["broadest_instead_in_top60_by_score_alone"][1] for r in rows)]
    tot["r3_broadest_instead_covered"] = [
        sum(r["r3_broadest_instead_covered"][0] for r in rows),
        sum(r["r3_broadest_instead_covered"][1] for r in rows)]
    tot["seconds"] = round(time.time() - t0, 1)
    save_json(OUT / "r4_select_counts.json", {"questions": rows, "totals": tot})
    print(tot)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
