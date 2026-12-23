"""Build the picker's pattern store from WP-D20's cleaned findings and lines.

Reads local_only/wpd20/{clean,_full,facts_clean}.pkl (copies of the WP-D20
outputs) and writes local_only/patterns_d22.json.gz. Scores are the engine's
own: conciseness recomputed on the cleaned finding, times impact (as WP-D20's
r4_select.Scorer). No model is called.

    python handoffs/WPD22_small_model_picker/scripts/build_pattern_store.py
"""
import pickle
import sys
import time
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT), str(ROOT / "Insights" / "src")]
from DiscoverChat.picker import patterns, settings  # noqa: E402
from phase2_engine import VIEW1_CONFIG, compute_conciseness  # noqa: E402

D = ROOT / "local_only" / "wpd20"
t0 = time.time()
clean = pickle.load(open(D / "clean.pkl", "rb"))
full = pickle.load(open(D / "_full.pkl", "rb"))
lines = pickle.load(open(D / "facts_clean.pkl", "rb"))
scores = {}
for f in clean:
    cand = SimpleNamespace(hdp_size=f["m"], commonness_sets=[{"proportion": f["n"] / f["m"]}],
                           exceptions=[{"category": e["category"]} for e in f["exceptions"]])
    scores[f["fid"]] = compute_conciseness(cand, VIEW1_CONFIG) * full[f["fid"] - 1]["impact"]
PACK = str(ROOT / "Insights" / "domain_pack_prdw")
rel, dirty = settings.relabels(PACK, "view1"), settings.mended(PACK, "view1")
store = patterns.build_store(clean, lines, scores, rel, dirty)
out = ROOT / "local_only" / "patterns_d22.json.gz"
patterns.save_store(store, out)
print(len(store["findings"]), "findings,", len(store["lines"]), "lines,",
      round(out.stat().st_size / 1e6, 1), "MB,", round(time.time() - t0), "s; relabelled:", rel)
