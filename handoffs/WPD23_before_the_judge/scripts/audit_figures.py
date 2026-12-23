"""WP-D23: is every figure on the lists right, narrowed facts included?

Builds on WP-D22's audit, which works each figure out again with plain pandas
and shares no arithmetic with the picker. Here the facts come from the lists a
question really gets: each name alone, two side by side, and two or three kinds
together ("sanitation in Cuttack"). Six checks:

1. the figures attached to each line;
2. each of those figures, worked out again, is what the line prints;
3. every share and rate printed beside a member, in lines and attached details;
4. a share or rate in a narrowed fact says what it is a share of;
5. every amount and share in the split attached to an insight;
6. where an insight says "in this name, X instead", X is the largest there
   (groups that stand for "not recorded" left out, unless X is one).

    python handoffs/WPD23_before_the_judge/scripts/audit_figures.py
"""
import argparse
import importlib.util
import itertools
import re
import sys
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
spec = importlib.util.spec_from_file_location(
    "audit22", ROOT / "handoffs/WPD22_small_model_picker/scripts/audit_figures.py")
a22 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(a22)
from DiscoverChat.picker import settings, words as w  # noqa: E402
from DiscoverChat.picker.flow import Picker  # noqa: E402
from DiscoverChat.picker.patterns import Patterns  # noqa: E402
from DiscoverChat.picker.table import Table  # noqa: E402

PACK, VIEWS = a22.PACK, a22.VIEWS
ZERO = re.compile(r"(?<![\d.,])(?:0|no)\b(?![.,]?\d|%)")     # "no activities", "0 of 27", "0."
STORE = ROOT / "local_only/patterns_d22.json.gz"


class Truth(a22.Truth):
    def _rows(self, where):
        d = self.df
        for c, v in where:
            d = d[d[c].isin([str(x) for x in v])] if isinstance(v, tuple) else d[d[c] == str(v)]
        return d

    def at(self, where):
        return self.rows(tuple((c, tuple(v) if isinstance(v, (list, tuple)) else v) for c, v in where))


def value(tr, f, subject):
    """The figure, worked out again; for a rank, (from top, from bottom, of)."""
    d, frame = tr.at(f["where"]), tr.at(f["where"][1:])     # the frame: all but the name itself
    m = tuple(f["measure"]) if isinstance(f.get("measure"), list) else f.get("measure")
    k = f["what"]
    if k == "total":
        return tr.total(d, m)
    if k == "rows":
        return len(d)
    if k == "rate":
        return tr.rate(d, f["subject"], m)
    if k == "share":
        assert [list(x) for x in f["of"]] == [list(x) for x in f["where"][1:]], "share of what?"
        return tr.total(d, m) / tr.total(frame, m)
    if k == "net_share":
        c, v = f["part"]
        x = tr.values(d, m).astype(float)
        return x[d[c] == v].sum() / x.sum()
    if k == "part":
        c, v = f["part"]
        if f.get("count"):
            against = (frame[c] == v).sum() / frame[c].notna().sum()
            if not a22.close(against, f["against"]):
                return None
            return (d[c] == v).sum() / d[c].notna().sum()
        return float(tr.shares(d, c, m, subject).get(v, 0.0))
    if k == "rank":
        col, v = f["where"][0]
        key = (str(f["where"][1:]), col, f["by"], f.get("subject"), m, str(f.get("label")))
        if key not in tr.peers:
            g = frame.groupby(frame[col])
            if f["by"] == "rate":
                s = tr.rates(frame, col, f["subject"], m)
            elif f["by"] == "amount":
                s = pd.Series({u: tr.total(x, m) for u, x in g}, dtype=float)
            else:
                c, lab = f["label"]
                s = pd.Series({u: (x[c] == lab).mean() for u, x in g}, dtype=float)
            tr.peers[key] = s
        return tr.rank(tr.peers[key], v, col)
    raise ValueError(k)


def printed(tr, f, x, subject) -> list:
    """How the line may print the figure (any one of these)."""
    st, k, m = tr.st, f["what"], f.get("measure")
    s = tr.subj[subject]
    if k == "rows" and any(c in st.roles.stages for c, _ in f["where"]):
        of = len(tr.at([x for x in f["where"] if x[0] not in st.roles.stages]))
        return [f" {w.number(x)} ", f"({w.pct(x / of)})"]            # "most are approved (88%)"
    if k == "total" and s.kind == "yes_no" and st.roles.kinds.get(m) == "yes_no":
        num, den = tr.num_den(tr.at(f["where"]), subject, m)            # "116 of 154 ongoing works"
        if not len(den):
            return [f": {w.number(x)},"]
        return [f"{w.number(int(round(num.sum())))} of {w.number(int(den.sum()))} "]
    if k == "rank":
        hi, lo, of = x
        return [f" of {of} "] if hi != 1 and lo != 1 else [f"the {t} of {of} " for t in
                                                         ("highest", "lowest", "largest", "smallest")]
    if k in ("rate", "share", "net_share", "part"):
        return [w.pct(x)]
    if k == "rows":
        return [w.number(x), "no "]
    money = isinstance(m, tuple) or st.roles.kinds.get(m) in ("money", "gap")
    out = [w.money(abs(x), st.money) if money else w.number(x)]
    return out + (["no gap"] if isinstance(m, tuple) else [])


def check_text(tr, text, shows, cache):
    """As WP-D22's, with any number of narrowing names."""
    n, bad, st = 0, [], tr.st
    halves = re.split(r"(?:; |\. )(?=[^.;]*: lowest )", text, maxsplit=1)
    for a in shows:
        if a.get("what") not in ("share", "rate") or "member" not in a or "pattern" in a:
            continue
        where = [x for x in ([a["name"]] if a["name"] else []) + a.get("part", [])]
        s = tr.subj[a["subject"]]
        m = a.get("measure") or s.measures[0]
        who = r"(?<![\w])" + re.escape(st.say(a["grouping"], a["member"]))
        if a["what"] == "share":
            hit = re.search(a22.SHARE.format(who=who), halves[0]) or re.search(a22.RATE.format(who=who), halves[0])
        else:
            hit = re.search(a22.RATE.format(who=who), halves[-1])
        if not hit:
            continue
        k = (str(where), s.key, m, a["grouping"], a["what"])
        if k not in cache:
            d = tr.at(where)
            cache[k] = (tr.shares(d, a["grouping"], (m, s.to) if s.kind == "gap" else m, s.key)
                        if a["what"] == "share" else tr.rates(d, a["grouping"], s.key, m)).to_dict()
        x = cache[k].get(a["member"])
        n += 1
        if x is None or not a22.near(hit.group(1), x):
            bad.append((text[:160], a, hit.group(1), x))
    return n, bad



def check_split(tr, d, cache):
    """An insight's split, worked out again: (figures read, expected text or None)."""
    st, sp = tr.st, d["split"]
    k = str(sp)
    if k not in cache:
        g = tr.at([(c, v) for c, v in sp["where"]])
        x = g[sp["measure"]].astype(float).groupby(g[sp["by"]].astype(str)).sum(min_count=1).dropna()
        x = x[x != 0].sort_values(ascending=False, kind="stable")
        money = st.roles.kinds[sp["measure"]] in ("money", "gap")
        cache[k] = x, {f"{st.say(sp['by'], v)} {w.money(a, st.money) if money else w.number(a)} "
                       f"({w.pct(a / x.sum())})" for v, a in x.items()}
    x, parts = cache[k]
    said = d["text"].split(": ", 1)[1][:-1]
    left, n = said, 0
    for part in sorted(parts, key=len, reverse=True):
        if part in left:
            left, n = left.replace(part, "", 1), n + 1
    return 2 * n, x, not left.strip(", ")


def check_insight(tr, p, ln, cache):
    """The figures of an insight's splits, and whether the named group leads."""
    n, led, bad = 0, 0, []
    splits = [d for d in ln.details if d.get("split")]
    for d in splits:
        k, x, ok = check_split(tr, d, cache)
        n += k
        if not ok:
            bad.append((ln.text[:200], d["text"][:300], x.head(8).to_dict()))
    show = ln.shows[0]
    said = show["instead"]                    # "in Easton, surgery instead"
    if splits and len(said) == 1 and " is largest" in ln.text \
            and splits[0]["split"]["where"][:1] == [show["name"]]:
        sp = splits[0]["split"]
        blank = set(tr.st.not_recorded(sp["by"])) - set(said)
        x = cache[str(sp)][0].drop(list(blank), errors="ignore")
        led = 1
        if x[said[0]] < x.max() if said[0] in x else True:
            bad.append((ln.text[:200], splits[0]["text"][:300], "does not lead"))
    return n, led, bad


def job(chunk):
    st = settings.load(str(PACK), "view1")
    df = pd.read_parquet(VIEWS / st.file)
    p, tr = Picker(Table(df, st.roles, st.groupings), st, None), Truth(st, df)
    p.patterns, splits = Patterns.load(STORE, st, p.t), {}
    c, bad = Counter(), []
    for names, topics in chunk:
        r = p.run("x", None, dict(names=names, topics=topics or [p.topics.general]))
        c["questions"] += 1
        cache = {}
        for ln in r.lines:
            if ln.heading == "Insights":
                n, led, b = check_insight(tr, p, ln, splits)
                c["insight lines"] += 1
                c["amounts and shares attached to insights"] += n
                c["insights whose leading group was checked"] += led
                bad += [("insight", names, *x) for x in b]
                continue
            c["fact lines"] += 1
            narrowed = any(s.get("part") for s in ln.shows)
            c["lines about several names together"] += narrowed
            for f in ln.figures:
                c["figures"] += 1
                x = value(tr, f, ln.subject)
                want = (f["high"], f["low"], f["of"]) if f["what"] == "rank" else f["value"]
                if x is None or (x != want if f["what"] in ("rank", "rows") else not a22.close(x, want)):
                    bad.append(("figure", names, ln.text[:200], f, x))
                elif x == 0 and f["what"] in ("rows", "total") and ZERO.search(ln.text):
                    c["of them zero, and written as none"] += 1
                elif not any(t in ln.text for t in printed(tr, f, x, ln.subject)):
                    bad.append(("not printed", names, ln.text[:200], f, x))
            if narrowed:                      # what a share is a share of
                frame = next(s["part"] for s in ln.shows if s.get("part"))
                said = st.say_frame([tuple(x) for x in frame]), st.say_frame([tuple(x) for x in frame], True)
                for text in [ln.text, *(d["text"] for d in ln.details)]:
                    for m in re.finditer(r"%(?: of the total)? (?:for|across) ", text):
                        c["share or rate that says of what"] += 1
                        if not text[m.end():].startswith(said):
                            bad.append(("of what", names, text[max(0, m.start() - 40):m.end() + 60], said, None))
            for text, shows in [(ln.text, ln.shows)] + [(d["text"], d["shows"]) for d in ln.details]:
                n, b = check_text(tr, text, shows, cache)
                c["shares and rates in the text"] += n
                bad += [("text", names, *x) for x in b]
    return c, bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--every", type=int, default=1, help="only every n-th question, for a quick look")
    a = ap.parse_args()
    st = settings.load(str(PACK), "view1")
    df = pd.read_parquet(VIEWS / st.file)
    vals = {c: [v for v in df[c].dropna().astype(str).value_counts().index if v not in st.not_recorded(c)]
            for c in st.match_order}
    n_topics = len(st.topics)
    one = [((c, v),) for c in vals for v in vals[c]]
    jobs = [(list(x), None) for x in one]                                 # each name alone
    jobs += [([], [t]) for t in range(1, n_topics + 1)]                      # no name, each topic
    jobs += [([x], [t]) for c in vals if c not in st.place_columns for x in [(c, vals[c][0])]
             for t in range(1, n_topics + 1)]                                # taking turns, each topic
    jobs += [([(c, x), (c, y)], None) for c in vals for x, y in list(zip(vals[c], vals[c][1:]))[:8]]
    places, others = [c for c in vals if c in st.place_columns], [c for c in vals if c not in st.place_columns]
    for pc, oc in itertools.product(places, others):                      # two kinds together
        jobs += [([(pc, x), (oc, y)], None) for x in vals[pc] for y in vals[oc][:8]]
    for oc, od in itertools.combinations(others, 2):                      # and with no place
        jobs += [([(oc, x), (od, y)], None) for x in vals[oc][:4] for y in vals[od][:4]]
    top = places[0] if len(places) == 1 else places[-1]
    for x, (oc, od) in itertools.product(vals[top], [(others[0], "fiscal_year"), ("tied_untied", "fiscal_year")]):
        jobs += [([(top, x), (oc, y), (od, z)], None) for y in vals[oc][:3] for z in vals[od][:3]]
    for x, y in zip(vals[top], vals[top][1:]):                            # two places, narrowed
        jobs += [([(top, x), (top, y), (others[0], z)], None) for z in vals[others[0]][:4]]
        jobs += [([(top, x), (others[0], y1), (others[0], y2)], None)
                 for y1, y2 in zip(vals[others[0]][:4], vals[others[0]][1:5])]
        jobs += [([(top, x), (top, y), *[(others[0], z) for z in vals[others[0]][:2]]], None)]
    k = yaml.safe_load(open(PACK / "picker_keys.yaml", encoding="utf-8"))   # the questions themselves
    pos = {t.key: i for i, t in enumerate(st.topics, 1)}
    jobs += [([tuple(n) for n in q["names"]], [pos[t] for t in q["topics"]]) for q in k["questions"]]
    jobs += [([tuple(n) for n in q["names"][0]], [pos[t]]) for q in k["reading"] if not q.get("decline")
             for t in q["topics"]]
    jobs, parts = jobs[::a.every], a.workers * 4
    c, bad = Counter(), []
    with ProcessPoolExecutor(a.workers) as ex:
        for x, b in ex.map(job, [jobs[i::parts] for i in range(parts)]):
            c += x
            bad += b
    for key, n in c.items():
        print(f"{n:>9,}  {key}")
    print(len(bad), "wrong", dict(Counter(b[0] for b in bad)))
    for kind in dict.fromkeys(b[0] for b in bad):
        for b in [b for b in bad if b[0] == kind][:5]:
            print("  ", b)
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
