"""Parts 7.3 and 7.4 on every deployment whose cleaned table is on this
machine: the data changes, or the deployment has less. Nothing may fail, and
the figures must follow the new data. Names and values are taken from the
table, so no word of a deployment is written here.
"""
import copy

import numpy as np
import pandas as pd
import pytest
import yaml

from DiscoverChat.picker import prompts, settings
from DiscoverChat.picker.flow import Picker
from DiscoverChat.picker.table import Table
from .conftest import ROOT

VIEWS = ROOT / "local_only" / "views_clean"
CASES = [(p.parent, v) for p in sorted(ROOT.glob("Insights/domain_pack_*/picker.yaml"))
         for v in yaml.safe_load(p.read_text(encoding="utf-8"))["views"]
         if VIEWS.exists()]
pytestmark = pytest.mark.skipif(not CASES, reason="the cleaned table is kept off the repo")


def make(st, df):
    return Picker(Table(df, st.roles, st.groupings), st, None)


@pytest.fixture(scope="module", params=CASES, ids=lambda c: c[1])
def base(request):
    pack, view = request.param
    st = settings.load(str(pack), view)
    return pack, view, st, pd.read_parquet(VIEWS / st.file)


def gaps(st):
    return {s.key for s in st.subjects if s.kind == "gap"}


def everything(p, names):
    """All shapes of question; returns the lines of each."""
    g, out = p.topics.general, []
    money = next(i for i, t in enumerate(p.st.topics, 1) if t.facts[0][0] in gaps(p.st))
    other = next(c for c in p.st.match_order if c not in p.st.place_columns)
    size = p.t.df[other].value_counts()
    what = (other, next(v for v in size.index if v not in p.st.not_recorded(other)))
    for ns, ts in [([], [money]), ([names[0]], [g]), (names[:2], [g]), ([what, names[0]], [money]),
                   ([what], [money]), ([*names[:2], what], [g])]:
        r = p.run("How is it going?", None, dict(names=ns, topics=ts))
        assert r.lines and r.points
        assert sum(ln.heading == "Facts" for ln in r.lines) <= p.st.counts["max_facts"]
        p.read_prompt(r)
        prompts.call2(p.st, r.question, r.lines, r.names)
        assert "{" not in prompts.score(p.st, r.question, r.lines).rsplit("Reply with JSON", 1)[0]
        out.append(r)
    return out


def test_the_data_changes(base):
    pack, view, st, df = base
    ladder = st.roles.ladders[0]
    low = ladder[-1]                                   # the most detailed step
    grp = st.roles.ladders[1][0] if len(st.roles.ladders) > 1 else st.groupings[0]
    time, m = st.roles.time, next(s for s in st.subjects if s.kind == "gap").measures[0]
    d = df.copy()
    size = d[low].value_counts()
    gone, big, other = list(size.index[-2:]), size.index[3], size.index[4]
    d = d[~d[low].isin(gone)].copy()                                    # two places go
    was = [v for v in d[grp].value_counts().index if v not in st.not_recorded(grp)][0]
    d.loc[d[grp] == was, grp] = "Renamed group"                   # one renamed
    extra = d.sample(400, random_state=1).copy()                        # a new one, a new year
    extra[grp], extra[time] = "Brand new group", "2031-2032"
    d = pd.concat([d, extra], ignore_index=True)
    money = [c for c, k in st.roles.kinds.items() if k == "money" and c in d]
    d.loc[d[low] == big, money] *= 3                                    # one place's money x3
    p = make(st, d)
    whole, one, *_ = everything(p, [(low, big), (low, other)])
    t = next(ln for ln in one.lines if ln.measures[:1] == [m] and ln.figures[0]["what"] == "total")
    assert t.figures[0]["value"] == pytest.approx(d.loc[d[low] == big, m].sum())
    ranks = [f for ln in one.lines for f in ln.figures if f["what"] == "rank"]
    assert ranks and max(f["of"] for f in ranks) == d[low].nunique()
    text = " ".join(t for ln in whole.lines for t in [ln.text, *(d["text"] for d in ln.details)])
    assert not any(f"{st.say(low, g)}" in text for g in gone) and st.say(grp, was) not in text
    assert "Renamed group" in text
    names = p.names.match(["Brand new group", str(gone[0])], "Brand new group and more")
    assert names["names"] == [(grp, "Brand new group")]
    # every part's share is that of the new data
    for ln in one.lines:
        for f in ln.figures:
            if f["what"] == "part" and f.get("count"):
                c, v = f["part"]
                x = d[d[low] == big]
                assert f["value"] == pytest.approx((x[c] == v).sum() / x[c].notna().sum())


def test_a_deployment_with_less(base):
    pack, view, st, df = base
    conf = copy.deepcopy(yaml.safe_load((pack / "picker.yaml").read_text(encoding="utf-8"))["views"][view])
    stage = {s["column"] for s in conf["subjects"] if s["kind"] == "stages"}
    link = {s["measures"][0] for s in conf["subjects"] if s["kind"] == "link"}
    n = len(conf["subjects"])
    conf["subjects"] = [s for s in conf["subjects"] if s["kind"] not in ("stages", "link")
                         and not stage & set(s.get("rate_where") or {})]
    left = {s["key"] for s in conf["subjects"]}             # and its topics name only those
    for t in conf.get("topics") or []:
        t["facts"] = [f for f in t["facts"] if (f if isinstance(f, str) else next(iter(f))) in left]
    conf["topics"] = [t for t in conf.get("topics") or [] if t["facts"]]
    conf["small_line"] = [f for f in conf.get("small_line") or []
                          if (f if isinstance(f, str) else next(iter(f))) in left]
    roles = copy.deepcopy(st.roles)
    roles.stages = type(roles.stages)()
    roles.groupings = [c for c in roles.groupings if c not in stage]
    for m in link:
        roles.kinds.pop(m, None)
    less = settings.build(conf, roles, st.file, view)
    p = make(less, df.drop(columns=list(stage | link)))
    low = less.roles.ladders[0][-1]
    vs = [(low, v) for v in df[low].value_counts().index[:2]]
    rs = everything(p, vs)
    assert len(less.subjects) < n
    assert {ln.subject for r in rs for ln in r.lines} <= {s.key for s in less.subjects}
