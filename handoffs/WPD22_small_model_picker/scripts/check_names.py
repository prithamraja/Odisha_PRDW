"""Code's half of Call 1: given the words a model would copy, does code find
the right name? Uses the 24 questions that must not stop. No model call."""
import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from DiscoverChat.picker import bench  # noqa: E402

args = argparse.Namespace(
    pack=str(ROOT / "Insights/domain_pack_prdw"), view="view1", keys=None, ids=None, tune=False,
    views_dir=str(ROOT / "local_only/views_clean"), patterns=None, templates=None, model=None)
p = bench.load(args)
k, qs = bench.keys(args)
typed = {"Sundargarh": "Sundergarh", "XV Finance Commission": "XV FC", "Untied": "untied grants"}
bad = n = 0
for q in k["must_not_stop"] + [dict(question=x["question"], names=x["names"]) for x in qs]:
    words = [typed.get(v, v) for _, v in q["names"]]
    words = [m.group(0) if (m := re.search(re.escape(w), q["question"], re.I)) else w.split()[0] for w in words]
    kind = re.compile(r"\s+(block|district|GP)\b", re.I)
    longer = [w + (m.group(0) if (m := kind.match(q["question"][q["question"].find(w) + len(w):])) else "")
              for w in words]
    for copied in {tuple(words), tuple(longer)}:
        n += 1
        got = p.names.match(list(copied), q["question"])
        if [list(x) for x in got["names"]] != q["names"]:
            bad += 1
            print("WRONG", q["question"], copied, got)
        elif got["clashes"]:
            print("clash logged:", q["question"], [c["could_be"] for c in got["clashes"]])
print(f"{n - bad} of {n} right")
