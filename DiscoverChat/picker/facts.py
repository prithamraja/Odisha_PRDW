"""Part 1: merged plain facts. One line per subject for each name.

A line has up to three pieces: the total and what it is out of; how it compares
(rank among its peers, and the figure for the whole table); the part that
stands out for its size. Every other split stays attached as detail.

Worked straight from the cleaned table, so the same code serves a named name,
the whole table, two names side by side, and an opened part.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np

from . import words as w
from .settings import Settings, Subject
from .table import Table, near_same


@dataclass
class Line:
    text: str
    subject: str
    main: bool = True                 # the subject's main line
    measure: str | None = None        # which of the subject's measures, if it has several lines
    heading: str = "Facts"
    group: str = ""                   # who the line is about, for its heading
    measures: list = field(default_factory=list)
    shows: list = field(default_factory=list)      # addresses visible in the text
    details: list = field(default_factory=list)    # {text, shows}
    pieces: list = field(default_factory=list)     # a split's line: {text, shows}, a sentence for each thing it shows
    figures: list = field(default_factory=list)    # for the check against the table
    parts: list = field(default_factory=list)      # (column, value) named on the line
    opens: bool = False               # said before a group's facts: few rows, or few at a stage
    order: float = 0.0
    score: float = 0.0
    id: str = ""
    about: frozenset = frozenset()    # every name the line is about; empty: the whole table
    judge_text: str = ""              # what the judge reads, where it is not the writer's text


@dataclass
class Scope:
    """One name inside a frame. The frame is the whole table, or what the
    narrowing names leave of it: with "heart care" narrowing a town, every row
    about heart care. Peers are the other members of the name's own column in the frame."""
    name: tuple | None                # (column, value) or None for the frame
    narrow: tuple                     # ((column, value or values), …), or empty
    mask: np.ndarray
    frame: np.ndarray


class Facts:
    def __init__(self, table: Table, st: Settings):
        self.t, self.st, self.c = table, st, st.counts
        self.anc, self.up = {}, {}
        for lad in st.roles.ladders:
            for i, col in enumerate(lad):
                self.anc[col] = set(lad[:i])
                if i:
                    self.up[col] = lad[i - 1]
        self._rate = {}
        # Groupings that only describe the bottom step of a ladder: every member
        # of that step has one value ("large towns"). For a name on that ladder
        # they say which members it has, not where its rows sit.
        self.describes = {}
        for lad in st.roles.ladders:
            b = table.codes[lad[-1]]
            d = set(lad)
            for g in st.groupings:
                if g not in d and len(set(zip(b.tolist(), table.codes[g].tolist()))) \
                        == len(set(b.tolist())):
                    d.add(g)
            for c in lad:
                self.describes[c] = d

    # ------------------------------------------------------------- scopes
    def scope(self, name=None, narrow=()) -> Scope:
        frame = self.t.where(narrow)
        mask = frame & self.t.where([name]) if name else frame
        return Scope(name, tuple(narrow), mask, frame)

    def frame_of(self, sc: Scope) -> Scope:
        return Scope(None, sc.narrow, sc.frame, sc.frame)

    def whole(self, sc: Scope, short=False) -> str:
        """What a share is a share of: the whole table, or one subject in it."""
        return self.st.say_frame(sc.narrow, short)

    def across(self, sc: Scope) -> str:
        return f"{'for' if sc.narrow else 'across'} {self.whole(sc, short=True)}"

    def _where(self, sc: Scope, *extra):
        return [list(x) for x in (sc.name, *sc.narrow, *extra) if x]

    def _addr(self, sc: Scope, subject, measure=None, grouping=None, member=None, stage=None,
              what=None):
        a = dict(name=(list(sc.name) if sc.name else None), subject=subject)
        if sc.narrow:
            a["part"] = [list(x) for x in sc.narrow]
        for k, v in (("measure", measure), ("grouping", grouping), ("member", member),
                     ("stage", stage), ("what", what)):
            if v is not None:
                a[k] = v
        return a

    # ------------------------------------------------------------- measures
    def main_gap(self) -> Subject | None:
        return next((s for s in self.st.subjects if s.kind == "gap"), None)

    def amount_key(self, s: Subject, m=None):
        """What a subject adds up: a column, or a gap (earlier, later)."""
        if s.kind == "gap":
            return (s.measures[0], s.to)
        return m or (s.measures[0] if s.measures else self.t.count)

    def rate_arrays(self, s: Subject, m):
        """(numerator, denominator) per row, or None when there is no rate."""
        key = (s.key, m)
        if key not in self._rate:
            r = None
            if s.kind in ("gap", "link"):
                den, num = self.t.arr(s.measures[0]), self.t.arr(s.to)
                if self.st.rate_rows == "matched":
                    ok = ~np.isnan(den) & ~np.isnan(num)
                    den, num = np.where(ok, den, np.nan), np.where(ok, num, np.nan)
                r = (num, den)
            elif s.kind == "yes_no" and self.st.roles.kinds.get(m) == "yes_no":
                a = self.t.arr(m)
                ok = ~np.isnan(a)
                if s.rate_where:
                    ok &= self.t.where(list(s.rate_where.items()))
                r = (np.where(ok, a, np.nan), np.where(ok, 1.0, np.nan))
            self._rate[key] = r
        return self._rate[key]

    def rate(self, s, m, mask):
        r = self.rate_arrays(s, m)
        if r is None:
            return None
        num, den = r[0][mask], r[1][mask]
        if np.all(np.isnan(den)) or np.nansum(den) == 0:
            return None
        return float(np.nansum(num) / np.nansum(den))

    def rate_split(self, s, m, mask, col) -> dict:
        """value -> (rate, denominator), only where there is a denominator."""
        r = self.rate_arrays(s, m)
        if r is None:
            return {}
        c = self.t.codes[col][mask]
        ok = c >= 0
        c = c[ok]
        k = len(self.t.values[col])
        num = np.bincount(c, weights=np.nan_to_num(r[0][mask][ok]), minlength=k)
        den = np.bincount(c, weights=np.nan_to_num(r[1][mask][ok]), minlength=k)
        return {self.t.values[col][i]: (float(num[i] / den[i]), float(den[i]))
                for i in range(k) if den[i] > 0}

    # ------------------------------------------------------------- peers
    def peer_mask(self, sc: Scope):
        if sc.name and self.st.peers == "same_parent" and sc.name[0] in self.up:
            pc = self.up[sc.name[0]]
            vals = np.unique(self.t.codes[pc][sc.mask])
            return sc.frame & np.isin(self.t.codes[pc], vals)
        return sc.frame

    def rank(self, sc: Scope, values: dict, top="highest", bottom="lowest"):
        """values: member -> number. Returns (text, figure) or (None, None)."""
        if not sc.name:
            return None, None
        col, v = sc.name
        nr = self.st.not_recorded(col)
        vals = {k: x for k, x in values.items() if x is not None and k not in nr}
        if v not in vals or len(vals) < 2:
            return None, None
        x = vals[v]
        hi = 1 + sum(1 for y in vals.values() if y > x + 1e-9)
        lo = 1 + sum(1 for y in vals.values() if y < x - 1e-9)
        ties = len(vals) - (hi - 1) - (lo - 1)
        if ties * 2 >= len(vals):                  # level with half of them: no news
            return None, None
        return (("joint " if ties > 1 else "")
                + w.rank(hi, lo, len(vals), self.st.kind_many(col), top, bottom),
                dict(what="rank", high=hi, low=lo, of=len(vals)))

    # ------------------------------------------------------------- parts
    def _splits(self, sc: Scope):
        """The groupings a name can be split by: not its own, nor its parents,
        nor those of a name that narrows it."""
        own = [c for c, _ in (sc.name, *sc.narrow) if c] if sc.name else [c for c, _ in sc.narrow]
        skip = set(own).union(*[self.anc.get(c, set()) for c in own])
        return [g for g in self.st.groupings if g not in skip]

    def parts_of(self, sc: Scope, s: Subject, m, col) -> list:
        """Each member's share of the amount and of the rows with a figure.
        Shares are of the members that go the same way as the total, so they
        stay between 0 and 1 when a few members go the other way."""
        ra = self.rate_arrays(s, m) if s.kind == "yes_no" else None
        if ra is not None:
            # read against the rows the question can apply to, not every row
            sp = {k: (r * d, 0, int(d)) for k, (r, d)
                  in self.rate_split(s, m, sc.mask, col).items()}
        else:
            sp = self.t.split(sc.mask, col, m)
        vals = {k: a for k, (a, _, nf) in sp.items() if a is not None}
        if not vals or self.t.is_average(m):
            return []
        tot = sum(vals.values())
        sign = -1 if tot < 0 else 1
        base = sum(sign * a for a in vals.values() if sign * a > 0)
        rows = sum(sp[k][2] for k in vals)
        if base <= 0 or rows == 0:
            return []
        out = [dict(col=col, member=k, amount=a,
                    share=max(sign * a, 0) / base, rows=sp[k][2],
                    row_share=sp[k][2] / rows, rate=ra is not None,
                    some=rows < int(sc.mask.sum()))
               for k, a in vals.items()]
        out.sort(key=lambda d: (-d["share"], -d["rows"], d["member"]))
        return out

    def standout(self, sc: Scope, s: Subject, m, used: list):
        """The part whose share of the amount is furthest above its share of
        the rows. For the count: its share here against its share in the
        frame. ``used``: row masks already told on another line."""
        c, count = self.c, s.kind == "count"
        base_m = m[0] if isinstance(m, tuple) else m
        n_here = int(sc.mask.sum())
        cands = []
        for col in self._splits(sc):
            # a subject's own groupings define it: they carry no news about it
            if self.st.is_off(col, base_m) or col in s.groupings:
                continue
            if count and sc.name and col in self.describes.get(sc.name[0], ()):
                continue
            nr = self.st.not_recorded(col)
            whole = {}
            if count:
                sp = self.t.split(sc.frame, col, self.t.count)
                tot = sum(a for a, _, _ in sp.values())
                whole = {k: (a / tot, r) for k, (a, r, _) in sp.items()}
            ps = self.parts_of(sc, s, m, col)
            # The same shares among the recorded rows only. A money record often
            # exists only where the group is recorded, and then every recorded
            # group looks large beside all rows: that is about the blanks.
            rec = [sum(d[k] for d in ps if d["member"] not in nr) for k in ("share", "row_share")]
            wrec = sum(x for k, (x, _) in whole.items() if k not in nr)
            for d in ps:
                if d["member"] in nr or d["share"] < c["part_min_share"]:
                    continue
                if d["rows"] >= n_here:            # every row: no news
                    continue
                if count:
                    if sc.name is None:
                        continue
                    ref, rows = whole[d["member"]]
                    if d["rows"] / rows >= c["only_here"]:   # exists only here
                        continue
                    d["against"] = ref
                else:
                    d["against"] = d["row_share"]
                d["lead"] = min(d["share"] - d["against"],
                                d["share"] / rec[0] - d["against"] / (wrec if count else rec[1]))
                if d["lead"] >= c["part_min_lead"]:
                    cands.append(d)
        cands = [d for d in cands if not self._better_below(sc, d, cands)]
        cands.sort(key=lambda d: (-d["lead"], -d["share"], d["col"], d["member"]))
        for d in cands:
            pm = sc.mask & self.t.member(d["col"], d["member"])
            if any(near_same(pm, u, c["near_same_rows"]) for u in used):
                continue
            used.append(pm)
            return d
        return None

    def _better_below(self, sc, d, cands) -> bool:
        """True when a part one or more steps down the same ladder holds nearly
        all of what this part holds: say the more specific one."""
        for e in cands:
            if d["col"] in self.anc.get(e["col"], ()) \
                    and e["share"] >= self.c["near_same_rows"] * d["share"] \
                    and (self.t.member(e["col"], e["member"])
                         & ~self.t.member(d["col"], d["member"])).sum() == 0:
                return True
        return False

    # ------------------------------------------------------------- wording
    def fmt(self, m, x) -> str:
        kind = "money" if isinstance(m, tuple) else self.st.roles.kinds.get(m)
        if kind in ("money", "gap"):
            return w.money(x, self.st.money)
        return w.number(x)

    def _title(self, s: Subject, m) -> str:
        return w.cap(self.st.measure_name(m)) if len(s.measures) > 1 else s.name

    def _part_text(self, sc, s, d) -> str:
        who = w.cap(self.st.say(d["col"], d["member"]))
        if s.kind == "count":
            return (f"{who}: {w.pct(d['share'])} of them, against "
                    f"{w.pct(d['against'])} {self.across(sc)}.")
        rows = s.rate_rows_word if d["rate"] and s.rate_rows_word else (
            self.st.rows.many + (" with a figure" if d["some"] else ""))
        return (f"{who}: {w.pct(d['share'])} of it, with "
                f"{w.pct(d['row_share'])} of the {rows}.")

    def _rate_text(self, s, r) -> str:
        return (s.rate_say or "a rate of {p}").format(p=w.pct(r))

    def _gap_words(self, s, x) -> str:
        if x == 0:
            return "no gap"
        d = s.direction
        return f"{self.fmt((0, 0), abs(x))} " + (d.get("below", "below") if x > 0
                                                  else d.get("above", "above"))

    # ------------------------------------------------------------- detail
    def detail(self, sc: Scope, s: Subject, m) -> list:
        """Every split of the subject, as short sentences for the writer."""
        out, k = [], self.c["list_parts"]
        base_m = m[0] if isinstance(m, tuple) else m
        for col in self._splits(sc):
            if self.st.standout_off.get(col) is True or self.st.is_off(col, base_m):
                continue
            ps = [d for d in self.parts_of(sc, s, m, col) if d["share"] > 0]
            if len(ps) < 2:
                continue
            top = ps[:k]
            txt = (f"{w.cap(self.st.kind_one(col))}: "
                   + ", ".join(f"{self.st.say(col, d['member'])} "
                               f"{self.fmt(m, abs(d['amount']))} ({w.pct(d['share'])})"
                               for d in top))
            shows = [self._addr(sc, s.key, base_m, col, d["member"], what="share") for d in top]
            lo, hi = self._rate_ends(sc, s, m, col)
            if lo:
                txt += ("; " + self._ends_text(s, col, lo, hi))
                shows += [self._addr(sc, s.key, base_m, col, v, what="rate") for v, _ in lo + hi]
            out.append(dict(text=txt + ".", shows=shows))
        return out

    def _rate_ends(self, sc, s, m, col):
        """The parts with the lowest and the highest rate, among those that
        hold enough of the amount the rate is worked out on."""
        m0 = m[0] if isinstance(m, tuple) else m
        rs = self.rate_split(s, m0, sc.mask, col)
        tot = sum(d for _, d in rs.values())
        nr = self.st.not_recorded(col)
        ok = sorted(((v, r) for v, (r, d) in rs.items()
                     if v not in nr and d / tot >= self.c["rate_min_share"]),
                    key=lambda x: (x[1], x[0]))
        if len(ok) < 2 or w.pct(ok[0][1]) == w.pct(ok[-1][1]):
            return [], []
        k = min(self.c["list_parts"], len(ok) // 2)
        return ok[:k], ok[::-1][:k]

    def _ends_text(self, s, col, lo, hi) -> str:
        f = lambda xs: ", ".join(f"{self.st.say(col, v)} {w.pct(r)}" for v, r in xs)
        return f"{s.rate_name or 'rate'}: lowest {f(lo)}; highest {f(hi)}"

    # ------------------------------------------------------------- pieces
    def pieces(self, sc: Scope, s: Subject, m) -> dict | None:
        """The total and the comparison for one name and one subject."""
        key = self.amount_key(s, m)
        x = self.t.total(sc.mask, key)
        many, figs = self.st.rows.many, []
        n = int(sc.mask.sum())
        shows = [self._addr(sc, s.key, m)]
        if x is None:
            return dict(none=True, text=f"no figure; none of its {w.number(n)} {many} has one",
                        rank="", figs=[], shows=shows, value=None)
        wh = self._where(sc)
        figs.append(dict(what="total", measure=key, where=wh, value=x))
        whole = self.t.total(sc.frame, key)
        pm = self.peer_mask(sc)
        rtxt = ""
        rate = self.rate(s, m, sc.mask)
        if s.kind == "gap":
            head = self._gap_words(s, x)
        elif s.kind == "yes_no" and rate is not None:
            ra = self.rate_arrays(s, m)
            d = int(np.nansum(ra[1][sc.mask]))
            y = int(round(np.nansum(ra[0][sc.mask])))
            head = f"{w.number(y)} of {w.number(d)} {s.rate_rows_word or many}"
        else:
            head = self.fmt(m, x)
            if s.kind == "count":
                head += f" {self.st.rows.one if x == 1 else many}"
        if s.out_of and s.kind == "amount":
            o = self.t.total(sc.mask, s.out_of)
            head += f", out of {self.fmt(s.out_of, o)} {self.st.measure_name(s.out_of)}"
            figs.append(dict(what="total", measure=s.out_of, where=wh, value=o))
        elif s.kind in ("amount", "count", "yes_no") and rate is None and sc.name \
                and whole and not self.t.is_average(m):
            head += f", {w.pct(x / whole)} of the total for {self.whole(sc)}"
            figs.append(dict(what="share", measure=key, where=wh,
                             of=self._where(self.frame_of(sc)),
                             value=x / whole))
        if rate is not None:
            say = f"({w.pct(rate)})" if s.kind == "yes_no" else self._rate_text(s, rate)
            head += (" " if s.kind == "yes_no" else "; ") + say
            figs.append(dict(what="rate", subject=s.key, measure=m, where=wh, value=rate))
            if sc.name:
                vals = {v: r for v, (r, _) in self.rate_split(s, m, pm, sc.name[0]).items()}
                rtxt, rf = self.rank(sc, vals)
                allr = self.rate(s, m, sc.frame)
                if rtxt:
                    figs.append(dict(rf, by="rate", subject=s.key, measure=m, where=wh))
                if allr is not None:
                    a = f"{w.pct(allr)} {self.across(sc)}"
                    rtxt = f"{rtxt} ({a})" if rtxt else f"against {a}"
                    figs.append(dict(what="rate", subject=s.key, measure=m, value=allr,
                                     where=self._where(self.frame_of(sc))))
        elif sc.name:
            vals = {v: a for v, (a, _, _) in self.t.split(pm, sc.name[0], key).items()}
            rtxt, rf = self.rank(sc, vals, "largest", "smallest")
            if rtxt:
                figs.append(dict(rf, by="amount", measure=key, where=wh))
        return dict(none=False, text=head, rank=rtxt or "", figs=figs, shows=shows, value=x)

    # ------------------------------------------------------------- lines
    @staticmethod
    def _own(s: Subject, m):
        """The measure that tells a subject's lines apart, if it has its own."""
        return m if m in s.own_measures() else None

    def _subject_measures(self, s: Subject):
        if s.kind == "count":
            return [self.t.count]
        if s.kind in ("gap", "link"):
            return [s.measures[0]]
        return list(s.measures)

    def lines(self, sc: Scope) -> list:
        """One line per subject (one per measure where a subject has several)."""
        out, used = [], []
        blank = self.blank_choice(sc)
        if blank:                      # its rows, and the rows it leaves
            used += [sc.mask & blank["mask"], sc.mask & ~blank["mask"]]
        # The gap takes its stand-out part first and the count last; the lines
        # then go back to the order of the settings.
        first = {"gap": 0, "count": 2}
        for s in sorted(self.st.subjects, key=lambda s: first.get(s.kind, 1)):
            if s.kind == "stages":
                ln = self.stage_line(sc, s, used)
                if ln:
                    out.append(ln)
                continue
            if s.kind == "blanks":
                if blank:
                    out.append(self.blank_line(sc, s, blank))
                continue
            for i, m in enumerate(self._subject_measures(s)):
                p = self.pieces(sc, s, m)
                ln = Line(text="", subject=s.key, main=(i == 0), measure=self._own(s, m),
                          measures=s.topic_measures(), shows=p["shows"], figures=p["figs"])
                txt = f"{self._title(s, m)}: {p['text']}"
                if p["rank"]:
                    txt += ", " + p["rank"]
                txt += "."
                key = self.amount_key(s, m)
                if not p["none"]:
                    d = self.standout(sc, s, key, used)
                    if d:
                        txt += " " + self._part_text(sc, s, d)
                        self._add_part(ln, sc, s, m, key, d)
                    ln.details = self.detail(sc, s, key)
                    ln.details += self._more(sc, s, m, key)
                ln.text = txt
                out.append(ln)
        pos = {s.key: i for i, s in enumerate(self.st.subjects)}
        out.sort(key=lambda ln: pos[ln.subject])
        return out

    def _add_part(self, ln, sc, s, m, key, d):
        ln.parts.append((d["col"], d["member"]))
        ln.shows.append(self._addr(sc, s.key, m, d["col"], d["member"], what="share"))
        ln.figures.append(dict(what="part", measure=key, where=self._where(sc),
                               part=[d["col"], d["member"]], value=d["share"],
                               row_share=d["row_share"], against=d["against"],
                               count=(s.kind == "count")))

    def _more(self, sc, s, m, key) -> list:
        """The amount's own rank, when the line shows the rate's; and how much
        of ``out_of`` a middle link covers."""
        out = []
        if sc.name and s.kind == "gap":
            vals = {v: a for v, (a, _, _) in
                    self.t.split(self.peer_mask(sc), sc.name[0], key).items()}
            r, _ = self.rank(sc, vals, "largest", "smallest")
            if r:
                out.append(dict(text=f"{s.name} itself: {r}.", shows=[self._addr(sc, s.key, m)]))
        if s.kind == "link" and s.out_of:
            a, b = self.t.arr(s.measures[0]), self.t.arr(s.out_of)
            def cover(mask):
                d = np.nansum(b[mask])
                return float(np.nansum(a[mask]) / d) if d else None
            x = cover(sc.mask)
            if x is not None:
                txt = f"{w.cap(self.st.measure_name(m))} is {w.pct(x)} of {self.st.measure_name(s.out_of)}"
                if sc.name:
                    pm, col = self.peer_mask(sc), sc.name[0]
                    r, _ = self.rank(sc, {v: cover(pm & self.t.member(col, v))
                                          for v, (q, _, _) in self.t.split(pm, col, m).items()
                                          if q is not None})
                    txt += f", {r}" if r else ""
                out.append(dict(text=txt + ".", shows=[self._addr(sc, s.key, m)]))
        return out

    # -- blanks -------------------------------------------------------------
    def _blank_groups(self, sc):
        """Each "not recorded" group once; columns that go blank together hold
        the same rows and are one group."""
        out = []
        for col, labels in self.st.roles.not_recorded.items():
            if col not in self.t.codes:
                continue
            for lab in labels:
                mk = self.t.member(col, lab)
                if any(g["label"] == lab and np.array_equal(g["mask"], mk) for g in out):
                    continue
                if (sc.mask & mk).sum():
                    out.append(dict(col=col, label=lab, mask=mk))
        return out

    def _weigh(self, mask, inner):
        """Share of the main gap (or the last money, or the rows) held inside."""
        g = self.main_gap()
        key = (g.measures[0], g.to) if g else self.t.count
        a = np.nan_to_num(self.t.arr(key)[mask])
        tot = a.sum()
        if not tot:
            return None, key
        return float(np.nan_to_num(self.t.arr(key)[mask & inner]).sum() / tot), key

    def blank_choice(self, sc):
        if not any(s.kind == "blanks" for s in self.st.subjects):
            return None
        best, n = None, int(sc.mask.sum())
        for g in self._blank_groups(sc):
            if sc.name and g["col"] == sc.name[0]:
                continue
            rows = int((sc.mask & g["mask"]).sum())
            share, key = self._weigh(sc.mask, g["mask"])
            g.update(rows=rows, row_share=rows / n, share=share, key=key)
            enough = (share or 0) >= self.c["part_min_share"]
            k = (enough, share if enough else rows / n)
            if best is None or k > best[0]:
                best = (k, g)
        return best[1] if best else None

    def _blank_text(self, sc, g, rank=True):
        n = int(sc.mask.sum())
        say = self.st.blank_say.get(g["label"], f"are in the group \"{g['label']}\"")
        txt = f"{w.number(g['rows'])} of {w.number(n)} {self.st.rows.many} ({w.pct(g['row_share'])}) {say}"
        figs = [dict(what="rows", where=self._where(sc, (g["col"], g["label"])), value=g["rows"])]
        if sc.name and rank:
            pm = self.peer_mask(sc)
            sp = self.t.split(pm, sc.name[0], self.t.count)
            inn = self.t.split(pm & g["mask"], sc.name[0], self.t.count)
            r, rf = self.rank(sc, {v: inn.get(v, (0, 0, 0))[1] / rows
                                   for v, (_, rows, _) in sp.items()})
            txt += f", {r}" if r else ""
            if rf:
                figs.append(dict(rf, by="row_share", label=[g["col"], g["label"]],
                                 where=self._where(sc)))
        gap = self.main_gap()
        if gap and g["share"] is not None and 0 < g["share"] <= 1:
            txt += f"; they hold {w.pct(g['share'])} of {gap.noun or gap.name.lower()}"
            figs.append(dict(what="net_share", measure=g["key"], where=self._where(sc),
                             part=[g["col"], g["label"]], value=g["share"]))
        return txt, figs

    def blank_line(self, sc, s, g):
        txt, figs = self._blank_text(sc, g)
        ln = Line(text=f"{s.name}: {txt}.", subject=s.key, figures=figs,
                  shows=[self._addr(sc, s.key), self._addr(sc, s.key, None, g["col"], g["label"])],
                  parts=[(g["col"], g["label"])])
        for o in self._blank_groups(sc):
            if o["label"] == g["label"] or (sc.name and o["col"] == sc.name[0]):
                continue
            rows = int((sc.mask & o["mask"]).sum())
            sh, key = self._weigh(sc.mask, o["mask"])
            o.update(rows=rows, row_share=rows / int(sc.mask.sum()), share=sh, key=key)
            t, _ = self._blank_text(sc, o, rank=False)
            ln.details.append(dict(text=t + ".", shows=[
                self._addr(sc, s.key, None, o["col"], o["label"])]))
        return ln

    # -- stages -------------------------------------------------------------
    def _stages(self, sc, col):
        nr = self.st.not_recorded(col)
        order = list(self.st.roles.stages[col])
        sp = self.t.split(sc.mask, col, self.t.count)
        fr = self.t.split(sc.frame, col, self.t.count)
        n, big = int(sc.mask.sum()), int(sc.frame.sum())
        out = []
        for v in order + sorted(set(fr) - set(order)):
            if v in nr or v not in fr:
                continue
            here = sp.get(v, (0, 0, 0))[1]
            out.append(dict(stage=v, rows=here, share=here / n, all=fr[v][1],
                            all_share=fr[v][1] / big, of_stage=here / fr[v][1],
                            of_rows=n / big))
        return out

    def stage_line(self, sc, s, used):
        col = s.column
        if col in [c for c, _ in (*([sc.name] if sc.name else []), *sc.narrow)]:
            return None
        sts = self._stages(sc, col)
        if not sts:
            return None
        many, n = self.st.rows.many, int(sc.mask.sum())
        top = max(sts, key=lambda d: d["rows"])
        txt = f"{s.name}: most are {self.st.say(col, top['stage'])} ({w.pct(top['share'])})."
        ln = Line(text="", subject=s.key, measures=[self.t.count],
                  shows=[self._addr(sc, s.key), self._addr(sc, s.key, stage=top["stage"])],
                  figures=[dict(what="rows", where=self._where(sc, (col, top["stage"])),
                                value=top["rows"])],
                  parts=[(col, top["stage"])])
        if sc.name:
            ok = [d for d in sts if d["stage"] != top["stage"]
                  and d["rows"] >= self.c["stage_min_rows"]
                  and d["of_stage"] - d["of_rows"] >= self.c["part_min_lead"]]
            if ok:
                d = max(ok, key=lambda d: d["of_stage"] - d["of_rows"])
                r = self._stage_rank(sc, col, d["stage"])
                txt += (f" {w.cap(self.st.say(col, d['stage']))}: {w.number(d['rows'])} "
                        f"({w.pct(d['share'])}{', ' + r if r else ''}); that is "
                        f"{w.number(d['rows'])} of the {w.number(d['all'])} "
                        f"{'for' if sc.narrow else 'in'} {self.whole(sc)}, "
                        f"with {w.pct(d['of_rows'])} of {'those' if sc.narrow else 'the'} {many}.")
                ln.shows.append(self._addr(sc, s.key, stage=d["stage"]))
                ln.figures += [dict(what="rows", where=self._where(sc, (col, d["stage"])),
                                    value=d["rows"]),
                               dict(what="rows", value=d["all"], where=self._where(
                                   self.frame_of(sc), (col, d["stage"])))]
                ln.parts.append((col, d["stage"]))
        ln.text = txt
        for d in sts:
            if d["rows"]:
                sh, _ = self._weigh(sc.mask, self.t.member(col, d["stage"]))
                r = self._stage_rank(sc, col, d["stage"])
                g = self.main_gap()
                ln.details.append(dict(
                    text=(f"{w.cap(self.st.say(col, d['stage']))}: {w.number(d['rows'])} {many} "
                          f"({w.pct(d['share'])}{', ' + r if r else ''}; "
                          f"{w.pct(d['all_share'])} {self.across(sc)})"
                          + (f", {w.pct(sh)} of {g.noun or g.name.lower()}"
                             if g and sh and 0 < sh <= 1 else "") + "."),
                    shows=[self._addr(sc, s.key, stage=d["stage"])]))
        return ln

    def _stage_rank(self, sc, col, stage):
        if not sc.name:
            return ""
        pm = self.peer_mask(sc)
        sp = self.t.split(pm, sc.name[0], self.t.count)
        inn = self.t.split(pm & self.t.member(col, stage), sc.name[0], self.t.count)
        r, _ = self.rank(sc, {v: inn.get(v, (0, 0, 0))[1] / rows
                              for v, (_, rows, _) in sp.items()})
        return r or ""

    # ------------------------------------------------------------- whole table
    def splits(self, sc: Scope, s: Subject, m=None) -> list:
        """The lines under one fact of a name or of the whole table, the most
        telling first:
        one per grouping, or one per stage or "not recorded" group."""
        if s.kind == "stages":
            out = self._whole_stage_lines(sc, s)
        elif s.kind == "blanks":
            out = self._whole_blank_lines(sc, s)
        else:
            out = self._grouping_lines(sc, s, m or self._subject_measures(s)[0])
        for ln in out:
            ln.measure = self._own(s, m)
        return sorted(out, key=lambda ln: ln.order)

    def _grouping_lines(self, sc, s, m):
        key = self.amount_key(s, m)
        base_m = key[0] if isinstance(key, tuple) else key
        rows, told = [], []
        for col in self._splits(sc):
            if self.st.standout_off.get(col) is True or self.st.is_off(col, base_m):
                continue
            ps = self.parts_of(sc, s, key, col)
            nr = self.st.not_recorded(col)
            if len(ps) < 2:
                continue
            if sum(d["share"] for d in ps if d["member"] in nr) > self.c["blank_grouping_max"]:
                continue
            spread = sum(abs(d["share"] - d["row_share"]) for d in ps) / 2
            if s.kind == "count":
                spread = ps[0]["share"]
            rows.append((spread, col, ps, nr))
        rows.sort(key=lambda r: (-r[0], r[1]))
        out = []
        for spread, col, ps, nr in rows:
            top = [d for d in ps if d["member"] not in nr][:self.c["list_parts"]]
            masks = [self.t.member(col, d["member"]) & sc.mask for d in top]
            if any(len(o) == len(masks) and all(near_same(a, b, self.c["near_same_rows"])
                                                for a, b in zip(masks, o)) for o in told):
                continue
            told.append(masks)
            what = s.name if len(s.measures) < 2 else self._title(s, m)
            txt = (f"{what}, by {self.st.kind_one(col)}: "
                   + w.join(f"{self.st.say(col, d['member'])} {w.pct(d['share'])}" for d in top)
                   + (" hold the most." if len(ps) > len(top) else "."))
            shown = [d["member"] for d in top]
            lo, hi = self._rate_ends(sc, s, key, col)
            if lo:
                txt += " " + w.cap(self._ends_text(s, col, lo, hi)) + "."
                shown += [v for v, _ in lo + hi]
            shown = list(dict.fromkeys(shown))
            out.append(Line(
                text=txt, subject=s.key, main=False, measures=s.topic_measures(),
                shows=[self._addr(sc, s.key, m, col, d["member"], what="share") for d in top]
                + [self._addr(sc, s.key, m, col, v, what="rate") for v, _ in lo + hi],
                figures=[dict(what="part", measure=key, where=self._where(sc),
                              part=[col, d["member"]], value=d["share"],
                              row_share=d["row_share"]) for d in top]
                + [dict(what="rate", subject=s.key, measure=m, value=r,
                        where=self._where(sc, (col, v))) for v, r in lo + hi],
                pieces=[dict(text=f"Also {self.st.say(col, d['member'])}, {w.pct(d['share'])} of the total.",
                             shows=[self._addr(sc, s.key, m, col, d["member"], what="share")]) for d in top if d["share"]],
                parts=[(col, v) for v in shown], order=-spread))
        return out

    def _whole_stage_lines(self, sc, s):
        out, col = [], s.column
        for d in self._stages(sc, col):
            inside = self.scope((col, d["stage"]), [*sc.narrow, *([sc.name] if sc.name else [])])
            sh, _ = self._weigh(sc.mask, inside.mask)
            g = self.main_gap()
            txt = (f"{w.cap(self.st.say(col, d['stage']))}: {w.number(d['rows'])} of "
                   f"{w.number(int(sc.mask.sum()))} {self.st.rows.many} ({w.pct(d['share'])})")
            if g and sh and 0 < sh <= 1:
                txt += f", {w.pct(sh)} of {g.noun or g.name.lower()}"
            ln = Line(text=txt + ".", subject=s.key, main=False, measures=[self.t.count],
                      shows=[self._addr(sc, s.key, stage=d["stage"])],
                      figures=[dict(what="rows", where=self._where(sc, (col, d["stage"])),
                                    value=d["rows"])],
                      parts=[(col, d["stage"])], order=-(sh or 0))
            cs = Subject(key=s.key, name=s.name, kind="count")
            p = self.standout(inside, cs, self.t.count, [])
            if p:
                more = self._part_text(inside, cs, p)
                ln.text += " " + more
                ln.parts.append((p["col"], p["member"]))
                a = self._addr(sc, s.key, None, p["col"], p["member"], d["stage"])
                ln.shows.append(a)
                ln.pieces.append(dict(text=more, shows=[a]))
                ln.figures.append(dict(what="part", measure=self.t.count,
                                       where=self._where(inside), count=True,
                                       part=[p["col"], p["member"]], value=p["share"],
                                       row_share=p["row_share"], against=p["against"]))
            out.append(ln)
        return out

    def _whole_blank_lines(self, sc, s):
        out, first = [], self.blank_choice(sc)
        for g in self._blank_groups(sc):
            if first and g["label"] == first["label"]:
                continue
            rows = int((sc.mask & g["mask"]).sum())
            sh, key = self._weigh(sc.mask, g["mask"])
            g.update(rows=rows, row_share=rows / int(sc.mask.sum()), share=sh, key=key)
            t, figs = self._blank_text(sc, g)
            out.append(Line(text=f"{s.name}: {t}.", subject=s.key, main=False, figures=figs,
                            shows=[self._addr(sc, s.key, None, g["col"], g["label"])],
                            parts=[(g["col"], g["label"])], order=-(sh or 0)))
        return out

    # ------------------------------------------------------------- side by side
    def side_by_side(self, names: list, narrow=()) -> list:
        """Two (or more) names on the same step: one line per subject carrying
        them all, and the one part whose share differs most between them."""
        scs = [self.scope(n, narrow) for n in names]
        out, used = [], []
        say = [self.st.say(*n) for n in names]
        first = {"gap": 0, "count": 2}
        for s in sorted(self.st.subjects, key=lambda s: first.get(s.kind, 1)):
            if s.kind == "stages":
                ln = self._stages_side(scs, say, s)
            elif s.kind == "blanks":
                ln = self._blanks_side(scs, say, s, used)
            else:
                ln = None
                for i, m in enumerate(self._subject_measures(s)):
                    out.append(self._amounts_side(scs, say, s, m, i == 0, used))
            if ln:
                out.append(ln)
        pos = {s.key: i for i, s in enumerate(self.st.subjects)}
        out.sort(key=lambda ln: pos[ln.subject])
        return out

    def _amounts_side(self, scs, say, s, m, main, used):
        ps = [self.pieces(sc, s, m) for sc in scs]
        ln = Line(text="", subject=s.key, main=main, measure=self._own(s, m),
                  measures=s.topic_measures(),
                  shows=[a for p in ps for a in p["shows"]],
                  figures=[f for p in ps for f in p["figs"]])
        txt = f"{self._title(s, m)}. " + " ".join(
            f"{n}: {p['text']}" + (", " if p["rank"] else "") + p["rank"] + "."
            for n, p in zip(say, ps))
        key = self.amount_key(s, m)
        d = self._differs_most(scs, s, key, used)
        if d:
            txt += (f" {w.cap(self.st.say(d['col'], d['member']))}: " + " and ".join(
                f"{w.pct(x)} of {'them' if s.kind == 'count' else 'it'} in {n}" for n, x in zip(say, d["shares"])) + ".")
            ln.parts.append((d["col"], d["member"]))
            for sc, x in zip(scs, d["shares"]):
                ln.shows.append(self._addr(sc, s.key, m, d["col"], d["member"], what="share"))
                ln.figures.append(dict(what="part", measure=key, where=self._where(sc),
                                       part=[d["col"], d["member"]], value=x))
        ln.text = txt
        for sc, n in zip(scs, say):
            for x in self.detail(sc, s, key) + self._more(sc, s, m, key):
                ln.details.append(dict(text=f"{n}: {x['text']}", shows=x["shows"]))
        return ln

    def _differs_most(self, scs, s, key, used):
        base_m = key[0] if isinstance(key, tuple) else key
        cols = set(self._splits(scs[0]))
        own = self.describes.get(scs[0].name[0], set())
        best = []
        for col in self.st.groupings:
            if col not in cols or col in own or self.st.is_off(col, base_m):
                continue
            if col in s.groupings:
                continue
            nr = self.st.not_recorded(col)
            sh = [{d["member"]: d["share"] for d in self.parts_of(sc, s, key, col)} for sc in scs]
            if not all(sh):
                continue
            for v in set().union(*sh) - nr:
                xs = [x.get(v, 0.0) for x in sh]
                if max(xs) >= self.c["part_min_share"] \
                        and max(xs) - min(xs) >= self.c["part_min_lead"]:
                    best.append((max(xs) - min(xs), col, v, xs))
        best.sort(key=lambda b: (-b[0], b[1], b[2]))
        both = np.logical_or.reduce([sc.mask for sc in scs])
        for _, col, v, xs in best:
            pm = both & self.t.member(col, v)
            if any(near_same(pm, u, self.c["near_same_rows"]) for u in used):
                continue
            used.append(pm)
            return dict(col=col, member=v, shares=xs)
        return None

    def _stages_side(self, scs, say, s):
        col = s.column
        if col in [c for c, _ in (scs[0].name, *scs[0].narrow)]:   # stages of a stage
            return None
        sts = [{d["stage"]: d for d in self._stages(sc, col)} for sc in scs]
        names = [v for v in sts[0] if any(x[v]["rows"] >= self.c["stage_min_rows"] for x in sts)]
        if not names:
            return None
        # the stage whose share differs most in proportion
        def gap(v):
            xs = [x[v]["share"] for x in sts]
            return (max(xs) - min(xs)) / max(xs) * min(1, max(xs) / self.c["part_min_lead"])
        v = max(names, key=gap)
        ln = Line(text="", subject=s.key, measures=[self.t.count], parts=[(col, v)])
        bits = []
        for sc, n, x in zip(scs, say, sts):
            r = self._stage_rank(sc, col, v)
            bits.append(f"{w.number(x[v]['rows'])} in {n} ({w.pct(x[v]['share'])} of its "
                        f"{self.st.rows.many}{', ' + r if r else ''})")
            ln.shows += [self._addr(sc, s.key), self._addr(sc, s.key, stage=v)]
            ln.figures.append(dict(what="rows", where=self._where(sc, (col, v)),
                                   value=x[v]["rows"]))
        ln.text = f"{s.name}: {self.st.say(col, v)}, " + " and ".join(bits) + "."
        for sc, n in zip(scs, say):
            one = self.stage_line(sc, s, [])
            for x in one.details:
                ln.details.append(dict(text=f"{n}: {x['text']}", shows=x["shows"]))
        return ln

    def _blanks_side(self, scs, say, s, used):
        gs = [self.blank_choice(sc) for sc in scs]
        if not all(gs):
            return None
        ln = Line(text="", subject=s.key)
        bits = []
        for sc, n, g in zip(scs, say, gs):
            t, figs = self._blank_text(sc, g)
            bits.append(f"{n}: {t}.")
            ln.figures += figs
            ln.shows += [self._addr(sc, s.key), self._addr(sc, s.key, None, g["col"], g["label"])]
            if (g["col"], g["label"]) not in ln.parts:
                ln.parts.append((g["col"], g["label"]))
        ln.text = f"{s.name}. " + " ".join(bits)
        for sc, n, g in zip(scs, say, gs):
            for x in self.blank_line(sc, s, g).details:
                ln.details.append(dict(text=f"{n}: {x['text']}", shows=x["shows"]))
        return ln

    # ------------------------------------------------------------- everything
    def about(self, names: list, narrow=()) -> list:
        """Every subject's line for a name, for several side by side, or (no
        name) for the whole table or what the narrowing names leave of it."""
        if len(names) > 1:
            return self.side_by_side(names, narrow)
        return self.lines(self.scope(names[0] if names else None, narrow))

    def rows(self, name, narrow=()) -> int:
        return int(self.scope(name, narrow).mask.sum())

    # ------------------------------------------------------------- few rows
    def _count_subject(self) -> Subject:
        return next((s for s in self.st.subjects if s.kind == "count"),
                    Subject(key="", name="", kind="count"))

    def _each(self, names, narrow) -> list:
        """(what the line opens with, scope) for each name: the name is said
        only when there are several, since the heading says it otherwise."""
        return [(f"{w.cap(self.st.say(*n))}. " if len(names) > 1 else "", self.scope(n, narrow))
                for n in names or [None]]

    def _n_rows(self, n) -> str:
        return f"{w.number(n)} {self.st.rows.one if n == 1 else self.st.rows.many}"

    def stage_counts(self, names: list, narrow, stages: list) -> list:
        """Stages that the question names and few rows are at: how many, out of
        how many, also when it is none. One line for each name."""
        out = []
        for who, sc in self._each(names, narrow):
            n = int(sc.mask.sum())
            if not n:                         # its own line says that there is nothing
                continue
            ln = Line(text="", subject="", measures=[self.t.count], opens=True,
                      figures=[dict(what="rows", where=self._where(sc), value=n)])
            bits = []
            for col, v in stages:
                k = int((sc.mask & self.t.member(col, v)).sum())
                s = next((s for s in self.st.subjects if s.column == col), None)
                bits.append(f"{w.cap(self.st.say(col, v))}: {w.number(k) if k else 'none'} of {self._n_rows(n)}.")
                ln.subject = ln.subject or (s or self._count_subject()).key
                ln.shows.append(self._addr(sc, s.key, stage=v) if s else
                                self._addr(sc, self._count_subject().key, self.t.count, col, v))
                ln.figures.append(dict(what="rows", where=self._where(sc, (col, v)), value=k))
            ln.text = who + " ".join(bits)
            out.append(ln)
        return out

    def small_lines(self, names: list, narrow, topics=()) -> list:
        """Several names together with few rows: one line for each name, in
        plain counts and amounts. The settings say what it holds; a topic about
        something else adds its first fact. No share and no rank: they say
        little about a handful of rows."""
        return [self._small_line(who, sc, topics) for who, sc in self._each(names, narrow)]

    def _small_line(self, who, sc, topics) -> Line:
        n, s0 = int(sc.mask.sum()), self._count_subject()
        ln = Line(text="", subject=s0.key, measures=[self.t.count], opens=True,
                  shows=[self._addr(sc, s0.key, self.t.count)],
                  figures=[dict(what="rows", where=self._where(sc), value=n)])
        if not n:
            ln.text = f"{who}No {self.st.rows.many}."
            return ln
        facts = [(self.st.subject(k), x) for k, m in self.st.small_line for x in self._units(k, m)]
        for t in topics:
            facts += self._first_fact(sc, t)
        # Sentences: the count with its stages, then the amounts together, then
        # each other fact. A fact whose columns are all told already is left out.
        out, told, amounts = [self._n_rows(n)], {self.t.count}, None
        for s, m in facts:
            cols = self._columns_of(s, m)
            if cols <= told:
                continue
            told |= cols
            text, shows, figs = self._small_fact(sc, s, m)
            if not text:
                continue
            ln.shows += shows
            ln.figures += figs
            if s.kind == "stages" and len(out) == 1:
                out[0] += f": {text}"
            elif s.kind == "stages":
                out.append(f"{s.name}: {text}")
            elif self._is_amount(s, m) and amounts is not None:
                out[amounts] += f", {text}"
            else:
                out.append(text)
                amounts = len(out) - 1 if self._is_amount(s, m) else amounts
        ln.text = who + " ".join(w.cap(x) + "." for x in out)
        return ln

    def _units(self, key, m=None) -> list:
        """The measures that a fact of the settings stands for."""
        return [m] if m else self.st.subject(key).own_measures() or [None]

    def _first_fact(self, sc, topic) -> list:
        """The first fact of a topic, as [(subject, measure)]. An amount of
        nothing gives way to the topic's next amount of the same subject."""
        key, m = topic.facts[0]
        s = self.st.subject(key)
        if m and s.kind == "amount":
            m = next((x for k, x in topic.facts if k == key and x and self.t.total(sc.mask, x)), m)
        return [(s, x) for x in self._units(key, m)]

    def _columns_of(self, s, m) -> set:
        """What a fact is worked out from: with these told, it adds nothing."""
        if s.kind == "count":
            return {self.t.count}
        if s.kind == "stages":
            return {s.column}
        if s.kind == "gap":
            return {s.measures[0], s.to}
        return {m or (s.measures[0] if s.measures else s.key)}

    def _is_amount(self, s, m) -> bool:
        return s.kind in ("amount", "link") or s.kind == "yes_no" and self.rate_arrays(s, m) is None

    def _small_fact(self, sc, s, m) -> tuple:
        """(text, addresses, figures) of one fact, with no share in it."""
        wh, n = self._where(sc), int(sc.mask.sum())
        if s.kind == "stages":
            if s.column in [c for c, _ in wh]:
                return "", [], []
            return self._small_stages(sc, s, n)
        if s.kind == "blanks":
            g = self.blank_choice(sc)
            if not g:
                return f"{s.name}: none", [self._addr(sc, s.key)], []
            say = self.st.blank_say.get(g["label"], f"are in the group \"{g['label']}\"")
            return (f"{w.number(g['rows'])} of {self._n_rows(n)} {say}",
                    [self._addr(sc, s.key), self._addr(sc, s.key, None, g["col"], g["label"])],
                    [dict(what="rows", where=self._where(sc, (g["col"], g["label"])), value=g["rows"])])
        m = m or s.measures[0]
        key = self.amount_key(s, m)
        x, name = self.t.total(sc.mask, key), self.st.measure_name(m)
        shows = [self._addr(sc, s.key, m)]
        figs = [] if x is None else [dict(what="total", measure=key, where=wh, value=x)]
        if s.kind == "gap":
            return f"{s.name}: {'no figure' if x is None else self._gap_words(s, x)}", shows, figs
        if not self._is_amount(s, m):             # yes or no, of the rows it can apply to
            num, den = self.rate_arrays(s, m)
            of, k = int(np.nansum(den[sc.mask])), int(round(np.nansum(num[sc.mask])))
            rows = s.rate_rows_word or self.st.rows.many
            return (f"{name}: " + (f"{w.number(k) if k else 'none'} of {w.number(of)} {rows}" if of
                                   else f"there are no {rows}"), shows, figs)
        if not x:
            return f"no {name}" + (" recorded" if x is None else ""), shows, figs
        plain = self.st.roles.kinds.get(m) in ("count", "people")
        return (f"{self.fmt(m, x)} {name}" if plain else f"{name} {self.fmt(m, x)}"), shows, figs

    def _small_stages(self, sc, s, n) -> tuple:
        """The number at each stage, largest first. Rows with no stage recorded
        come last, so that the numbers add up to the count."""
        col, nr = s.column, self.st.not_recorded(s.column)
        rows = {v: k for v, (_, k, _) in self.t.split(sc.mask, col, self.t.count).items()}
        order = list(self.st.roles.stages[col])
        at = sorted(rows.items(), key=lambda x: (x[0] in nr, -x[1], order.index(x[0])
                                                 if x[0] in order else len(order), x[0]))

        def say(v):
            said = self.st.say(col, v)
            return said[:1].lower() + said[1:] if v in nr else said
        text = "; ".join(f"{w.number(k)} {say(v)}" for v, k in at)
        if len(at) == 1 and at[0][1] == n:
            text = ("all " if n > 1 else "") + say(at[0][0])
        return (text, [self._addr(sc, s.key)] + [self._addr(sc, s.key, stage=v) for v, _ in at],
                [dict(what="rows", where=self._where(sc, (col, v)), value=k) for v, k in at])
