# -*- coding: utf-8 -*-
"""WP-D20 T6 for revisions 4 + 5 (Haiku 5.5): t6_measures.py with revision 5's
inputs; code only, no model call. The facts about the names are revision 3's
(every finding behind the question's T4 "differs" lines), so the counts are
comparable with revision 3's table.

    python DiscoverChat/experiments/wpd20/t6_r5.py --a r5_A_pilot r5_A_rest --b r5_B2x --tag r5_2x

Item 5 here: of revision 3's 10 broadest "does X instead" lines per
question, those whose content (any source line) is neither in a picked
revision-4 line; and whether it reached the 60.

Text measured: the answer the officer sees when the writer's answer was kept;
when it was lost (both tries failed a check), the writer's last try, marked
"lost". Both are reported.

1. Nuance kept. The facts: for each question, every finding behind its
   "differs" fact lines (from the cleaned index), one fact per
   (named place, what it does instead or "different pattern" / "no clear
   leader", split, slice). A fact counts when ONE sentence of the answer
   (a) names the place (the place or a same-row twin, e.g. Kalimela or
   Malkangiri) and (b) either names every "instead" value (the value, or the
   plain or the code part of its label) or names the split (a word for it) and
   the slice (a value of the slice, or nothing needed for all work).
   Also counted: distinct (place, does, split) groups, one per sentence match,
   since one sentence on a split matches every slice of it.
   Known misses: paraphrase ("repairs" for maintenance works, "water" for
   Drinking water when the value is not written out), a place named in the
   sentence before, slice values written another way ("2023-24").
2. Records cited: distinct ids (arm A: finding ids; arm B: fact line ids);
   place-sheet ids counted apart.
4. Tokens and cost per call, from the local call log (arm B round 1 apart).
5. What round 1 left out: of the 10 broadest "differs ... instead" lines of
   the question, those not picked.
6. Slice check: every sentence citing a record whose slice is not all work
   names a value of that slice (or of a same-rows alias). Counted, not blocked.

Writes local_only/wpd20/t6_<a>_<b>.json and .md (local: it quotes lines).
"""
from __future__ import annotations

import argparse
import json
import pickle
import re
from collections import defaultdict

import common
from common import OUT, phrase, save_json, value_label

SPLIT_WORDS = {
    "focus_area_name": ["focus area", "sector"], "work_type_label": ["type of work", "work type", "kind of work"],
    "output_type_label": ["output type", "output code", "code 10"], "fiscal_year": ["year"],
    "theme": ["theme"], "status_label": ["status", "stage"], "asset_category_label": ["asset"],
    "activity_for_label": ["for", "meant for"], "activity_type_label": ["activity type", "public works", "beneficiary"],
    "tied_untied": ["tied", "untied"], "gp_size": ["size", "population"], "social_composition": ["social"],
    "sanction_authority": ["sanction"], "sanctioned_scheme_name": ["scheme"], "fund_component_name": ["fund component", "grant"],
    "is_costless": ["costless", "costed", "cost"], "remoteness": ["remote", "far", "near", "bus stop"],
    "digital_readiness": ["internet", "computer", "digital"], "has_csc": ["service centre", "csc"],
    "has_panchayat_bhawan": ["bhawan"], "gp_name": ["gp", "gram panchayat", "panchayat"],
    "block_name": ["block"], "district_name": ["district"],
}


def forms(field, v) -> list:
    v = str(v)
    out = {v.lower(), value_label(field, v).lower()}
    m = re.match(r"(code \d+) \((.+)\)", value_label(field, v).lower())
    if m:
        out |= {m.group(1), m.group(2)}
    if " - " in v:
        a, b = v.split(" - ", 1)
        out |= {a.lower().strip(), b.lower().strip()}
    if re.fullmatch(r"\d{4}-\d{4}", v):
        out.add(f"{v[:4]}-{v[7:]}")
    return [o for o in out if o]


def sentences(text: str) -> list:
    from DiscoverChat import checks
    return checks._tagged_sentences(text or "")


def answer_text(r) -> tuple:
    if not r["lost"]:
        return r["tagged"], "kept"
    return (r["attempt_prose"][-1] if r["attempt_prose"] else ""), "lost"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--a", nargs="+", required=True)
    ap.add_argument("--b", nargs="+", required=True)
    ap.add_argument("--tag", required=True)
    ap.add_argument("--model", choices=("haiku", "sol"), default="haiku")
    ap.add_argument("--plain-facts", action="store_true", help="arm B ran with plain facts (records and round 1 from the _pf files)")
    ap.add_argument("--match-held", action="store_true", help="arm B handed only the first n picks, n = the judge's kept count")
    args = ap.parse_args(argv)
    R4 = pickle.load(open(OUT / "r4_lines_by_q.pkl", "rb"))
    held_n = {e["id"]: len(e["findings"]) for e in json.load(open(OUT.parent.parent / "DiscoverChat" / "experiments" / "judge_picks.json", encoding="utf-8"))["entries"]}
    Q = pickle.load(open(OUT / "fact_lines_by_q.pkl", "rb"))
    by_fid = {f["fid"]: f for f in pickle.load(open(OUT / "clean.pkl", "rb"))}
    runs = {}
    for arm, labs in (("A", args.a), ("B", args.b)):
        res = []
        for lab in labs:
            d = json.load(open(OUT / "writer_trials" / f"{lab}.json", encoding="utf-8"))
            for r in d["results"]:
                r["_label"] = lab
                res.append(r)
        runs[arm] = {"results": res}
    log = [json.loads(l) for l in open(OUT / ("llm_log_sol.jsonl" if args.model == "sol" else "llm_log_r5.jsonl"), encoding="utf-8")]
    recs_b = json.loads((OUT / (("armb_records_sol_pf.json" if args.plain_facts else "armb_records_sol.json") if args.model == "sol" else "armb_records_r5.json")).read_text(encoding="utf-8"))
    from DiscoverChat import corpus as corpus_mod
    corpus = corpus_mod.load()
    import importlib
    sonnet = importlib.import_module(args.model)  # prices of the model run

    out = {"text_rule": "kept answer, else the writer's last try (lost)",
           "questions": {}}
    for qid in [r["id"] for r in runs["A"]["results"]]:
        q = Q[qid]
        groups = q["names"]
        twin_forms = {}
        for g in groups:
            fs = set()
            for f, v in g:
                fs |= set(forms(f, v))
            for nm in g:
                twin_forms[nm] = fs
        facts = set()
        for ln in q["lines"]:
            if not ln["kind"].startswith("differs"):
                continue
            does = ln["instead"] or ln["category"]
            for fid in ln["fids"]:
                facts.add((ln["name"], does, ln["breakdown"], by_fid[fid]["base"]))
        groups_universe = {(a, b, c) for a, b, c, _ in facts}
        res = {"facts": len(facts), "fact_groups": len(groups_universe)}
        for arm in ("A", "B"):
            r = next(x for x in runs[arm]["results"] if x["id"] == qid)
            text, state = answer_text(r)
            sents = [s.lower() for s in sentences(text)]
            got, got_groups = set(), set()
            for (nm, does, bd, base) in facts:
                for s in sents:
                    if not any(f in s for f in twin_forms[nm]):
                        continue
                    ok = False
                    if isinstance(does, tuple) and does:
                        ok = all(any(f in s for f in forms(bd, v)) for v in does)
                    if not ok:
                        split_ok = any(w in s for w in SPLIT_WORDS.get(bd, [phrase(bd)]))
                        slice_ok = (not base) or any(
                            any(f in s for f in forms(d, v)) for d, v in base)
                        ok = split_ok and slice_ok
                    if ok:
                        got.add((nm, does, bd, base))
                        got_groups.add((nm, does, bd))
                        break
            from DiscoverChat import checks
            cited = set(checks.cited_ids(text))
            place_ids = {c for c in cited if c.startswith("p-")}
            # slice check
            if arm == "A":
                slice_of = {}
                for c in cited - place_ids:
                    rec = corpus.get(c)
                    if rec is not None:
                        slice_of[c] = [list(map(str, x)) for x in (rec.data.get("base_subspace") or [])]
            else:
                slice_of = {x["id"]: x["slice"] + [p for a in x["slice_aliases"] for p in a]
                            for x in recs_b[qid]["records"]}
            checked = failed = 0
            fails = []
            for s in sentences(text):
                tags = set(checks.cited_ids(s))
                for t in tags:
                    sl = slice_of.get(t)
                    if not sl:
                        continue
                    checked += 1
                    low = s.lower()
                    if not any(any(f in low for f in forms(d, v)) for d, v in sl):
                        failed += 1
                        if len(fails) < 3:
                            fails.append({"record": t, "sentence": checks.strip_tags(s)[:200]})
            calls = [c for c in log if (c["turn_id"] or "").startswith(f"wt-{r['_label']}-{qid}-")]
            inp = sum(c["usage"]["prompt_tokens"] for c in calls)
            outp = sum(c["usage"]["completion_tokens"] for c in calls)
            row = {"state": state, "attempts": r["attempts"], "lost_on": r["lost_on"],
                   "words": (r["measures"] or {}).get("words"),
                   "facts_matched": len(got), "fact_groups_matched": len(got_groups),
                   "records_cited": len(cited - place_ids), "sheet_lines_cited": len(place_ids),
                   "records_handed": r["findings"],
                   "writer_calls": len(calls), "writer_in": inp, "writer_out": outp,
                   "writer_usd": round(sonnet.usd(inp, outp), 4),
                   "slice_check": {"checked": checked, "failed": failed, "examples": fails}}
            if arm == "B":
                r1 = json.loads((OUT / (("round1_r4_sol_pf" if args.plain_facts else "round1_r4_sol") if args.model == "sol" else "round1_r4") / f"{qid}.json").read_text(encoding="utf-8"))
                u = (r1.get("call") or {}).get("usage") or {}
                row["round1_in"] = u.get("prompt_tokens", 0)
                row["round1_out"] = u.get("completion_tokens", 0)
                row["round1_usd"] = r1.get("usd", 0)
                picked = r1["picked"]
                if args.match_held:
                    picked = picked[:held_n[qid]]
                picked = set(picked)
                r4 = {ln["line_id"]: ln for ln in R4[qid]["lines"]}
                src_picked = {s for i in picked if i in r4 for s in r4[i]["source_ids"]}
                src_60 = {s for ln in r4.values() for s in ln["source_ids"]}
                broad = [ln for ln in q["lines"] if ln["kind"] == "differs-instead"][:10]
                row["broad10"] = len(broad)
                row["left_out"] = [{"line": ln["line_id"], "sentence": ln["sentence"],
                                    "broadest": ln["broadest"]["name"],
                                    "in_60": bool(set(ln["source_ids"]) & src_60)}
                                   for ln in broad if not set(ln["source_ids"]) & src_picked]
                row["picked_by_kind"] = dict(__import__("collections").Counter(
                    r4[i]["kind"] for i in picked if i in r4))
                row["round1_invalid_ids"] = len(r1.get("dropped", []))
                row["round1_valid_picks"] = len(r1["picked"])
            res[arm] = row
        out["questions"][qid] = res
    tot = defaultdict(float)
    for qid, res in out["questions"].items():
        for arm in ("A", "B"):
            for k in ("facts_matched", "fact_groups_matched", "records_cited", "writer_usd"):
                tot[f"{arm}_{k}"] += res[arm][k]
            tot[f"{arm}_lost"] += res[arm]["state"] == "lost"
        tot["B_round1_usd"] += res["B"]["round1_usd"]
        tot["facts"] += res["facts"]
        tot["fact_groups"] += res["fact_groups"]
    out["totals"] = {k: round(v, 4) for k, v in tot.items()}
    for k in ("broad10",):
        out["totals"]["B_broad10"] = sum(r["B"][k] for r in out["questions"].values())
    out["totals"]["B_left_out"] = sum(len(r["B"]["left_out"]) for r in out["questions"].values())
    out["totals"]["B_left_out_not_in_60"] = sum(1 for r in out["questions"].values() for x in r["B"]["left_out"] if not x["in_60"])
    name = f"t6_{args.tag}"
    save_json(OUT / f"{name}.json", out)
    print(f"{'id':<7}{'facts':>6}{'groups':>7} | A: state facts groups cited  usd | B: state facts groups cited  usd  r1usd  left-out")
    for qid, res in out["questions"].items():
        a, b = res["A"], res["B"]
        print(f"{qid:<7}{res['facts']:>6}{res['fact_groups']:>7} | {a['state']:<5}{a['facts_matched']:>6}{a['fact_groups_matched']:>7}"
              f"{a['records_cited']:>6} {a['writer_usd']:.3f} | {b['state']:<5}{b['facts_matched']:>6}{b['fact_groups_matched']:>7}"
              f"{b['records_cited']:>6} {b['writer_usd']:.3f}  {b['round1_usd']:.3f}  {len(b['left_out'])}"
              f" | slice fails A {a['slice_check']['failed']}/{a['slice_check']['checked']} B {b['slice_check']['failed']}/{b['slice_check']['checked']}")
    print(out["totals"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
