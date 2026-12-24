"""Insight lines for the list: what the mining found.

Reads a store of mined findings already grouped into lines per name (built once
per data refresh; see ``build_store``). At question time: fetch the lines of
each match, merge copies, drop the empty ones, order them by the engine's own
score or by score and closeness in meaning, share the room between the matches,
and say each line in one plain sentence.
"""
from __future__ import annotations

import gzip
import hashlib
import json
from bisect import bisect_left

from . import words as w
from .facts import Line
from .settings import Settings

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


def share(have: list, room: int) -> list:
    """How many lines each match gives, the closest match first. That one gives
    all it has. The others split the room left by counting down: of five
    matches the second scores 4, the next 3, then 2 and 1, and a match gets its
    score over the sum of the scores. What a match cannot fill goes to those
    that still have some, in the same ratio."""
    n = len(have)
    out = [min(have[0], room)] + [0] * (n - 1)
    while (left := room - sum(out)) and (some := [i for i in range(1, n) if out[i] < have[i]]):
        total = sum(n - i for i in some)
        part = {i: left * (n - i) // total for i in some}
        over = left - sum(part.values())      # to the largest remainders, the closer match on a tie
        for i in sorted(some, key=lambda i: (-(left * (n - i) % total), i))[:over]:
            part[i] += 1
        for i in some:
            out[i] = min(out[i] + part[i], have[i])
    return out


def scaled(values: list) -> list:
    """The place of each value among them all, from 1 for the highest to 0 for
    the lowest. Equal values share a place."""
    up = sorted(-v for v in values)
    return [1 - bisect_left(up, -v) / max(len(up) - 1, 1) for v in values]


class Patterns:
    def __init__(self, store: dict, st: Settings, table, key: str = "", vectors=None):
        """``key``: the store's fingerprint. ``vectors``: one for each line of
        this very store, see closeness.py; without them score alone decides."""
        self.st, self.t, self.c = st, table, st.counts
        self.key, self.vectors = key, vectors
        self.f = {int(k): v for k, v in store["findings"].items()}
        self.by_name = {}
        for x in store["lines"]:
            self.by_name.setdefault(tuple(x["name"]), []).append(x)

    @classmethod
    def load(cls, path, st, table):
        with gzip.open(path, "rb") as fh:
            raw = fh.read()
        return cls(json.loads(raw), st, table, hashlib.sha256(raw).hexdigest())

    # -- choosing -----------------------------------------------------------
    def _empty(self, x) -> bool:
        """Lines that tell the reader nothing."""
        if x["kind"] == "differs" and x["cat"] == "TYPE_CHANGE":
            return True                       # "a different kind of pattern"
        if x["kind"] == "differs" and x["cat"] == "NO_PATTERN" and x["dir"] != "even":
            return True                       # "no clear leader"
        return self.st.standout_off.get(x["b"]) is True    # unlabelled codes

    def merged(self, names: list) -> list:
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
                g = groups.setdefault(k, dict(x, fids=set(), ids=[], names=[], asked=tuple(names[0])))
                g["fids"] |= set(x["fids"])
                g["ids"].append(x["id"])
                if tuple(x["name"]) not in g["names"]:
                    g["names"].append(tuple(x["name"]))
        return list(groups.values())

    def _mentions(self, x, fid, twins) -> bool:
        """Does the line, said by this finding, speak of the other name too?
        The finding is about it alone; or it is one of the leading groups; or
        the line says that the asked name leads there instead."""
        f, twins = self.f[fid], set(twins)
        if any(tuple(b) in twins for b in f["s"]):
            return True
        if any((f["b"], v) in twins for v in [*f["lead"], *x["instead"]]):
            return True
        mine = {v for c, v in x["names"] if c == f["b"]}
        return x["kind"] == "leads" and any(
            (f["x"], e[0]) in twins and mine & set(e[1]) for e in f["e"])

    def about_all(self, twins: list, narrow: list) -> list:
        """One name's lines that speak of every narrowing name as well.
        ``narrow`` holds, for each narrowing name, the twins of each of its
        values. The leading name says it, unless the news is that the other name
        is the exception: "in Easton, in most specialties …; in heart care, …"."""
        def about(x, others):
            fids = {i for i in x["fids"]
                    if all(any(self._mentions(x, i, tw) for tw in values) for values in others)}
            return [dict(x, fids=fids)] if fids else []
        whole = self.merged(twins)
        mine = [y for x in whole for y in about(x, narrow)]
        plain = set().union(*[x["fids"] for x in whole if x["kind"] == "inside"])
        out = []
        for k, values in enumerate(narrow):
            rest = [[twins], *narrow[:k], *narrow[k + 1:]]
            for x in (x for tw in values for x in self.merged(tw) if x["kind"].startswith("differs")):
                for y in about(dict(x, fids=x["fids"] & plain), rest):
                    plain -= y["fids"]
                    out.append(y)
        told = set().union(*[y["fids"] for y in out])
        return out + self.without(mine, told)

    @staticmethod
    def without(lines: list, used: set) -> list:
        """The lines, less findings told already; a line with none left goes."""
        return [dict(x, fids=x["fids"] - used) for x in lines if x["fids"] - used]

    def _ready(self, x, topic_measures, topic_columns, all_on):
        """Is the line on topic, which finding says it, and its score. None
        when it rests on too few rows."""
        asked = x["asked"]
        fids = x.get("said_by") or x["fids"]
        broad = max((self.f[i] for i in fids), key=lambda f: f["rows"])
        if asked[0] in self.t.codes:
            m = self.t.where([asked, *[s for s in broad["s"] if s[0] in self.t.codes]])
            if m.sum() < self.c["insight_min_rows"]:
                return None
        return self._teller(x, topic_measures, topic_columns, all_on)

    def _teller(self, x, topic_measures, topic_columns, all_on) -> dict:
        """The line with the finding that says it."""
        asked, fids = x["asked"], x.get("said_by") or x["fids"]
        on = [i for i in fids if self.f[i]["m"] in topic_measures]
        pool = on or list(fids)
        score = max(self.f[i]["score"] for i in pool)
        # said by its broadest finding; on the asked name's own column where
        # twins were merged
        pool = [i for i in pool if self.f[i]["b"] == asked[0]] or pool
        return dict(x, on=all_on or bool(on) or x["b"] in topic_columns, score=score,
                    fid=max(pool, key=lambda i: (self.f[i]["m"] != "(varies)", self.f[i]["rows"],
                                                 self.f[i]["score"], -i)))

    def _weigh(self, pools: list, subject):
        """What the lines of one match are ordered by: the engine's score; or,
        with the vector of a subject that the match does not hold, the line's
        place by score and its place by closeness to the subject, together."""
        xs = [x for pool in pools for x in pool]
        if subject is None:
            weights = [x["score"] for x in xs]
        else:                                 # a line merged from copies: its closest copy
            part = self.c["closeness_weight"]
            near = scaled([self.vectors.closeness(x["ids"], subject) for x in xs])
            weights = [round((1 - part) * a + part * b, 9) for a, b in zip(scaled([x["score"] for x in xs]), near)]
        for x, v in zip(xs, weights):
            x["weight"] = v

    def _ranked(self, pools: list, on: bool) -> list:
        """The heaviest first. With several names side by side: lines that rest
        on all of them first, then the names take turns."""
        pools = [sorted((x for x in pool if x["on"] == on),
                        key=lambda x: (-x["weight"], -x["score"], x["ids"][0])) for pool in pools]
        if len(pools) == 1:
            return pools[0]
        cross = [x for pool in pools for x in pool if x.get("said_by")]
        out = sorted(cross, key=lambda x: -x["weight"])
        alone = [[x for x in pool if not x.get("said_by")] for pool in pools]
        for i in range(max(map(len, alone))):
            out += [x for pool in alone for x in pool[i:i + 1]]
        return out

    @staticmethod
    def _side_by_side(pools: list) -> list:
        """Marks the lines that rest on all the names; of two that say one
        finding from inside and as an exception, the exception stays."""
        if len(pools) < 2:
            return pools
        both = set.intersection(*[set().union(*[x["fids"] for x in pool]) for pool in pools])
        loud = [set().union(*[x["fids"] & both for x in pool if x["kind"] != "inside"]) for pool in pools]
        out = []
        for i, pool in enumerate(pools):
            theirs = set().union(*[f for j, f in enumerate(loud) if j != i])
            out.append([dict(x, said_by=x["fids"] & both) if x["fids"] & both else x for x in pool
                        if not (x["kind"] == "inside" and x["fids"] & theirs)])
        return out

    # -- saying -------------------------------------------------------------
    def _rule(self, d, vals, col, said=None):
        v = said or [self.st.say(col, x) for x in vals]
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

    def _split(self, f, own: list, name=None) -> tuple:
        """The finding's measure split by its grouping, on the cleaned table: for
        ``name``, or for all the rows of its slice. (the slice, {group: amount},
        their total); no groups where the measure or the grouping is no single
        column, or the slice is not one the table can cut."""
        base = [tuple(s) for s in f["s"] if s[0] in self.t.codes and tuple(s) not in own]
        if f["m"] not in self.st.roles.kinds or f["m"] == "(varies)" or f["b"] not in self.t.codes:
            return base, {}, 0
        mask = self.t.where(base + ([name] if name else []))
        sp = {v: a for v, (a, _, _) in self.t.split(mask, f["b"], f["m"]).items() if a is not None}
        return base, sp, sum(sp.values())

    def _about(self, x, f):
        """The asked name, where the split can be cut down to it; else None."""
        asked = tuple(x["asked"])
        return asked if asked[0] in self.t.codes and asked[0] != f["b"] else None

    def with_figures(self, x, facts) -> tuple:
        """(what the sentence says beside each group, the same as numbers). The
        groups named for the asked name carry their amount and share there; with
        no such name the leading groups do, over all rows of the slice."""
        f, own = self.f[x["fid"]], [tuple(n) for n in x["names"]]
        name = self._about(x, f) if x["kind"] != "leads" else None    # it leads among the others
        vals = x["instead"] if x["kind"].startswith("differs") else f["lead"]
        figs = [dict(what="holds", n=f["n"], of=f["of"], ext=f["x"], fid=x["fid"])]
        if x["dir"] == "even" or any(s[0] not in self.t.codes for s in f["s"]) \
                or x["kind"].startswith("differs") and not name:
            return {}, figs
        base, sp, tot = self._split(f, own, name)
        share = tot and not self.t.is_average(f["m"])
        beside = {}
        for v in sorted((v for v in vals if v in sp), key=lambda v: (-sp[v], v)):
            bits = [facts.fmt(f["m"], sp[v]), *([w.pct(sp[v] / tot)] if share else [])]
            beside[v] = f" ({', '.join(bits)}{'' if x['kind'].startswith('differs') else ' in all'})"
            figs.append(dict(what="group", measure=f["m"], by=f["b"], member=v, value=sp[v],
                             share=sp[v] / tot if share else None,
                             where=[list(z) for z in ([name] if name else []) + base]))
        return beside, figs

    def _named(self, vals, col, beside) -> list:
        """The groups in words, each with its figure; the largest first."""
        order = [*(v for v in beside if v in vals), *(v for v in vals if v not in beside)]
        return [self.st.say(col, v) + beside.get(v, "") for v in order]

    def sentence(self, x, beside=None) -> str:
        """Where: measure by grouping. What: the rule, and what the name does.

        "Fees by ward type, within day cases: in most towns surgery is
        largest; in Easton, water instead."
        With ``beside`` (from with_figures): "in 5 of 9 towns surgery is
        largest; in Easton, water ($4,000, 40%) instead." """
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
        many = "most" if beside is None else f"{f['n']} of {f['of']}"
        grp = f"{'on' if f['x'] == 'measure' else 'in'} {many} {self._group(f['x'])}"
        beside = beside or {}
        differs = x["kind"].startswith("differs")
        rule = self._rule(x["dir"], f["lead"], f["b"],
                          None if differs else self._named(f["lead"], f["b"], beside))
        if differs:
            does = (f"{w.join(self._named(x['instead'], f['b'], beside))} instead"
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
        name = self._about(x, f)
        for nm in ([name] if name else []) + [None]:
            base, sp, tot = self._split(f, own, nm)
            sp = sorted(((v, a) for v, a in sp.items() if a), key=lambda z: -z[1])
            if not tot or self.t.is_average(f["m"]):
                continue
            lab = " and ".join([self.st.say(*nm) if nm else self.st.whole]
                               + [self.st.say(*b) for b in base])
            out.append(dict(text=f"{w.cap(self.st.measure_name(f['m']))} by "
                                 f"{self.st.kind_one(f['b'])}, {lab}: "
                                 + ", ".join(f"{self.st.say(f['b'], v)} {facts.fmt(f['m'], a)} "
                                             f"({w.pct(a / tot)})"
                                             for v, a in sp[:self.c["list_parts"]]) + ".",
                            shows=[], split=dict(measure=f["m"], by=f["b"], where=[
                                list(z) for z in ([nm] if nm else []) + base])))
        return out

    def alone(self, topic_measures: set, topic_columns: set) -> list:
        """(id, sentence) of each line of the store as it stands, on its own:
        what the vectors are made from."""
        out = []
        for lines in self.by_name.values():
            for x in lines:
                name = tuple(x["name"])
                y = dict(x, fids=set(x["fids"]), ids=[x["id"]], names=[name], asked=name)
                out.append((x["id"], self.sentence(self._teller(y, topic_measures, topic_columns, True))))
        return out

    def lines(self, matches: list, topic_measures: set, topic_columns: set, all_on: bool,
              facts, fact_lines=()) -> list:
        """matches: (group, one pool of lines per name side by side, only those
        on topic?, the subject's vector or None), the closest match first. At
        most ``max_insights`` lines. The room is shared between the matches; a
        sentence counts once, in the closest match that holds it."""
        said, queues = set(), []
        for g, pools, only_on, subject in matches:
            pools = [[dict(y, about=g.about(g.names[i:i + 1])) for x in pool
                      if (y := self._ready(x, topic_measures, topic_columns, all_on)) and (y["on"] or not only_on)]
                     for i, pool in enumerate(self._side_by_side(pools))]
            self._weigh(pools, subject)
            queue = []
            for x in (x for on in (True, False) for x in self._ranked(pools, on)):
                plain = self.sentence(x)      # figures left out: they never make two lines of one
                if plain not in said:
                    said.add(plain)
                    queue.append((x, plain, self._repeats(x, fact_lines)))
            queues.append(queue)
        gives = share([sum(same is None for _, _, same in q) for q in queues], self.c["max_insights"])
        out = []
        for (g, *_), queue, n in zip(matches, queues, gives):
            for x, plain, same in queue:
                if not same and not n:
                    break
                text, judge_text, figs = self._texts(x, plain, facts)
                if same:                      # one line for one piece of news
                    same.details.append(dict(text=text, shows=self._shows(x)))
                else:
                    out.append(self._line(x, text, g.label, facts, figs, judge_text))
                    n -= 1
        return out

    def _texts(self, x, plain, facts) -> tuple:
        """(the writer's sentence, the judge's, the figures in numbers), each
        with or without its figures, as the settings say."""
        if not (self.st.writer_figures or self.st.judge_figures):
            return plain, plain, []
        beside, figs = self.with_figures(x, facts)
        full = self.sentence(x, beside)
        return full if self.st.writer_figures else plain, full if self.st.judge_figures else plain, figs

    def _repeats(self, x, fact_lines):
        """The fact line that says the same already, or None: about the same
        names and no fewer rows, the same measure and split, and the one leading
        group is the part the fact line names (its first, where it names more)."""
        f = self.f[x["fid"]]
        leader = x["instead"] if x["kind"].startswith("differs") else f["lead"]
        if x["dir"] != "top" or len(leader) != 1:
            return None
        about = {tuple(s) for s in f["s"]} - {tuple(n) for n in x["names"]}
        if x["asked"][0] in self.t.codes:
            about.add(tuple(x["asked"]))
        for ln in fact_lines:
            part = next((g for g in ln.figures if g["what"] == "part"
                         and {tuple(s) for s in g["where"]} == about), None)
            if part and part["measure"] == f["m"] and list(part["part"]) == [f["b"], leader[0]]:
                return ln
        return None

    def _shows(self, x) -> list:
        f = self.f[x["fid"]]
        return [dict(pattern=x["b"], measure=f["m"], name=list(n), kind=x["kind"], lead=list(f["lead"]),
                     instead=list(x["instead"])) for n in x["names"]]

    def _line(self, x, text, group, facts, figures=(), judge_text="") -> Line:
        f = self.f[x["fid"]]
        return Line(
            text=text, subject="", main=False, heading="Insights", group=group, measures=[f["m"]],
            shows=self._shows(x), figures=list(figures), about=x["about"],
            details=self.details(x, facts), parts=[(x["b"], v) for v in (x["instead"] or f["lead"])],
            score=x["score"], order=0 if x["on"] else 1, id=x["ids"][0], judge_text=judge_text)
