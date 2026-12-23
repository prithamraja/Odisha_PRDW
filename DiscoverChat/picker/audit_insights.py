"""Is every count, amount and share printed on an insight line right?

Works each one out again with plain pandas, sharing no arithmetic with
patterns.py. The questions: a file of [names, topics] pairs, or (with none)
every name alone and the whole table on each topic.

1. An amount and a share: summed again on the cleaned table, for the asked name
   or for all rows, inside the finding's slice. The text must show them, the
   largest first, and the attached detail must not say otherwise.
2. A count ("in 5 of 9 towns"): each town is tested again, on the table the
   findings were mined from (--mined), with the mining's own rule for "clearly
   the largest"; and once more on the cleaned table, and with no rule but size.
3. A line on no single measure, and "spread evenly", shows a count and no more.

    python -m DiscoverChat.picker.audit_insights --pack … --view … --views-dir …
        --patterns … --mined … [--jobs jobs.json]
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from collections import Counter
from concurrent.futures import ProcessPoolExecutor

import pandas as pd

from . import settings
from .flow import Picker
from .patterns import Patterns
from .table import Table

COUNT = re.compile(r"\b(?:in|on) ([\d,]+) of ([\d,]+) ")
FIGURE = r" \((?P<x>[^()]*?\d[^()]*?)(?:, (?P<p>(?:under |over )?\d+%))?(?P<all> in all)?\)"


# ---- the mining's rules, written out again ----------------------------------------
def clearly(x: pd.Series, pattern: str, ratio: float):
    """The leading group or groups of one distribution, or None: no clear one."""
    s = x.dropna().sort_values(ascending=False, kind="stable")
    need = 4 if "TWO" in pattern else 3
    if len(s) < need or s.sum() == 0:
        return None
    if pattern == "EVENNESS":
        return "even" if s.std() / s.mean() < .15 and s.max() / s.sum() <= 2 / len(s) else None
    if pattern == "ATTRIBUTION":
        ok = s.iloc[0] / s.sum() > .5 and not (s.iloc[1] > 0 and s.iloc[0] / s.iloc[1] < 2)
        return {s.index[0]} if ok else None
    low, k = pattern.startswith(("LAST", "OUTSTANDING_LAST")), 2 if "TWO" in pattern else 1
    if low:
        s = s.sort_values(kind="stable")
    head, rest = s.iloc[:k], s.iloc[k:]
    far, sign = (2.0, 1.5)[k - 1], -1 if low else 1
    sd = rest.std()
    if sd > 0:
        if any(sign * (v - rest.mean()) / sd < far for v in head):
            return None
    elif sign * (head.iloc[-1] - rest.mean()) <= 0:
        return None
    edge, last = rest.iloc[0], head.iloc[-1]
    if edge > 0:
        if k == 1 and (last / edge > ratio if low else last / edge < 1 / ratio):
            return None
        if k == 2 and (last / edge > .77 if low else last / edge < 1.3):
            return None
    return set(head.index)


def largest(x: pd.Series, pattern: str, _):
    """The same with no rule but size."""
    s = x.dropna()
    if not len(s) or pattern == "EVENNESS":
        return None
    low, k = pattern.startswith(("LAST", "OUTSTANDING_LAST")), 2 if "TWO" in pattern else 1
    return set(s.sort_values(ascending=low, kind="stable").index[:k])


class Again:
    """Everything worked out a second time, on one table."""

    def __init__(self, df, st, conf, raw=False):
        self.st, self.ratio, self.excluded, self.memo = st, conf.extremum_ratio, conf.is_excluded, {}
        self.measures = [m for m in conf.measure_names if m in st.roles.kinds and st.roles.kinds[m] != "gap"]
        self.df = df.copy()
        for c in st.groupings:
            s = df[c].astype(object).where(df[c].isna(), df[c].astype(str))
            self.df[c] = (s.replace(st.relabel.get(c, {})) if raw else s).astype("category")

    def slice(self, where):
        d = self.df
        for c, v in where:
            d = d[d[c].isin([str(x) for x in v])] if isinstance(v, (list, tuple)) else d[d[c] == str(v)]
        return d

    def sums(self, where, by, m) -> pd.Series:
        k = ("sums", str(where), by, m)
        if k not in self.memo:
            d = self.slice(where)
            self.memo[k] = d[m].astype(float).groupby(d[by], observed=True).sum(min_count=1).dropna()
        return self.memo[k]

    def count(self, f, *rules) -> list:
        """For each rule: (members where the finding holds, members with rows)."""
        d, lead = self.slice(f["s"]), "even" if f["p"] == "EVENNESS" else set(f["lead"])
        if f["x"] == "measure":
            t = d.groupby(f["b"], observed=True)[[m for m in self.measures if m in d and not self.excluded(m, f["b"])]].sum()
            xs = [t[m] for m in t if (d[m].fillna(0) != 0).any()]     # a measure with no value is not counted
        else:
            t = d.groupby([f["x"], f["b"]], observed=True)[f["m"]].sum()
            xs = [g.droplevel(0) for _, g in t.groupby(level=0, observed=True)]
        of = len(xs) if f["x"] == "measure" else d[f["x"]].nunique()
        return [(sum(rule(x, f["p"], self.ratio) == lead for x in xs), of) for rule in rules]


def number(text: str, st) -> tuple:
    """("$8.5 thousand") -> (8500, how far off the rounding may be)."""
    t = text.removeprefix(st.money.get("prefix", ""))
    n, _, word = t.partition(" ")
    step = next((s for s in st.money.get("steps", []) if s["word"] == word), dict(at=1))
    digits = len(n.partition(".")[2])
    return float(n.replace(",", "")) * step["at"], .5001 * step["at"] / 10 ** digits


def near(p: str, share: float) -> bool:
    if p.startswith("under"):
        return 0 < share < .0051
    if p.startswith("over"):
        return .9949 < share < 1
    return abs(float(p[:-1]) - 100 * share) <= .5001


def check(ln, p, clean, mined, c, bad):
    st, text = p.st, ln.text
    say = lambda why, *x: bad.append((why, text[:260], *x))
    head, groups = ln.figures[0], ln.figures[1:]
    f = p.patterns.f[head["fid"]]
    # -- the count
    got = COUNT.search(text.split(": ", 1)[1])
    printed = tuple(int(x.replace(",", "")) for x in got.groups()) if got else None
    c["counts"] += 1
    if printed != (f["n"], f["of"]):
        say("the count is not the finding's", printed, (f["n"], f["of"]))
    if head["fid"] not in c["seen"]:
        c["seen"].add(head["fid"])
        c["findings"] += 1
        (a, big), (b,) = mined.count(f, clearly, largest), clean.count(f, clearly)
        c["count right on the mined table"] += a == printed
        if a != printed:
            c[f"count not the same on the mined table{', over measures' if f['x'] == 'measure' else ''}"] += 1
            c["ex_mined"].append((text[:200], printed, a, f["p"]))
        c["count not the same on the cleaned table"] += b != printed
        if f["p"] != "EVENNESS":
            c["by size alone: more of them"] += big[0] > printed[0]
            c["by size alone: fewer of them"] += big[0] < printed[0]
            c["by size alone: at least 3 more"] += big[0] >= printed[0] + 3
            if big[0] >= printed[0] + 3:
                c["ex_big"].append((text[:200], printed, big))
    # -- the amounts
    if f["m"] == "(varies)" or f["p"] == "EVENNESS":
        c["lines that may show a count only"] += 1
        if groups or re.search(r"\((?:%s)?[\d.,]+[^()]*%%" % re.escape(st.money.get("prefix", "")), text):
            say("figures where there can be none")
        return
    differs = "instead" in text.rsplit(";", 1)[-1] and ln.shows[0]["kind"].startswith("differs")
    who = sorted((x for x in ln.about), key=str)
    own = {tuple(s["name"]) for s in ln.shows}
    named = ln.shows[0]["instead"] if differs else f["lead"]
    if {g["member"] for g in groups} - set(named):
        say("a figure for a group the line does not name")
    if len(groups) < len(named):
        c["groups with no figure"] += len(named) - len(groups)
    values = []
    for g in groups:
        c["amounts"] += 1
        # the slice: the finding's own, less the name itself, plus the asked name
        base = {(a, v) for a, v in f["s"]} - own
        extra = {tuple(z) for z in g["where"]} - base
        asked = tuple(ln.shows[0]["name"])
        if {tuple(z) for z in g["where"]} < base or extra - ({asked} | own | set(who)) or len(extra) > 1 \
                or (differs and not extra):
            say("not the slice of the finding", g["where"], sorted(base), asked)
        s = clean.sums(g["where"], g["by"], g["measure"])
        x, share = s.get(g["member"]), None
        if x is None:
            say("no such group in the table", g)
            continue
        share = x / s.sum() if s.sum() else None
        values.append(x)
        hit = re.search(re.escape(st.say(g["by"], g["member"])) + FIGURE, text)
        if not hit:
            say("figure not printed", g)
            continue
        n, off = number(hit["x"], st)
        if abs(n - x) > off:
            say("amount", hit["x"], x)
        if (hit["p"] is None) != (st.roles.kinds.get(g["measure"]) == "average" or share is None):
            say("a share where there is none, or none where there is one", hit[0])
        elif hit["p"]:
            c["shares"] += 1
            if not near(hit["p"], share):
                say("share", hit["p"], share)
        if bool(hit["all"]) == differs:
            say("whose rows are these", hit[0])
        for d in ln.details:                          # the detail on the same rows
            sp = d.get("split")
            if sp and sorted(map(str, sp["where"])) == sorted(map(str, g["where"])):
                same = f"{st.say(g['by'], g['member'])} {hit['x']} ({hit['p']})"
                top = s[s != 0].sort_values(ascending=False).index[:p.st.counts["list_parts"]]
                if g["member"] in top[:-1] and same not in d["text"]:
                    say("the detail says otherwise", same, d["text"])
                c["amounts also in the detail"] += same in d["text"]
    if values != sorted(values, reverse=True):
        say("not largest first", values)
    if differs and len(named) == 1 and values and " largest" in text:
        blank = set(st.not_recorded(f["b"])) - set(named)
        if values[0] < s.drop(list(blank), errors="ignore").max():
            say("the group named does not lead there", values[0], s.max())
    if not differs and " largest" in text and values and values[0] < s.max():
        c["leads in most, but is not the largest in all rows"] += 1


def start(a):
    """Once in each worker: the table, the picker, and everything a second time."""
    global W
    sys.path.insert(0, str(settings.ENGINE))
    import phase2_engine as engine
    st = settings.load(a.pack, a.view)
    conf = getattr(engine, a.engine_config)
    df = pd.read_parquet(os.path.join(a.views_dir, st.file))
    p = Picker(t := Table(df, st.roles, st.groupings), st, Patterns.load(a.patterns, st, t))
    clean, mined = Again(df, st, conf), Again(pd.read_parquet(a.mined), st, conf, raw=True)
    W = st, p, clean, mined, set()


def job(chunk):
    st, p, clean, mined, seen = W
    c, bad = Counter(), []
    c["seen"], c["ex_big"], c["ex_mined"] = seen, [], []
    for names, topics in chunk:
        names = [(k, tuple(v) if isinstance(v, list) else v) for k, v in names]
        given = dict(names=names, topics=topics or [p.topics.general])
        st.insight_figures = False
        plain = p.run("x", None, given)
        st.insight_figures = True
        r = p.run("x", None, given)
        c["questions"] += 1
        c["characters before"] += sum(len(x.text) for x in plain.lines)
        c["characters after"] += sum(len(x.text) for x in r.lines)
        if [x.id or x.text for x in plain.lines] != [x.id or x.text for x in r.lines]:
            bad.append(("other lines on the list than without figures", str(names)))
        for ln in r.lines:
            if ln.heading == "Insights":
                c["insight lines"] += 1
                check(ln, p, clean, mined, c, bad)
    return c, bad


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    for x in ("pack", "view", "views-dir", "patterns", "mined"):
        ap.add_argument(f"--{x}", required=True)
    ap.add_argument("--engine-config", default="VIEW1_CONFIG", help="the mining's settings for this view")
    ap.add_argument("--jobs")
    ap.add_argument("--every", type=int, default=1, help="only every n-th question, for a quick look")
    ap.add_argument("--workers", type=int, default=6)
    a = ap.parse_args(argv)
    if a.jobs:
        jobs = json.load(open(a.jobs, encoding="utf-8"))
    else:
        st = settings.load(a.pack, a.view)
        df = pd.read_parquet(os.path.join(a.views_dir, st.file))
        jobs = [([(c, v)], None) for c in st.match_order
                for v in df[c].dropna().astype(str).unique() if v not in st.not_recorded(c)]
        jobs += [([], [t]) for t in range(1, len(st.topics) + 1)]
    jobs, n = jobs[::a.every], a.workers * 4
    c, bad, lists = Counter(), [], dict(ex_big=[], ex_mined=[])
    with ProcessPoolExecutor(a.workers, initializer=start, initargs=(a,)) as ex:
        for x, b in ex.map(job, [jobs[i::n] for i in range(n)]):
            x.pop("seen")
            for k in lists:
                lists[k] += x.pop(k)
            c += x
            bad += b
    for k, v in c.items():
        print(f"{v:>12,}  {k}")
    print(len(bad), "wrong", dict(Counter(b[0] for b in bad)))
    for kind in dict.fromkeys(b[0] for b in bad):
        for b in [b for b in bad if b[0] == kind][:4]:
            print("  ", b)
    for k, title in (("ex_mined", "counts not found again on the mined table"),
                     ("ex_big", "counts far below the count by size alone")):
        print(f"\n{title}, examples:")
        for b in list({b[0]: b for b in lists[k]}.values())[:12]:
            print("  ", b)
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
