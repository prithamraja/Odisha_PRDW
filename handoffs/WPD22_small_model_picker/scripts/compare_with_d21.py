"""WP-D22 gate 3, second check: the picker's totals, gaps, make-ups, stages and
blanks against the plain facts file that WP-D21 built with other code."""
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from DiscoverChat.picker import settings  # noqa: E402
from DiscoverChat.picker.facts import Facts  # noqa: E402
from DiscoverChat.picker.table import Table  # noqa: E402

st = settings.load(str(ROOT / "Insights/domain_pack_prdw"), "view1")
t = Table(pd.read_parquet(ROOT / "local_only/views_clean" / st.file), st.roles, st.groupings)
fx = Facts(t, st)
doc = json.load(open(ROOT / "local_only/view1_plain_facts_d21.json", encoding="utf-8"))
gap = fx.main_gap()
c, bad = Counter(), []


def same(kind, a, b, note):
    c[kind] += 1
    a, b = (0.0 if x is None else float(x) for x in (a, b))
    if abs(a - b) > max(0.51, 1e-5 * abs(b)) if kind != "share" else abs(a - b) > 1e-5:
        bad.append((kind, note, a, b))


for s in doc["sheets"]:
    col, v = s["name"].get("column"), s["name"]["value"]
    if col and col not in t.codes:
        continue
    sc = fx.scope((col, v) if col else None)
    for f in s["facts"]:
        g, k = f["figures"], f["type"]
        if k == "size":
            same("rows", sc.mask.sum(), g["rows"], v)
            for m, x in g["totals"].items():
                same("total", t.total(sc.mask, m), x, (v, m))
        elif k == "gap" and f["measure"] == f"{gap.to} - {gap.measures[0]}":
            x = t.total(sc.mask, (gap.measures[0], gap.to))
            same("gap", abs(x), g["size"], v)
            same("gap direction", (x > 0) - (x < 0),
                 {"below": 1, "above": -1}.get(g["direction"], 0), v)
        elif k == "make_up" and f["split"] in t.codes and f["measure"] in st.roles.kinds:
            sp = t.split(sc.mask, f["split"], f["measure"])
            for d in g["top"]:
                if "share" in d and t.total(sc.mask, f["measure"]):
                    same("share", sp[d["group"]][0] / t.total(sc.mask, f["measure"]), d["share"],
                         (v, f["split"], f["measure"], d["group"]))
        elif k == "stages":
            for lab, d in g["stages"].items():
                same("stage rows", (sc.mask & t.member(f["split"], lab)).sum(), d["rows"], (v, lab))
        elif k == "blanks" and f["split"] in t.codes:
            same("blank rows", (sc.mask & t.member(f["split"], g["label"])).sum(), g["rows"], (v, g["label"]))
print(dict(c))
print(len(bad), "different")
for b in bad[:15]:
    print("  ", b)
