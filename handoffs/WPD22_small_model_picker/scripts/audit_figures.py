"""WP-D22 gate 3: does every line's figure match the cleaned table?

Works each figure out again with plain pandas, sharing no arithmetic with the
picker, for: every name that a question can use, the whole table with every
topic on, neighbouring pairs side by side, and opened parts. Two checks:

1. the figures attached to each line;
2. the text: every percentage, amount and count a reader sees, in lines and in
   attached details, must be one of the values worked out here.

    python handoffs/WPD22_small_model_picker/scripts/audit_figures.py
"""
import argparse
import re
import sys
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from DiscoverChat.picker import settings  # noqa: E402
from DiscoverChat.picker.facts import Facts  # noqa: E402
from DiscoverChat.picker.table import Table  # noqa: E402

PACK, VIEWS = ROOT / "Insights/domain_pack_prdw", ROOT / "local_only/views_clean"


class Truth:
    def __init__(self, st, df):
        self.st, self.peers = st, {}
        self.df = df.copy()
        for c in st.groupings:                      # text once, blanks stay blank
            self.df[c] = df[c].astype(object).where(df[c].isna(), df[c].astype(str))
        self.rows = lru_cache(maxsize=4000)(self._rows)
        self.subj = {s.key: s for s in st.subjects}

    def _rows(self, where):
        d = self.df
        for c, v in where:
            d = d[d[c] == str(v)]
        return d

    def at(self, where):
        return self.rows(tuple(tuple(x) for x in where))

    def values(self, d, m):
        """One number per row: a column, or earlier minus later."""
        return d[m[0]] - d[m[1]] if isinstance(m, tuple) else d[m]

    def num_den(self, d, key, m):
        s = self.subj[key]
        if s.kind in ("gap", "link"):
            if self.st.rate_rows == "matched":
                d = d[d[s.measures[0]].notna() & d[s.to].notna()]
            return d[s.to], d[s.measures[0]]
        for c, v in s.rate_where.items():
            d = d[d[c].isin(v)]
        x = d[m].dropna().astype(float)
        return x, x * 0 + 1

    def rate(self, d, key, m):
        n, k = self.num_den(d, key, m)
        return n.sum() / k.sum() if k.sum() else None

    def rates(self, d, col, key, m):
        """The rate of every member of a grouping at once."""
        n, k = self.num_den(d, key, m)
        by = d.loc[n.index, col]
        n, k = n.groupby(by).sum(), k.groupby(by).sum()
        return (n / k)[k > 0]

    def total(self, d, m):
        x = self.values(d, m).dropna().astype(float)
        return x.sum() if len(x) else None

    def shares(self, d, col, m, key=None):
        s = self.subj.get(key)
        if s is not None and s.kind == "yes_no" and self.st.roles.kinds.get(m) == "yes_no":
            for c, v in s.rate_where.items():
                d = d[d[c].isin(v)]
        x = self.values(d, m).astype(float)
        g = x.groupby(d[col]).sum(min_count=1).dropna()
        if g.sum() < 0:
            g = -g
        g = g.clip(lower=0)
        return g / g.sum() if g.sum() else g

    def rank(self, series, v, col):
        nr = self.st.not_recorded(col)
        s = series.dropna()
        s = s[[k for k in s.index if k not in nr]]
        x = s[v]
        return int((s > x + 1e-9).sum()) + 1, int((s < x - 1e-9).sum()) + 1, len(s)


def close(a, b):
    return a is not None and b is not None and abs(a - b) <= 1e-6 * max(1, abs(a), abs(b))


def check_figure(tr, f, subject, name, part):
    d = tr.at(f["where"])
    m = f.get("measure")
    m = tuple(m) if isinstance(m, list) else m
    k = f["what"]
    if k == "total":
        return close(tr.total(d, m), f["value"])
    if k == "rows":
        return len(d) == f["value"]
    if k == "rate":
        return close(tr.rate(d, f["subject"], m), f["value"])
    if k == "share":
        return close(tr.total(d, m) / tr.total(tr.at(f["of"]), m), f["value"])
    if k == "net_share":
        c, v = f["part"]
        x = tr.values(d, m).astype(float)
        return close(x[d[c] == v].sum() / x.sum(), f["value"])
    if k == "part":
        c, v = f["part"]
        if f.get("count"):
            ok = close((d[c] == v).sum() / d[c].notna().sum(), f["value"])
            fr = tr.at([part] if part else [])
            return ok and close((fr[c] == v).sum() / fr[c].notna().sum(), f["against"])
        sh = tr.shares(d, c, m, subject)
        return close(float(sh.get(v, 0.0)), f["value"])
    if k == "rank":
        col, v = f["where"][0]
        key = (part, col, f["by"], f.get("subject"), m, str(f.get("label")))
        if key not in tr.peers:                     # one series serves all its members
            fr = tr.at([part] if part else [])
            g = fr.groupby(fr[col])
            if f["by"] == "rate":
                s = tr.rates(fr, col, f["subject"], m)
            elif f["by"] == "amount":
                s = pd.Series({u: tr.total(x, m) for u, x in g}, dtype=float)
            else:
                c, lab = f["label"]
                s = pd.Series({u: (x[c] == lab).mean() for u, x in g}, dtype=float)
            tr.peers[key] = s
        s = tr.peers[key]
        return tr.rank(s, v, col) == (f["high"], f["low"], f["of"])
    raise ValueError(k)


# ---- the text ---------------------------------------------------------------
def pct(x):
    p = x * 100
    if 0 < p < 1:
        return "under 1%"
    if 99 < p < 100 and round(p) == 100:
        return "over 99%"
    return f"{p:.0f}%"


def near(txt, x):
    """The written percentage is x to the nearest whole."""
    n = re.search(r"\d+", txt)
    if txt.startswith("under"):
        return 0 < x < 0.0101
    if txt.startswith("over"):
        return 0.9899 < x < 1
    return abs(int(n.group()) - x * 100) <= 0.5001


SHARE = r"{who} -?(?:Rs )?-?[\d.,]+(?: crore| lakh)? \(((?:under |over )?\d+%)\)"
RATE = r"{who} ((?:under |over )?\d+%)"


def check_text(tr, text, shows, cache):
    """Each share and rate that a detail or a grouping line prints beside a
    member is worked out again. Returns (checked, wrong list)."""
    n, bad = 0, []
    st = tr.st
    halves = re.split(r"(?:; |\. )(?=[^.;]*: lowest )", text, maxsplit=1)
    for a in shows:
        if a.get("what") not in ("share", "rate") or "member" not in a:
            continue
        where = tuple(tuple(x) for x in (a["name"], a.get("part")) if x)
        s = tr.subj[a["subject"]]
        m = a.get("measure") or s.measures[0]
        who = r"(?<![\w])" + re.escape(st.say(a["grouping"], a["member"]))
        if a["what"] == "share":
            hit = re.search(SHARE.format(who=who), halves[0]) or re.search(RATE.format(who=who), halves[0])
        else:
            hit = re.search(RATE.format(who=who), halves[-1])
        if not hit:
            continue
        k = (where, s.key, m, a["grouping"], a["what"])
        if k not in cache:
            d = tr.at(where)
            if a["what"] == "share":
                key = (m, s.to) if s.kind == "gap" else m
                cache[k] = tr.shares(d, a["grouping"], key, s.key).to_dict()
            else:
                cache[k] = tr.rates(d, a["grouping"], s.key, m).to_dict()
        x = cache[k].get(a["member"])
        n += 1
        if x is None or not near(hit.group(1), x):
            bad.append((text[:160], a, hit.group(1), x))
    return n, bad


def job(args):
    chunk, rate_rows = args
    st = settings.load(str(PACK), "view1")
    if rate_rows:
        st.rate_rows = rate_rows
    df = pd.read_parquet(VIEWS / st.file)
    t = Table(df, st.roles, st.groupings)
    fx, tr = Facts(t, st), Truth(st, df)
    c, bad = Counter(), []
    for names, part in chunk:
        topics = [s.key for s in st.subjects] if not names else []
        cache = {}
        for ln in fx.build(names, topics, part):
            c["lines"] += 1
            for f in ln.figures:
                c["figures"] += 1
                c["figure: " + f["what"]] += 1
                if not check_figure(tr, f, ln.subject, names, part):
                    bad.append(("figure", names, part, ln.text[:160], f))
            for text, shows in [(ln.text, ln.shows)] + [(d["text"], d["shows"]) for d in ln.details]:
                n, b = check_text(tr, text, shows, cache)
                c["shares and rates in the text"] += n
                bad += [("text", names, part, *x) for x in b]
    return c, bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rate-rows")
    ap.add_argument("--workers", type=int, default=8)
    a = ap.parse_args()
    st = settings.load(str(PACK), "view1")
    df = pd.read_parquet(VIEWS / st.file)
    jobs = [([], None)]
    for col in st.groupings:
        if not st.kinds[col].name:
            continue
        vs = [v for v in sorted(df[col].dropna().astype(str).unique()) if v not in st.not_recorded(col)]
        jobs += [([(col, v)], None) for v in vs]
        jobs += [([(col, x), (col, y)], None) for x, y in zip(vs, vs[1:])][:12]
        big = df["focus_area_name"].value_counts().index[:2]
        if col != "focus_area_name":
            jobs += [([(col, v)], ("focus_area_name", p)) for v in vs[:8] for p in big
                     if ((df[col].astype(str) == v) & (df["focus_area_name"] == p)).any()]
    chunks = [(jobs[i::a.workers * 3], a.rate_rows) for i in range(a.workers * 3)]
    c, bad = Counter(), []
    with ProcessPoolExecutor(a.workers) as ex:
        for x, b in ex.map(job, chunks):
            c += x
            bad += b
    print(len(jobs), "builds:", dict(c))
    print(len(bad), "wrong")
    print(Counter(b[0] for b in bad))
    for b in sorted(bad, key=lambda b: b[0])[:12]:
        print("  ", b)
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
