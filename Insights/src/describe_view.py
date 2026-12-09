"""Plain facts: the describe step (WP-D21 Step 3, design Part E).

Reads a cleaned view (clean_view.py) and a block of column roles
(``describe.yaml`` in the domain pack, loaded into ``DescribeConfig``) and
writes one sheet of plain facts for every name of every grouping column, plus
the whole table.

This is description, not mining: no "stands out" test decides whether a fact
exists, and a split into two groups is fine. A fact whose split also passes
one of the engine's existing pattern tests carries the names of those tests
(a "basic insight"); no new test is written here.

No column name, label or threshold is written in this file. Everything comes
from the settings.

Nine fact types, run on every name (design E3, brief 3.2):
  1 size         rows, main-measure totals, members present per ladder level
  2 share        share of the parent on every measure that adds up, with its
                 base; rank among siblings on the main measures
  3 make_up      per other grouping and main measure: top 3, smallest, count
                 of groups, the "not recorded" groups, the rest   [min_rows]
  4 members      one level down the name's own ladder: top and bottom [min_rows]
  5 over_time    each period, the largest, first against last
  6 stages       counts and main totals by stage, in the declared order
  7 gap          last money link minus each earlier link, by sign; and the
                 members that add most to it, per grouping
  8 blanks       each "not recorded" group: rows and shares
  9 mismatch     measures whose share of the parent is furthest from the
                 share of the count                                  [min_rows]

Run from the repository root:
  python Insights/src/describe_view.py --view view1 \
      --views-dir local_only/views_clean --out local_only/view1_plain_facts_d21.json
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import sys
import time
from collections import OrderedDict
from dataclasses import dataclass, field
from types import SimpleNamespace

import numpy as np
import pandas as pd
import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(HERE)
DEFAULT_PACK = os.path.join(BASE_DIR, "domain_pack_prdw")

WHOLE = "(whole table)"
FORMAT = 1
NO_SHARE_KINDS = {"gap", "average"}


# =============================================================================
# Settings
# =============================================================================

@dataclass
class DescribeConfig:
    count_measure: str
    main_measures: list
    groupings: list                       # the columns whose names get a sheet
    kinds: dict                           # measure -> count|money|people|gap|yes_no|average
    ladders: list = field(default_factory=list)
    time: str | None = None
    time_order: list | None = None        # periods in order; default: sorted
    stages: dict = field(default_factory=dict)   # column -> ordered stages
    money_chain: list = field(default_factory=list)
    stored_gaps: dict = field(default_factory=dict)  # earlier link -> stored gap column
    min_rows: int = 30
    row_noun: str = "rows"
    extremum_ratio: float = 0.67
    min_temporal_nonzero: int = 4
    min_temporal_nonzero_frac: float = 1 / 3
    # from the cleaning rules: "not recorded" groups
    not_recorded: dict = field(default_factory=dict)  # column -> [labels]
    families: list = field(default_factory=list)      # [{label, columns}]

    @property
    def measures(self) -> list:
        return list(self.kinds.keys())

    def adds_up(self, m: str) -> bool:
        return self.kinds.get(m) not in NO_SHARE_KINDS

    def is_average(self, m: str) -> bool:
        return self.kinds.get(m) == "average"


def config_from_settings(view_block: dict, groupings: list, cleaning_view: dict | None) -> DescribeConfig:
    nr, fams = {}, []
    if cleaning_view:
        for f in cleaning_view.get("families") or []:
            fams.append({"label": f["label"], "columns": list(f["columns"])})
            for c in f["columns"]:
                nr.setdefault(c, []).append(f["label"])
        for c, r in (cleaning_view.get("columns") or {}).items():
            if int(r.get("kind", 0)) == 3:
                nr.setdefault(c, []).append(r["label"])
    keys = set(DescribeConfig.__dataclass_fields__) - {"not_recorded", "families"}
    unknown = sorted(set(view_block) - keys)
    if unknown:
        raise ValueError(f"describe settings have keys this step does not know: {unknown}")
    kw = {k: v for k, v in view_block.items() if k in keys}
    kw["groupings"] = kw.get("groupings") or groupings
    return DescribeConfig(**kw, not_recorded=nr, families=fams)


# =============================================================================
# Small helpers
# =============================================================================

def _r(x, nd=6):
    """Rounded float, or None. Fixed rounding keeps two builds byte-identical."""
    if x is None:
        return None
    if isinstance(x, (np.integer,)):
        return int(x)
    try:
        xf = float(x)
    except (TypeError, ValueError):
        return x
    if math.isnan(xf) or math.isinf(xf):
        return None
    if xf == int(xf) and abs(xf) < 1e15:
        return int(xf)
    return round(xf, nd)


def _share(num, den):
    if num is None or den is None:
        return None
    try:
        if float(den) == 0 or math.isnan(float(den)) or math.isnan(float(num)):
            return None
    except TypeError:
        return None
    return float(num) / float(den)


def _fid(*parts) -> str:
    raw = json.dumps(parts, ensure_ascii=False, sort_keys=True, default=str)
    return hashlib.sha1(raw.encode("utf-8")).hexdigest()[:16]


class Measures:
    """Blank-aware aggregation: a group whose cells are all blank has no
    figure (None), never 0. Averages are means, every other kind a sum."""

    def __init__(self, cfg: DescribeConfig):
        self.cfg = cfg

    def agg(self, s: pd.Series):
        if self.cfg.is_average(s.name):
            return s.mean() if s.notna().any() else np.nan
        return s.sum(min_count=1)

    def total(self, df: pd.DataFrame, m: str):
        return self.agg(df[m])

    def split(self, df: pd.DataFrame, by: str, m: str) -> pd.Series:
        g = df.groupby(by, sort=True, observed=True)[m]
        out = g.mean() if self.cfg.is_average(m) else g.sum(min_count=1)
        return out


# =============================================================================
# Basic-insight tags: today's engine tests, unchanged
# =============================================================================

class Tagger:
    def __init__(self, cfg: DescribeConfig):
        sys.path.insert(0, HERE)
        import phase4a_engine as e4  # noqa: E402
        from phase2_engine import temporal_support_ok  # noqa: E402
        self.reg = e4.PATTERN_EVALUATORS
        self.cat = e4.CATEGORICAL_ONLY_TYPES
        self.tmp = e4.TEMPORAL_ONLY_TYPES
        self.call = e4.call_evaluator
        self.support_ok = temporal_support_ok
        self.conf = SimpleNamespace(extremum_ratio=cfg.extremum_ratio,
                                    min_temporal_nonzero=cfg.min_temporal_nonzero,
                                    min_temporal_nonzero_frac=cfg.min_temporal_nonzero_frac)

    def tags(self, dist: pd.Series, temporal: bool = False) -> list:
        dist = dist.dropna().astype(float)
        if len(dist) == 0:
            return []
        out = []
        for name in sorted(self.reg):
            if name in self.tmp and not temporal:
                continue
            if name in self.tmp and not self.support_ok(dist, self.conf):
                continue
            try:
                h = self.call(self.reg[name], dist, self.conf)
            except Exception:          # an evaluator refusing an odd series
                h = None
            if h is not None:
                vals = getattr(h, "values", None)
                out.append({"test": name,
                            "names": [str(v) for v in vals] if vals else []})
        return out


# =============================================================================
# The recipe
# =============================================================================

class Describer:
    def __init__(self, df: pd.DataFrame, cfg: DescribeConfig, tag: bool = True):
        self.df = df
        self.cfg = cfg
        self.M = Measures(cfg)
        self.tagger = Tagger(cfg) if tag else None
        missing = [c for c in self._used() if c not in df.columns]
        if missing:
            raise ValueError(f"describe settings name columns the view lacks: {missing}")
        self.parent_col = {}
        self.child_col = {}
        for lad in cfg.ladders:
            for i, c in enumerate(lad):
                if i > 0:
                    self.parent_col[c] = lad[i - 1]
                if i + 1 < len(lad):
                    self.child_col[c] = lad[i + 1]
        self.ancestors = {}
        for lad in cfg.ladders:
            for i, c in enumerate(lad):
                self.ancestors[c] = set(lad[:i])
        self.tops = [lad[0] for lad in cfg.ladders]
        if cfg.time:
            per = cfg.time_order or sorted(df[cfg.time].dropna().astype(str).unique())
            self.periods = list(per)
        self.nr_labels = {c: set(v) for c, v in cfg.not_recorded.items()}
        self.gaps = self._gap_defs()

    def _used(self):
        c = self.cfg
        cols = [c.count_measure] + list(c.main_measures) + list(c.groupings) + list(c.kinds)
        for lad in c.ladders:
            cols += lad
        cols += ([c.time] if c.time else []) + list(c.stages) + list(c.money_chain)
        return list(OrderedDict.fromkeys(x for x in cols if x))

    def _gap_defs(self):
        ch = self.cfg.money_chain
        if len(ch) < 2:
            return []
        last = ch[-1]
        return [{"key": f"{last} - {e}", "last": last, "earlier": e} for e in ch[:-1]]

    def _gap_series(self, df, g):
        ok = df[g["earlier"]].notna() & df[g["last"]].notna()
        return (df[g["last"]] - df[g["earlier"]]).where(ok)

    # -- the slices ---------------------------------------------------------
    def names(self):
        yield (None, None)
        for col in self.cfg.groupings:
            for v in sorted(self.df[col].dropna().astype(str).unique()):
                yield (col, v)

    def slice(self, col, v):
        if col is None:
            return self.df
        return self.df[self.df[col].astype(str) == v]

    def parent_of(self, col, v, S):
        """(parent column, parent value, parent frame). None for the whole."""
        if col is None:
            return None
        pc = self.parent_col.get(col)
        if pc:
            pv = S[pc].dropna().astype(str).unique()
            if len(pv) == 1:
                return (pc, pv[0], self.df[self.df[pc].astype(str) == pv[0]])
        return (None, WHOLE, self.df)

    # -- the sheet ----------------------------------------------------------
    def sheet(self, col, v) -> dict:
        S = self.slice(col, v)
        par = self.parent_of(col, v, S)
        facts = []
        big = len(S) >= self.cfg.min_rows
        facts.append(self.f_size(col, v, S, par))
        if par is not None:
            facts += self.f_share(col, v, S, par)
        if big:
            facts += self.f_make_up(col, v, S)
            facts += self.f_members(col, v, S)
        if self.cfg.time and col != self.cfg.time:
            facts += self.f_over_time(col, v, S)
        for sc in self.cfg.stages:
            if sc != col:
                facts.append(self.f_stages(col, v, S, sc))
        facts += self.f_gaps(col, v, S)
        facts += self.f_blanks(col, v, S)
        if big and par is not None:
            f = self.f_mismatch(col, v, S, par)
            if f:
                facts.append(f)
        return OrderedDict(
            name=OrderedDict(column=col, value=(v if col else WHOLE)),
            parent=(None if par is None else OrderedDict(column=par[0], value=par[1])),
            rows=int(len(S)), facts=facts)

    def _fact(self, col, v, ftype, split, measure, figures, base, tags=None, key=None):
        f = OrderedDict()
        f["id"] = _fid(col, v, ftype, split, measure, key)
        f["name"] = v if col else WHOLE
        f["slice"] = {col: v} if col else {}
        f["type"] = ftype
        f["split"] = split
        f["measure"] = measure
        f["figures"] = figures
        f["base"] = base
        if tags:
            f["tags"] = tags
        return f

    def _with_figure(self, df, m):
        return int(df[m].notna().sum())

    # 1 size
    def f_size(self, col, v, S, par):
        # the main measures, then every money-chain link not already among them
        size_measures = list(OrderedDict.fromkeys(
            list(self.cfg.main_measures) + list(self.cfg.money_chain)))
        tot = OrderedDict((m, _r(self.M.total(S, m))) for m in size_measures)
        members = OrderedDict()
        P = self.df if par is None else par[2]
        for lad in self.cfg.ladders:
            for lc in lad:
                if lc == col or lc in self.ancestors.get(col, set()):
                    continue
                members[lc] = OrderedDict(present=int(S[lc].nunique()),
                                          of=int(P[lc].nunique()),
                                          of_where=("whole table" if par is None or par[0] is None
                                                    else f"{par[0]} = {par[1]}"))
        fig = OrderedDict(rows=int(len(S)), totals=tot, members=members)
        if par is None:
            # The whole table has no parent, so no share facts carry its other
            # totals: they are stated here, each with its rows that have a figure.
            fig["other_totals"] = OrderedDict(
                (m, OrderedDict(value=_r(self.M.total(S, m)),
                                rows_with_figure=self._with_figure(S, m)))
                for m in self.cfg.measures if m not in tot)
        return self._fact(col, v, "size", None, None, fig, OrderedDict(rows=int(len(S))))

    # 2 share and standing
    def f_share(self, col, v, S, par):
        pc, pv, P = par
        out = []
        sib = None
        for m in self.cfg.measures:
            if not self.cfg.adds_up(m):
                continue
            num, den = self.M.total(S, m), self.M.total(P, m)
            fig = OrderedDict(value=_r(num), parent_value=_r(den),
                              share=_r(_share(num, den)),
                              parent=(f"{pc} = {pv}" if pc else WHOLE))
            if m in self.cfg.main_measures:
                sib = self.M.split(P, col, m).dropna()
                if v in sib.index:
                    ranks_hi = sib.rank(ascending=False, method="min")
                    ranks_lo = sib.rank(ascending=True, method="min")
                    fig["rank_high"] = int(ranks_hi[v])
                    fig["rank_low"] = int(ranks_lo[v])
                    fig["siblings"] = int(len(sib))
                    fig["tied_with"] = int((sib == sib[v]).sum() - 1)
            base = OrderedDict(rows=int(len(S)), rows_with_figure=self._with_figure(S, m),
                               parent_rows=int(len(P)),
                               parent_rows_with_figure=self._with_figure(P, m))
            out.append(self._fact(col, v, "share", None, m, fig, base))
        return out

    def _split_figures(self, S, by, m, total):
        sp = self.M.split(S, by, m)
        no_fig = [str(k) for k in sp.index[sp.isna()]]
        sp = sp.dropna()
        if len(sp) == 0:
            return None, sp
        order = sorted(sp.items(), key=lambda kv: (-kv[1], str(kv[0])))
        avg = self.cfg.is_average(m)

        def item(k, x):
            d = OrderedDict(group=str(k), value=_r(x))
            if not avg:
                d["share"] = _r(_share(x, total))
            d["rows"] = int((S[by].astype(str) == str(k)).sum())
            return d
        top = [item(k, x) for k, x in order[:3]]
        smallest = item(*order[-1]) if len(order) > 3 else None
        listed = {d["group"] for d in top} | ({smallest["group"]} if smallest else set())
        nr = [item(k, x) for k, x in order
              if str(k) in self.nr_labels.get(by, set()) and str(k) not in listed]
        listed |= {d["group"] for d in nr}
        fig = OrderedDict(total=_r(total), groups=int(len(sp)), top=top, smallest=smallest,
                          not_recorded=nr)
        if not avg:
            rest = sum(x for k, x in order if str(k) not in listed)
            fig["rest"] = _r(rest)
        if no_fig:
            fig["groups_with_no_figure"] = no_fig
        return fig, sp

    # 3 make-up
    def f_make_up(self, col, v, S):
        out = []
        for by in self.cfg.groupings:
            if by == col or by in self.ancestors.get(col, set()):
                continue
            for m in self.cfg.main_measures:
                total = self.M.total(S, m)
                fig, sp = self._split_figures(S, by, m, total)
                if fig is None:
                    continue
                tags = self.tagger.tags(sp, temporal=False) if self.tagger else None
                base = OrderedDict(rows=int(len(S)), rows_with_figure=self._with_figure(S, m))
                out.append(self._fact(col, v, "make_up", by, m, fig, base, tags))
        return out

    # 4 largest and smallest member, one level down the name's own ladder
    def f_members(self, col, v, S):
        kids = [self.child_col[col]] if col in self.child_col else (
            self.tops if col is None else [])
        out = []
        for kc in kids:
            for m in self.cfg.main_measures:
                total = self.M.total(S, m)
                sp = self.M.split(S, kc, m).dropna()
                if len(sp) == 0:
                    continue
                order = sorted(sp.items(), key=lambda kv: (-kv[1], str(kv[0])))
                avg = self.cfg.is_average(m)

                def item(k, x):
                    d = OrderedDict(member=str(k), value=_r(x))
                    if not avg:
                        d["share"] = _r(_share(x, total))
                    return d
                fig = OrderedDict(members=int(len(sp)), top=item(*order[0]),
                                  bottom=item(*order[-1]), total=_r(total))
                tags = self.tagger.tags(sp) if self.tagger else None
                base = OrderedDict(rows=int(len(S)), rows_with_figure=self._with_figure(S, m))
                out.append(self._fact(col, v, "members", kc, m, fig, base, tags))
        return out

    # 5 over time
    def f_over_time(self, col, v, S):
        out = []
        t = self.cfg.time
        for m in self.cfg.main_measures:
            sp = self.M.split(S, t, m)
            series = OrderedDict()
            for p in self.periods:
                x = sp.get(p, np.nan) if p in sp.index else np.nan
                # a period with no rows is a real zero for a sum
                if (p not in sp.index) and not self.cfg.is_average(m):
                    x = 0.0
                series[p] = x
            vals = pd.Series(series, dtype=float)
            have = vals.dropna()
            if len(have) == 0:
                continue
            top_p = max(have.index, key=lambda p: (have[p], -self.periods.index(p)))
            first, last = self.periods[0], self.periods[-1]
            fv, lv = series[first], series[last]
            fig = OrderedDict(
                periods=OrderedDict((p, _r(x)) for p, x in series.items()),
                periods_with_rows=int(S[t].nunique()),
                largest=OrderedDict(period=top_p, value=_r(have[top_p])),
                first=OrderedDict(period=first, value=_r(fv)),
                last=OrderedDict(period=last, value=_r(lv)),
                change=_r(None if (pd.isna(fv) or pd.isna(lv)) else lv - fv),
            )
            tags = self.tagger.tags(have, temporal=True) if self.tagger else None
            base = OrderedDict(rows=int(len(S)), rows_with_figure=self._with_figure(S, m))
            out.append(self._fact(col, v, "over_time", t, m, fig, base, tags))
        return out

    # 6 stages
    def f_stages(self, col, v, S, sc):
        order = list(self.cfg.stages[sc])
        present = [str(x) for x in S[sc].dropna().astype(str).unique()]
        extra_nr = sorted(x for x in present if x not in order and x in self.nr_labels.get(sc, set()))
        extra = sorted(x for x in present if x not in order and x not in extra_nr)
        stages = OrderedDict()
        for st in order + extra + extra_nr:
            rows = S[S[sc].astype(str) == st]
            d = OrderedDict(rows=int(len(rows)))
            for m in self.cfg.main_measures:
                x = self.M.total(rows, m)
                d[m] = _r(0.0 if (len(rows) == 0 and not self.cfg.is_average(m)) else x)
            d["not_recorded"] = st in extra_nr
            d["declared"] = st in order
            stages[st] = d
        dist = pd.Series({k: d["rows"] for k, d in stages.items()}, dtype=float)
        tags = self.tagger.tags(dist) if self.tagger else None
        return self._fact(col, v, "stages", sc, self.cfg.count_measure,
                          OrderedDict(stages=stages), OrderedDict(rows=int(len(S))), tags)

    # 7 gaps
    def f_gaps(self, col, v, S):
        out = []
        for g in self.gaps:
            gs = self._gap_series(S, g)
            used = int(gs.notna().sum())
            tot = gs.sum(min_count=1)
            fig = OrderedDict(
                last=g["last"], earlier=g["earlier"],
                direction=("none" if pd.isna(tot) or tot == 0 else ("below" if tot < 0 else "above")),
                size=_r(None if pd.isna(tot) else abs(tot)),
                below_total=_r(-gs[gs < 0].sum()), above_total=_r(gs[gs > 0].sum()),
                rows_below=int((gs < 0).sum()), rows_above=int((gs > 0).sum()))
            stored = self.cfg.stored_gaps.get(g["earlier"])
            if stored:
                fig["stored_column"] = stored
                fig["stored_total"] = _r(S[stored].sum(min_count=1))
            out.append(self._fact(col, v, "gap", None, g["key"], fig,
                                  OrderedDict(rows=int(len(S)), rows_used=used)))
            if used == 0:
                continue
            for by in self.cfg.groupings:
                if by == col or by in self.ancestors.get(col, set()):
                    continue
                frame = pd.DataFrame({"k": S[by].astype(str), "g": gs})
                sp = frame.groupby("k", sort=True)["g"].sum(min_count=1).dropna()
                if len(sp) < 2:
                    continue
                below = sorted(((k, x) for k, x in sp.items() if x < 0), key=lambda kv: (kv[1], kv[0]))[:3]
                above = sorted(((k, x) for k, x in sp.items() if x > 0), key=lambda kv: (-kv[1], kv[0]))[:3]
                fig2 = OrderedDict(
                    direction_of_total=fig["direction"], size_of_total=fig["size"],
                    adds_most_below=[OrderedDict(group=k, direction="below", size=_r(-x),
                                                 share_of_below=_r(_share(-x, -gs[gs < 0].sum())))
                                     for k, x in below],
                    adds_most_above=[OrderedDict(group=k, direction="above", size=_r(x),
                                                 share_of_above=_r(_share(x, gs[gs > 0].sum())))
                                     for k, x in above],
                    groups=int(len(sp)))
                tags = self.tagger.tags(sp) if self.tagger else None
                out.append(self._fact(col, v, "gap_members", by, g["key"], fig2,
                                      OrderedDict(rows=int(len(S)), rows_used=used), tags))
        return out

    # 8 blanks
    def f_blanks(self, col, v, S):
        out = []
        done = set()
        fam_of = {c: f for f in self.cfg.families for c in f["columns"]}
        for c, labels in self.cfg.not_recorded.items():
            if c not in S.columns:
                continue
            for lab in sorted(labels):
                f = fam_of.get(c)
                key = (f["label"] if f and lab == f["label"] else f"{c}:{lab}")
                if key in done:
                    continue
                done.add(key)
                cols = f["columns"] if f and lab == f["label"] else [c]
                if col in cols:
                    continue
                hit = S[c].astype(str) == lab
                rows = S[hit]
                fig = OrderedDict(label=lab, columns=cols, rows=int(len(rows)),
                                  share_of_rows=_r(_share(len(rows), len(S))))
                ms = OrderedDict()
                for m in self.cfg.main_measures:
                    if self.cfg.is_average(m):
                        continue
                    x, t = self.M.total(rows, m), self.M.total(S, m)
                    ms[m] = OrderedDict(value=_r(0.0 if len(rows) == 0 else x), of=_r(t),
                                        share=_r(_share(x, t)))
                fig["measures"] = ms
                gp = OrderedDict()
                for g in self.gaps:
                    gs = self._gap_series(S, g)
                    x, t = gs[hit].sum(), gs.sum()
                    gp[g["key"]] = OrderedDict(
                        value=_r(x), of=_r(t),
                        direction=("none" if t == 0 else ("below" if t < 0 else "above")),
                        share=_r(_share(x, t)))
                fig["gaps"] = gp
                out.append(self._fact(col, v, "blanks", c, None, fig,
                                      OrderedDict(rows=int(len(S))), key=lab))
        return out

    # 9 mismatch
    def f_mismatch(self, col, v, S, par):
        pc, pv, P = par
        cm = self.cfg.count_measure
        cshare = _share(self.M.total(S, cm), self.M.total(P, cm))
        if cshare is None:
            return None
        rows = []
        for m in self.cfg.measures:
            if m == cm or not self.cfg.adds_up(m):
                continue
            s = _share(self.M.total(S, m), self.M.total(P, m))
            if s is None:
                continue
            rows.append((abs(s - cshare), m, s))
        if not rows:
            return None
        rows.sort(key=lambda r: (-r[0], r[1]))
        top = [OrderedDict(measure=m, share=_r(s), count_share=_r(cshare),
                           difference=_r(s - cshare),
                           rows_with_figure=self._with_figure(S, m),
                           parent_rows_with_figure=self._with_figure(P, m))
               for _, m, s in rows[:3]]
        return self._fact(col, v, "mismatch", None, None,
                          OrderedDict(parent=(f"{pc} = {pv}" if pc else WHOLE),
                                      count_measure=cm, count_share=_r(cshare), furthest=top),
                          OrderedDict(rows=int(len(S)), parent_rows=int(len(P))))

    # -- everything -----------------------------------------------------------
    def build(self) -> dict:
        sheets = [self.sheet(c, v) for c, v in self.names()]
        return OrderedDict(format=FORMAT, rows=int(len(self.df)),
                           names=len(sheets), facts=sum(len(s["facts"]) for s in sheets),
                           settings=OrderedDict(
                               count_measure=self.cfg.count_measure,
                               main_measures=self.cfg.main_measures,
                               ladders=self.cfg.ladders, time=self.cfg.time,
                               stages=self.cfg.stages, money_chain=self.cfg.money_chain,
                               min_rows=self.cfg.min_rows),
                           sheets=sheets)


def dumps(doc: dict) -> bytes:
    return (json.dumps(doc, ensure_ascii=False, separators=(",", ":"), allow_nan=False)
            + "\n").encode("utf-8")


def load_config(pack: str, view: str) -> tuple:
    d = yaml.safe_load(open(os.path.join(pack, "describe.yaml"), encoding="utf-8"))
    block = dict(d["views"][view])
    cleaning = yaml.safe_load(open(os.path.join(pack, "cleaning.yaml"), encoding="utf-8"))
    cview = (cleaning.get("views") or {}).get(view)
    groupings = block.pop("groupings", None)
    eng = block.pop("groupings_from_engine", None)
    if not groupings and eng:
        sys.path.insert(0, HERE)
        import phase4a_engine as e4  # noqa: E402
        cfg = getattr(e4, eng)
        groupings = list(OrderedDict.fromkeys(list(cfg.dimensions)))
    file = block.pop("file")
    return config_from_settings(block, groupings, cview), file


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--view", default="view1")
    ap.add_argument("--pack", default=DEFAULT_PACK)
    ap.add_argument("--views-dir", required=True,
                    help="the folder clean_view.py wrote (the cleaned views)")
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    cfg, file = load_config(a.pack, a.view)
    df = pd.read_parquet(os.path.join(a.views_dir, file))
    t0 = time.time()
    doc = Describer(df, cfg).build()
    raw = dumps(doc)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    with open(a.out, "wb") as fh:
        fh.write(raw)
    per = sorted(len(s["facts"]) for s in doc["sheets"])
    print(f"{a.view}: {doc['names']} sheets, {doc['facts']:,} facts, "
          f"{len(raw) / 1e6:.1f} MB, {time.time() - t0:.1f} s; facts per name: "
          f"middle {per[len(per) // 2]}, largest {per[-1]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
