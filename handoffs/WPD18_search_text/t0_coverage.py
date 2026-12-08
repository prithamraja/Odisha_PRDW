#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""WP-D18 T0 step 3: run `cleaned_sentence` and `enrich_candidates_with_stats`
over every record of the findings store, and count what fails or looks odd.

    python handoffs/WPD18_search_text/t0_coverage.py <out.json>

No model, no network. `enrich_candidates_with_stats` is called once per view
with the whole list (it reads the parquet on every call).
"""
import collections
import json
import os
import re
import sys
import time
import traceback

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(REPO, "Insights", "src"))

import phase5d_retrieval_corpus as p5d          # noqa: E402
import phase5e_insight_prose as p5e             # noqa: E402
import phase5b_report as p5b                    # noqa: E402

SNAKE = re.compile(r"\b[a-z]+(?:_[a-z0-9]+)+\b")


def odd_sentence(text):
    """Why a readable sentence looks wrong, or None."""
    why = []
    if not text or not text.strip():
        why.append("empty")
    if "(varies)" in text:
        why.append("'(varies)' left in")
    if re.search(r"PERIOD_\d+", text):
        why.append("PERIOD_ token left in")
    if "does not describe in words" in text:
        why.append("unknown pattern type")
    if re.search(r"\bNone\b", text):
        why.append("'None' in text")
    snake = [s for s in SNAKE.findall(text)]
    if snake:
        why.append("column name left in: " + ", ".join(sorted(set(snake))[:4]))
    return why or None


def main(out_path):
    payload = p5d.read_corpus_json(p5d.CORPUS_PATH)
    records = payload["records"]
    by_type = collections.defaultdict(lambda: collections.Counter())
    sentence_fail, sentence_odd = [], []
    t0 = time.time()
    for r in records:
        pt = r["pattern_type"]
        by_type[pt]["records"] += 1
        try:
            s = p5e.cleaned_sentence(r)
        except Exception as exc:
            by_type[pt]["sentence_error"] += 1
            sentence_fail.append({"id": r["finding_id"], "pattern_type": pt,
                                  "error": f"{type(exc).__name__}: {exc}"})
            continue
        why = odd_sentence(s)
        if why:
            by_type[pt]["sentence_odd"] += 1
            sentence_odd.append({"id": r["finding_id"], "pattern_type": pt,
                                 "why": why, "sentence": s,
                                 "raw": r["sentence"]})
    t_sentence = time.time() - t0

    t0 = time.time()
    figures_out = {}
    enrich_errors = []
    for view in p5d.VIEWS:
        rows = [r for r in records if r["view"] == view]
        try:
            out = p5b.enrich_candidates_with_stats(view, rows, p5b.VIEW_CONFIGS[view])
        except Exception as exc:
            enrich_errors.append({"view": view, "error": traceback.format_exc()})
            continue
        for r, e in zip(rows, out):
            assert e["finding_id"] == r["finding_id"]
            figures_out[r["finding_id"]] = e.get("stats") or {}
    t_enrich = time.time() - t0

    stat_kinds = collections.Counter()
    odd_figures = []
    for r in records:
        pt = r["pattern_type"]
        st = figures_out.get(r["finding_id"])
        if st is None:
            by_type[pt]["figures_error"] += 1
            continue
        varies = r["measure"] == "(varies)" or r["breakdown"] == "(varies)"
        if "top_values" in st:
            by_type[pt]["figures"] += 1
            stat_kinds["figures"] += 1
            n = st.get("count_breakdown_values")
            # A highlighted group the sentence names that is not among the
            # groups at all would mean the figures are for some other slice.
            if not st["top_values"]:
                odd_figures.append({"id": r["finding_id"], "why": "empty top_values"})
                by_type[pt]["figures_odd"] += 1
            elif not isinstance(n, int) or n < 1:
                odd_figures.append({"id": r["finding_id"], "why": f"count {n!r}"})
                by_type[pt]["figures_odd"] += 1
        elif varies:
            by_type[pt]["no_figures_varies"] += 1
            stat_kinds["varies"] += 1
        else:
            note = st.get("note", "(no note)")
            by_type[pt]["figures_odd"] += 1
            stat_kinds["note: " + note] += 1
            odd_figures.append({"id": r["finding_id"], "why": "no figures: " + note,
                                "view": r["view"], "measure": r["measure"],
                                "breakdown": r["breakdown"],
                                "base_subspace": r["base_subspace"]})

    n = len(records)
    fails = len(sentence_fail)
    summary = {
        "records": n,
        "sentence_seconds": round(t_sentence, 1),
        "enrich_seconds": round(t_enrich, 1),
        "readable_sentence_failed": fails,
        "readable_sentence_failed_share": round(fails / n, 4),
        "readable_sentence_odd": len(sentence_odd),
        "figures": dict(stat_kinds),
        "figures_odd": len(odd_figures),
        "enrich_errors": enrich_errors,
        "stop_if_over_2pct_fail": fails / n > 0.02,
        "by_pattern_type": {k: dict(v) for k, v in sorted(by_type.items())},
    }
    json.dump({"summary": summary, "sentence_failed": sentence_fail,
               "sentence_odd": sentence_odd, "figures_odd": odd_figures},
              open(out_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps(summary, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main(sys.argv[1])
