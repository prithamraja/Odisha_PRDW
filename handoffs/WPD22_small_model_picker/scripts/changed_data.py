"""WP-D22 Part 7.3, the printout: change the data, keep the settings, and see
which key facts moved and which no longer exist. Writes nothing.

The change: two GPs removed, one sector renamed, a new sector and a new year
added, one GP's amounts multiplied by 3.
"""
import argparse
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from DiscoverChat.picker import bench  # noqa: E402
from DiscoverChat.picker.facts import Facts  # noqa: E402
from DiscoverChat.picker.flow import Picker  # noqa: E402
from DiscoverChat.picker.score import NOWHERE, Scorer  # noqa: E402
from DiscoverChat.picker.table import Table  # noqa: E402

args = argparse.Namespace(
    pack=str(ROOT / "Insights/domain_pack_prdw"), view="view1", keys=None, ids=None, tune=False,
    views_dir=str(ROOT / "local_only/views_clean"), patterns=None, templates=None, model=None)
old = bench.load(args)
_, qs = bench.keys(args)
d = old.t.df.copy()
d = d[~d.gp_name.isin(["Dutimendi", "Haldikudar"])]
d.loc[d.focus_area_name == "Sanitation", "focus_area_name"] = "Clean villages"
money = [c for c, k in old.st.roles.kinds.items() if k in ("money", "gap") and c in d]
d.loc[d.gp_name == "Laxmipur", money] *= 3
new_rows = d.sample(500, random_state=7).copy()
new_rows["focus_area_name"], new_rows["fiscal_year"] = "Forestry", "2026-2027"
d = pd.concat([d, new_rows], ignore_index=True)
new = Picker(Table(d, old.st.roles, old.st.groupings), old.st, None)
print(f"{len(old.t.df):,} rows before, {len(d):,} after")


def gone(p, names):
    return [n for n in names if n[1] not in p.t.pos.get(n[0], {})]


def texts(p, r, q, addr):
    """What the reader sees for one address: the line, or the detail."""
    sc = Scorer(p)
    out = []
    for nm in sc._names(addr, q["names"]):
        for ln in r.lines:
            if any(sc._fact(s, addr, nm) for s in ln.shows):
                out.append(ln.text)
                break
            hit = [x["text"] for x in ln.details if any(sc._fact(s, addr, nm) for s in x["shows"])]
            if hit:
                out.append(hit[0])
                break
    return out


moved = same = lost = 0
for q in qs:
    a = old.run(q["question"], None, bench.given(old, q))
    g = gone(new, [tuple(n) for n in q["names"]])
    if g:
        print(q["id"], "the name no longer exists:", g)
        lost += len(q["must"])
        continue
    b = new.run(q["question"], None, bench.given(new, q))
    sa, sb = Scorer(old), Scorer(new)
    for must in q["must"]:
        if must.get("opened"):
            continue
        for x in must.get("facts", []):
            wa = sa.status(sa.where(a, x, q["names"], sa._fact))
            wb = sb.status(sb.where(b, x, q["names"], sb._fact))
            if wa == NOWHERE:
                continue
            say = f"{q['id']} {must['say']} [{x.get('member') or x.get('stage') or 'main line'}]"
            if wb == NOWHERE:
                lost += 1
                print("NO LONGER THERE", say)
            elif texts(old, a, q, x) != texts(new, b, q, x):
                moved += 1
                print("MOVED          ", say, "" if wa == wb else f"({wa} -> {wb})")
            else:
                same += 1
print(f"{moved} moved, {same} the same, {lost} no longer there; nothing failed")
