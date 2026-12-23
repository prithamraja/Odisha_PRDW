"""Pattern lines for the picker's list.

Reads a store of mined findings already grouped into lines per name (built once
per data refresh; see ``build_store``). At question time: fetch the names'
lines, merge copies, drop the empty ones, choose up to 60 by the engine's own
score less overlap, and say each in one plain sentence.
"""
from __future__ import annotations

import gzip
import json
import math
import sys
from types import SimpleNamespace

from . import words as w
from .facts import Line
from .settings import ENGINE, Settings

WHOLE = ("all", "whole table")


def build_store(findings: list, lines: dict, scores: dict, relabel: dict, dirty=()) -> dict:
    """findings: dicts with fid, breakdown, measure, ext, base, rows, lead, n, m,
    exceptions, pattern. lines: name -> its lines (kind, breakdown, ext,
    direction, lead, instead, category, fids, line_id). Raw labels become the
    cleaned table's labels. ``dirty``: (column, value) pairs the name map mended;
    a finding that rests on one is about a misspelling, and is left out."""
    dirty = {tuple(x) for x in dirty}
    def soiled(f):
        vals = [(f["breakdown"], v) for v in f["lead"]] + [tuple(x) for x in f["base"]]
        vals += [(f["breakdown"], v) for e in f["exceptions"] for v in e["instead"]]
        return any(v in dirty for v in vals)
    r = lambda c, v: relabel.get(c, {}).get(v, v)
    F = {}
    for f in findings:
        if soiled(f):
            continue
        F[f["fid"]] = dict(
            b=f["breakdown"], m=f["measure"], x=f["ext"], p=f["pattern"],
            s=[[d, r(d, v)] for d, v in f["base"]], rows=f["rows"],
            lead=[r(f["breakdown"], v) for v in f["lead"]], n=f["n"], of=f["m"],
            e=[[r(f["ext"], e["member"]), [r(f["breakdown"], v) for v in e["instead"]],
                e["category"]] for e in f["exceptions"]],
            score=scores[f["fid"]])
    L = []
    for (c, v), lns in lines.items():
        for x in lns:
            fids = [i for i in x["fids"] if i in F]
            if not fids or (c, v) in dirty:
                continue
            L.append(dict(name=[c, r(c, v)], kind=x["kind"], b=x["breakdown"], x=x["ext"],
                          dir=x["direction"], lead=[r(x["breakdown"], y) for y in x["lead"]],
                          instead=[r(x["breakdown"], y) for y in x["instead"]],
                          cat=x["category"], fids=fids, id=x["line_id"]))
    return dict(format=1, findings=F, lines=L)


def save_store(store, path):
    with gzip.open(path, "wt", encoding="utf-8") as fh:
        json.dump(store, fh, ensure_ascii=False, separators=(",", ":"))


class Patterns:
    def __init__(self, store: dict, st: Settings, table):
        self.st, self.t, self.c = st, table, st.counts
        self.f = {int(k): v for k, v in store["findings"].items()}
        self.by_name = {}
        for x in store["lines"]:
            self.by_name.setdefault(tuple(x["name"]), []).append(x)
        if str(ENGINE) not in sys.path:
            sys.path.insert(0, str(ENGINE))
        from phase5_ranking import compute_pairwise_overlap
        self._overlap = compute_pairwise_overlap
        self._mi = {}

    @classmethod
    def load(cls, path, st, table):
        with gzip.open(path, "rt", encoding="utf-8") as fh:
            return cls(json.load(fh), st, table)

    # -- choosing -----------------------------------------------------------
    def _finding(self, fid):
        if fid not in self._mi:
            f = self.f[fid]
            # as the engine's ranking reads a finding
            self._mi[fid] = SimpleNamespace(
                extending_strategy="measure" if f["x"] == "measure" else "subspace",
                extending_dimension=f["x"], pattern_type=f["p"], measure=f["m"],
                breakdown=f["b"], score=f["score"],
                base_subspace=SimpleNamespace(filters=frozenset(tuple(x) for x in f["s"])))
        return self._mi[fid]

    def _empty(self, x) -> bool:
        """Lines that tell the reader nothing."""
        if x["kind"] == "differs" and x["cat"] == "TYPE_CHANGE":
            return True                       # "a different kind of pattern"
        if x["kind"] == "differs" and x["cat"] == "NO_PATTERN" and x["dir"] != "even":
            return True                       # "no clear leader"
        return self.st.standout_off.get(x["b"]) is True    # unlabelled codes

    def _merged(self, names: list) -> list:
        """One name's lines (with its same-row twins), copies merged."""
        groups = {}
        for nm in names:
            for x in self.by_name.get(tuple(nm), []):
                if self._empty(x):
                    continue
                # twins hold the same rows: "largest town" and "largest county"
                # is one fact when the town is all there is of the county
                own = x["b"] == x["name"][0] and len(names) > 1
                k = (x["kind"], "(own)" if own else x["b"], x["dir"])
                if x["kind"] != "leads":
                    k += (tuple(x["lead"]),)
                if x["kind"].startswith("differs"):
                    k += (tuple(x["instead"]), x["cat"])
                g = groups.setdefault(k, dict(x, fids=set(), ids=[], names=[]))
                g["fids"] |= set(x["fids"])
                g["ids"].append(x["id"])
                if tuple(x["name"]) not in g["names"]:
                    g["names"].append(tuple(x["name"]))
        return list(groups.values())

    def choose(self, groups: list, topic_measures: set, topic_groupings: set) -> list:
        """groups: for each asked name, the list of its twins. Returns the
        chosen lines, best score first, each with ``fid`` = its best finding."""
        kept = []
        for gi, names in enumerate(groups):
            for x in self._merged(names):
                broad = max((self.f[i] for i in x["fids"]), key=lambda f: f["rows"])
                if names[0][0] in self.t.codes:
                    m = self.t.where([names[0], *[s for s in broad["s"] if s[0] in self.t.codes]])
                    if m.sum() < self.c["pattern_min_rows"]:
                        continue
                on = [i for i in x["fids"] if self.f[i]["m"] in topic_measures]
                x["on"] = bool(on) or x["b"] in topic_groupings
                x["best"] = max(x["fids"], key=lambda i: (self.f[i]["score"], -i))
                # said by its broadest finding, as WP-D20 did; on the asked
                # name's own column where twins were merged
                pool = on or list(x["fids"])
                pool = [i for i in pool if self.f[i]["b"] == names[0][0]] or pool
                x["fid"] = max(pool, key=lambda i: (self.f[i]["m"] != "(varies)", self.f[i]["rows"],
                                                    self.f[i]["score"], -i))
                x["score"] = self.f[x["best"]]["score"]
                x["group"], x["asked"] = gi, names[0]
                kept.append(x)
        taken = []
        if len(groups) > 1:                   # lines that rest on both names first
            fs = [set().union(*[x["fids"] for x in kept if x["group"] == g] or [set()])
                  for g in range(len(groups))]
            both = set.intersection(*fs)
            cross = [x for x in kept if x["fids"] & both]
            drop = set()
            for a in cross:
                for b in cross:
                    if a["group"] != b["group"] and a["kind"] == "inside" \
                            and b["kind"] != "inside" and a["fids"] & b["fids"]:
                        drop.add(id(a))
            ids = {id(x) for x in cross}
            taken = sorted((x for x in cross if id(x) not in drop),
                           key=lambda x: -x["score"])[:self.c["max_patterns"]]
            kept = [x for x in kept if id(x) not in ids]
        self._greedy([x for x in kept if x["on"]], taken)
        self._greedy([x for x in kept if not x["on"]], taken)
        return sorted(taken, key=lambda x: (not x["on"], -x["score"], x["ids"][0]))

    def _greedy(self, pool, taken):
        while pool and len(taken) < self.c["max_patterns"]:
            best, bm = None, -math.inf
            for i, x in enumerate(pool):
                m = x.get("_m")
                if m is None:
                    m = x["_m"] = x["score"] - sum(self._ov(x, t) for t in taken)
                if m > bm:
                    best, bm = i, m
            t = pool.pop(best)
            taken.append(t)
            for x in pool:
                x["_m"] -= self._ov(x, t)

    def _ov(self, a, b):
        return self._overlap(self._finding(a["best"]), self._finding(b["best"]))

    # -- saying -------------------------------------------------------------
    def _rule(self, d, vals, col):
        v = [self.st.say(col, x) for x in vals]
        if d == "even":
            return "it is spread evenly"
        if d == "top":
            return f"{v[0]} is largest" if len(v) == 1 else f"{w.join(v)} are the top two"
        return f"{v[0]} is smallest" if len(v) == 1 else f"{w.join(v)} are the two smallest"

    def _group(self, ext):
        return "measures" if ext == "measure" else self.st.kind_many(ext)

    def _slice(self, f, own: list) -> str:
        parts = [self.st.say(c, v) for c, v in f["s"] if (c, v) not in own]
        return w.join(parts)

    def _measures_off(self, x, f, own) -> str:
        """No name asked: the exception is a measure. Only those that are an
        exception in the finding the sentence is said by."""
        ms = [v for c, v in own if c == "measure"]
        here = [v for v in ms if any(e[0] == v and set(e[1]) == set(x["instead"]) for e in f["e"])]
        return w.join(self.st.measure_name(v) for v in here or ms)

    def sentence(self, x) -> str:
        """Where: measure by grouping. What: the rule, and what the name does.

        "Fees by ward type, within day cases: in most towns surgery is
        largest; in Easton, water instead." """
        f = self.f[x["fid"]]
        own = [tuple(n) for n in x["names"]]
        who = self.st.say(*x["asked"]) if x["asked"][0] in self.t.codes else ""
        by, varies = self.st.kind_one(f["b"]), f["m"] == "(varies)"
        head = by if varies else f"{self.st.measure_name(f['m'])} by {by}"
        sl = self._slice(f, own)
        if x["kind"] == "inside" and who:
            head += f", in {who}"
        if sl:
            head += f", within {sl}"
        grp = "on most measures" if f["x"] == "measure" else f"in most {self._group(f['x'])}"
        rule = self._rule(x["dir"], f["lead"], f["b"])
        if x["kind"].startswith("differs"):
            does = (f"{w.join(self.st.say(f['b'], v) for v in x['instead'])} instead"
                    if x["instead"] else "not spread evenly")
            at = f"in {who}" if who else f"for {self._measures_off(x, f, own)}"
            body = f"{grp} {rule}; {at}, {does}"
        elif x["kind"] == "leads":
            vals = [v for c, v in own if c == f["b"]]
            body = f"{grp} {rule}"
            if not any(v in f["lead"] for v in vals):
                who2 = [self.st.say(f["x"], e[0]) if f["x"] != "measure"
                        else self.st.measure_name(e[0])
                        for e in f["e"] if set(e[1]) & set(vals)]
                body += (f"; {self.st.say(f['b'], vals[0])} instead in {w.join(who2[:3])}"
                         if len(who2) <= 3 else
                         f"; {self.st.say(f['b'], vals[0])} instead in {', '.join(who2[:3])} "
                         f"and {len(who2) - 3} more")
        else:
            body = f"{grp} {rule}"
        return w.cap(f"{head}: {body}.")

    def details(self, x, facts) -> list:
        """The findings behind a line, and the figures for its main one."""
        out, seen = [], set()
        own = [tuple(n) for n in x["names"]]
        for i in sorted(x["fids"], key=lambda i: (-self.f[i]["rows"], -self.f[i]["score"], i)):
            f = self.f[i]
            k = (f["m"], tuple(map(tuple, f["s"])))
            if k in seen:
                continue
            seen.add(k)
            m = "across measures" if f["m"] == "(varies)" else self.st.measure_name(f["m"])
            sl = w.cap(self._slice(f, own) or self.st.whole)
            out.append(dict(text=f"{sl}, {m}: {self._rule(x['dir'], f['lead'], f['b'])} in "
                                 f"{f['n']} of {f['of']} {self._group(f['x'])}.", shows=[]))
            if len(out) >= self.c["detail_findings"]:
                break
        f = self.f[x["fid"]]
        if f["m"] in self.st.roles.kinds and f["m"] != "(varies)" and f["b"] in self.t.codes:
            base = [tuple(s) for s in f["s"] if s[0] in self.t.codes and tuple(s) not in own]
            asked = tuple(x["asked"]) if x["asked"][0] in self.t.codes else None
            for nm in ([asked] if asked and asked[0] != f["b"] else []) + [None]:
                mask = self.t.where(base + ([nm] if nm else []))
                sp = [(v, a) for v, (a, _, _) in self.t.split(mask, f["b"], f["m"]).items() if a]
                tot = sum(a for _, a in sp)
                if not sp or not tot or self.t.is_average(f["m"]):
                    continue
                sp.sort(key=lambda z: -z[1])
                lab = " and ".join([self.st.say(*nm) if nm else self.st.whole]
                                   + [self.st.say(*b) for b in base])
                out.append(dict(text=f"{w.cap(self.st.measure_name(f['m']))} by "
                                     f"{self.st.kind_one(f['b'])}, {lab}: "
                                     + ", ".join(f"{self.st.say(f['b'], v)} {facts.fmt(f['m'], a)} "
                                                 f"({w.pct(a / tot)})"
                                                 for v, a in sp[:self.c["list_parts"]]) + ".",
                                shows=[]))
        return out

    def lines(self, groups, subjects_on: list, facts) -> list:
        ms = {m for s in subjects_on for m in s.topic_measures()}
        if any(s.kind == "count" for s in subjects_on):
            ms.add(self.t.count)
        gs = {g for s in subjects_on for g in s.groupings}
        gs |= {s.column for s in subjects_on if s.column}
        out, said = [], set()
        for x in self.choose(groups, ms, gs):
            txt = self.sentence(x)
            if txt in said:
                continue
            said.add(txt)
            f = self.f[x["fid"]]
            named = [(x["b"], v) for v in (x["instead"] or f["lead"])]
            out.append(Line(
                text=txt, subject="", main=False, heading="Patterns", measures=[f["m"]],
                shows=[dict(pattern=x["b"], name=list(n), kind=x["kind"], lead=list(f["lead"]),
                            instead=list(x["instead"])) for n in x["names"]],
                details=self.details(x, facts), parts=named, score=x["score"],
                order=0 if x["on"] else 1, id=x["ids"][0]))
        return out
