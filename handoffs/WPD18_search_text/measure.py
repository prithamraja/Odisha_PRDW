#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""WP-D18 T1: measure the three arms with STORED query vectors only.

    python handoffs/WPD18_search_text/measure.py <arms_dir> <out.json>

No query is embedded: a guard embedder raises if anything asks for one, and a
question with no stored vector is listed as skipped. Query vectors:
  - the 61 `run_arms.py` questions: query_vectors_run_arms.npz beside this
    script (embedded once by WP-D5 run_arms, keyed by question id);
  - the 76 offline gate questions: handoffs/WPD15_trial/offline_baseline_vectors.npy;
  - the 53 held questions: handoffs/WPD17_cautions/query_vectors_held.pkl.
Arm A is the stored findings matrix; B and C are built per record from
<arms_dir>/arm_vectors.npz (or the stored vector where the text is today's),
rounded to fp16 exactly as the store would hold them.
"""
import gzip
import json
import pickle
import statistics
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
sys.path.insert(0, str(REPO))
sys.path.insert(0, str(REPO / "DiscoverChat" / "experiments"))

import logging                                                   # noqa: E402
logging.basicConfig(level=logging.ERROR)

from DiscoverChat import config, gates                          # noqa: E402
from DiscoverChat.retrieval import Retriever                    # noqa: E402
import run_arms                                                  # noqa: E402

ARMS = ("A", "B", "C")
RUN_ARMS_KEY = {"A": "A_bare", "B": "B_enriched", "C": "C_hybrid"}   # slots in run_arms.metrics


class NoEmbed:
    def query(self, text):
        raise LookupError("no stored vector for: " + text)

    def documents(self, texts):
        raise LookupError("documents are never embedded here")


def arm_matrices(arms_dir, store_findings):
    with gzip.open(Path(arms_dir) / "arm_texts.json.gz", "rt", encoding="utf-8") as fh:
        rows = json.load(fh)["rows"]
    d = np.load(Path(arms_dir) / "arm_vectors.npz", allow_pickle=False)
    pin = json.loads(str(d["semantic_pin"]))
    sys.path.insert(0, str(REPO / "Insights" / "src"))
    import phase5d_retrieval_corpus as p5d
    assert pin == p5d.semantic_pin(), pin
    new = {str(s): v for s, v in zip(d["sha256"], d["vectors"])}
    out = {"A": store_findings}
    for arm in ("B", "C"):
        m = np.empty_like(store_findings)
        for i, r in enumerate(rows):
            s = r["sha_" + arm.lower()]
            if s == r["sha_a"]:
                m[i] = store_findings[i]
            else:
                m[i] = np.asarray(new[s], dtype=np.float16).astype(np.float32)
        out[arm] = m
    return out, rows


def main(arms_dir, out_path):
    r = Retriever(embedder=NoEmbed())
    corpus = r.corpus
    nf = corpus.meta["findings"]
    full = corpus.vectors
    mats, rows = arm_matrices(arms_dir, full[:nf].copy())
    decomp = full[nf:]

    # ---- query vectors -------------------------------------------------
    trial = REPO / "handoffs" / "WPD15_trial"
    with gzip.open(trial / "offline_baseline_answers.json.gz", "rt", encoding="utf-8") as fh:
        base = json.load(fh)
    vecs = np.load(trial / "offline_baseline_vectors.npy")
    cache = {t: vecs[i] for i, t in enumerate(base["vector_texts"])}
    held_vecs = pickle.load(open(REPO / "handoffs" / "WPD17_cautions" / "query_vectors_held.pkl", "rb"))
    for t, v in held_vecs.items():
        cache.setdefault(t, v)
    r._query_cache = cache
    held = json.loads((REPO / "DiscoverChat" / "experiments" / "judge_picks.json")
                      .read_text(encoding="utf-8"))["entries"]

    # ---- 1. run_arms metrics -------------------------------------------
    questions = json.load(open(REPO / "DiscoverChat" / "experiments" / "questions.json",
                               encoding="utf-8"))["questions"]
    qz = np.load(HERE / "query_vectors_run_arms.npz")
    ra_rows = []
    for q in questions:
        qv = qz[q["id"]]
        rec = {"id": q["id"], "kind": q["kind"], "text": q["text"], "arms": {}}
        for arm in ARMS:
            res = r.score(q["text"], use_boost=True, threshold=-1.0, query_vector=qv,
                          vectors=mats[arm], collapse=True)
            rec["arms"][RUN_ARMS_KEY[arm]] = [
                {"row": h.finding.row, "id": h.finding.id, "score": h.score}
                for h in res.hits[:60]]
        ra_rows.append(rec)
    m = run_arms.metrics(corpus, questions, ra_rows)
    run_arms_table = {}
    for thr in (0.50, 0.55, 0.60, 0.62, 0.65):
        run_arms_table[f"{thr:.2f}"] = {
            arm: next(x for x in m[RUN_ARMS_KEY[arm]] if abs(x["threshold"] - thr) < 1e-9)
            for arm in ARMS}
    none_answers = {}
    for rec in ra_rows:
        if rec["kind"] != "none":
            continue
        none_answers[rec["text"]] = {
            arm: [h["id"] for h in rec["arms"][RUN_ARMS_KEY[arm]]
                  if h["score"] >= config.RELEVANCE_THRESHOLD][:config.ANSWER_CAP]
            for arm in ARMS}

    # ---- 2-4. pools, held picks, score shift ---------------------------
    pool_qs = [("gate", q) for q in base["questions"]] + \
              [("held:" + e["id"], e["question"]) for e in held]
    pools, skipped, threshold_hits = {}, [], {}
    shift = {arm: {"top1": [], "clear_050": [], "clear_062": []} for arm in ARMS}
    seen = set()
    for kind, q in pool_qs:
        slots = r.extractor.extract(q)
        qv = cache.get(slots.expanded)
        if qv is None:
            skipped.append({"kind": kind, "question": q, "why": "no stored query vector"})
            continue
        pools.setdefault(q, {"kind": [], "arms": {}})["kind"].append(kind)
        if q in seen:
            continue
        seen.add(q)
        boost, _why = r.structural_boost(slots)
        for arm in ARMS:
            corpus.vectors = np.vstack([mats[arm], decomp])
            res = r.pool(q, query_vector=qv)
            pools[q]["arms"][arm] = [h.finding.id for h in res.hits]
            th = r.score(q, query_vector=qv)
            threshold_hits.setdefault(q, {})[arm] = [h.finding.id for h in th.hits]
            total = mats[arm] @ np.asarray(qv, dtype=np.float32) + boost[:nf]
            shift[arm]["top1"].append(float(total.max()))
            shift[arm]["clear_050"].append(int((total >= 0.50).sum()))
            shift[arm]["clear_062"].append(int((total >= 0.62).sum()))
    corpus.vectors = full

    overlap = {}
    for arm in ("B", "C"):
        kept = []
        for q, p in pools.items():
            a, x = set(p["arms"]["A"]), set(p["arms"][arm])
            kept.append(len(a & x) / len(a) if a else 1.0)
        overlap[arm] = {"questions": len(kept),
                        "kept_share_middle": round(statistics.median(kept), 4),
                        "kept_share_lowest": round(min(kept), 4),
                        "pools_identical": sum(1 for q, p in pools.items()
                                               if p["arms"]["A"] == p["arms"][arm]),
                        "pools_same_set": sum(1 for q, p in pools.items()
                                              if set(p["arms"]["A"]) == set(p["arms"][arm])),
                        "threshold_hits_changed": sum(
                            1 for q in threshold_hits
                            if threshold_hits[q]["A"] != threshold_hits[q][arm])}

    held_out = {arm: [] for arm in ARMS}
    held_total = 0
    for e in held:
        q = e["question"]
        if q not in pools:
            continue
        for f in e.get("findings", []):
            held_total += 1 if True else 0
        for arm in ARMS:
            pool = set(pools[q]["arms"][arm])
            for f in e.get("findings", []):
                if f["id"] not in pool:
                    held_out[arm].append({"held_id": e["id"], "question": q,
                                          "insight": f["id"], "kind": f.get("kind"),
                                          "in_arm_A_pool": f["id"] in set(pools[q]["arms"]["A"])})
    held_total = sum(len(e.get("findings", [])) for e in held if e["question"] in pools)

    no_match = {}
    for q in gates.NO_MATCH_QUESTIONS:
        slots = r.extractor.extract(q)
        qv = cache.get(slots.expanded)
        if qv is None:
            no_match[q] = "no stored vector"
            continue
        no_match[q] = {}
        for arm in ARMS:
            res = r.score(q, query_vector=qv, vectors=mats[arm])
            no_match[q][arm] = {"hits": [h.finding.id for h in res.hits],
                                "best_cosine": round(res.best_cosine, 4)}

    def summ(v):
        return {"median": round(statistics.median(v), 4), "mean": round(statistics.mean(v), 4),
                "min": round(min(v), 4), "max": round(max(v), 4)}
    score_shift = {arm: {k: summ(v) for k, v in shift[arm].items()} for arm in ARMS}
    score_shift["questions"] = len(shift["A"]["top1"])
    score_shift["top1_moved"] = {arm: summ([x - a for x, a in zip(shift[arm]["top1"], shift["A"]["top1"])])
                                 for arm in ("B", "C")}

    a62 = run_arms_table["0.62"]
    stops = []
    for arm in ("B", "C"):
        # "now returns something": a none question that returned nothing under
        # arm A. One run_arms none question ("Who is the current Sarpanch of
        # Chikilli?") already returns a finding under A; in the chat a fixed rule
        # sends it to Ask before any search (route 'lookup', "asks who holds a
        # post or role"), so its hits here are never shown. Reported, not a stop.
        if any(none_answers[q][arm] and not none_answers[q]["A"] for q in none_answers):
            stops.append(f"{arm}: a 'none' question now returns something")
        if any(no_match[q][arm]["hits"] for q in no_match if isinstance(no_match[q], dict)):
            stops.append(f"{arm}: a gate no-match question returns something")
        if a62[arm]["geo_hit_rate"] < a62["A"]["geo_hit_rate"]:
            stops.append(f"{arm}: geo hit-rate below A")
        if a62[arm]["measure_precision"] < a62["A"]["measure_precision"]:
            stops.append(f"{arm}: measure precision below A")
    stop_by_arm = {arm: [s for s in stops if s.startswith(arm + ":")] for arm in ("B", "C")}

    out = {
        "what_this_is": "WP-D18 T1. Stored query vectors only; production threshold path "
                        "(boost on) for the run_arms metrics at 0.62, judged path pool "
                        "(floor 0.50, 100) over both stores for the pools.",
        "run_arms_metrics": run_arms_table,
        "none_questions_answers_at_0.62": none_answers,
        "gate_no_match": no_match,
        "pool_overlap_vs_A": overlap,
        "held_insights": {"total_in_scope": held_total,
                          "not_in_pool": {arm: len(v) for arm, v in held_out.items()},
                          "dropped_vs_A": {arm: [x for x in held_out[arm] if x["in_arm_A_pool"]]
                                           for arm in ("B", "C")},
                          "not_in_pool_detail": held_out},
        "score_shift_findings": score_shift,
        "skipped_questions": skipped,
        "stop_conditions": stop_by_arm,
        "pools": pools,
    }
    Path(out_path).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    brief = {k: out[k] for k in ("pool_overlap_vs_A", "score_shift_findings", "stop_conditions")}
    brief["held"] = {k: out["held_insights"][k] for k in ("total_in_scope", "not_in_pool")}
    brief["held_dropped_vs_A"] = {a: len(v) for a, v in out["held_insights"]["dropped_vs_A"].items()}
    brief["skipped"] = len(skipped)
    brief["at_0.62"] = {arm: {k: a62[arm][k] for k in ("geo_hit_rate", "geo_place_named_precision",
                                                       "measure_precision", "measure_answered_rate",
                                                       "none_false_answer_rate", "geo_shown_per_question")}
                        for arm in ARMS}
    print(json.dumps(brief, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
