"""Fetch the material for a question. Facts: about all its names together, then
about the leading name, then about the others everywhere. Insights: from every
match, which is a set of the question's names, the closest match first.

"Heart care in Easton" opens with heart care in Easton, widens to Easton, then
to heart care in all towns. Each group has its own heading, so that a reader
never takes one for another.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from itertools import combinations, islice

from .facts import Facts
from .listing import Topics
from .names import Names
from .patterns import WHOLE, Patterns
from .settings import Settings


@dataclass
class Group:
    names: list                       # side by side when there are several
    narrow: list = field(default_factory=list)
    role: str = "lead"                # both | lead | rest
    label: str = ""
    thin: bool = False                # few rows: one plain line, in counts and amounts
    stages: list = field(default_factory=list)     # stages with few rows, counted before the rest

    def all_names(self) -> list:
        """Every name, one by one: (column, value)."""
        return Fetch._every(self.names, self.narrow)

    def holds(self, names: list) -> bool:
        return bool(names) and set(names) <= set(self.all_names())

    def about(self, names) -> frozenset:
        """Every name a line of this group is about, when it is about ``names``."""
        return frozenset([*names, *((c, x) for c, v in self.narrow
                                    for x in (v if isinstance(v, tuple) else (v,)))])


class Fetch:
    def __init__(self, st: Settings, facts: Facts, names: Names, topics: Topics,
                 patterns: Patterns | None):
        self.st, self.facts, self.names = st, facts, names
        self.topics, self.patterns = topics, patterns
        self.kinds = {c: i for i, c in enumerate(st.kinds)}

    # -- who the question is about ----------------------------------------------
    @staticmethod
    def _every(names: list, narrow: list) -> list:
        return [(c, x) for c, v in [*names, *narrow] for x in (v if isinstance(v, tuple) else (v,))]

    def _apart(self, every: list) -> bool:
        """Two steps of one ladder, one not inside the other: nothing in common."""
        cols = {c for c, _ in every}
        return any(len(cols & set(lad)) > 1 for lad in self.st.roles.ladders)

    def _few(self, names: list, narrow: list) -> bool:
        return any(self.facts.rows(n, narrow) < self.st.counts["narrow_min_rows"] for n in names)

    def without_small_stage(self, names: list, narrow: list) -> tuple[list, list, list]:
        """(names, narrow, stages left out). A stage that leaves few rows is
        counted on a line of its own, and the question goes on without it:
        "finished" is answered by how many are, not by an empty group."""
        every = self._every(names, narrow)
        stages = [n for n in every if n[0] in self.st.roles.stages]
        rest = [n for n in every if n not in stages]
        if not stages or not rest or self._apart(rest) or not self._few(names, narrow):
            return names, narrow, []
        return *self.names.split_roles(rest), stages

    def groups(self, names: list, narrow: list, stages: list = ()) -> list:
        """All the names together; the leading kind on its own; the rest on
        their own. One group when the question has one kind of name, or none."""
        def group(ns, nw, role):
            return Group(ns, nw, role, self.st.say_group(ns, nw))
        if not narrow:
            return [Group(names, [], "lead", self.st.say_group(names), stages=list(stages))]
        every = self._every(names, narrow)
        first = min((c for c, _ in every), key=self.kinds.get)
        lead = [n for n in every if n[0] == first]
        rest = self.names.split_roles([n for n in every if n[0] != first])
        out = [group(lead, [], "lead"), group(*rest, "rest")]
        if not self._apart(every):
            both = group(names, narrow, "both")
            both.thin = self._few(names, narrow)
            out.insert(0, both)
        out[0].stages = list(stages)
        return out

    # -- facts --------------------------------------------------------------------
    def on_and_off(self, lines: list, units: list) -> tuple[list, list]:
        """(on topic, in the order of the topic's facts; the others)."""
        pos = {u: i for i, u in enumerate(units)}
        on = [ln for ln in lines if (ln.subject, ln.measure) in pos]
        on.sort(key=lambda ln: pos[ln.subject, ln.measure])
        return on, [ln for ln in lines if (ln.subject, ln.measure) not in pos]

    def fact_lines(self, groups: list, topics: list) -> list:
        """At most ``max_facts``, filled in this order: about all the names, on
        topic; about all the names, the others; the leading name, on topic; the
        rest everywhere, on topic. Room left goes to the leading name's others."""
        units, most = self.topics.facts(topics), self.st.counts["max_facts"]
        parts = {}                            # (group, on topic?) -> lines
        for i, g in enumerate(groups):
            if g.thin:
                parts[i, True], parts[i, False] = self.facts.small_lines(
                    g.names, g.narrow, self.topics.chosen(topics)), []
            elif len(groups) == 1 and self._no_place(g.names):
                parts[i, True], parts[i, False] = self.by_turns(g.names, units)
            else:
                parts[i, True], parts[i, False] = self.on_and_off(
                    self.facts.about(g.names, g.narrow), units)
            if g.stages:
                parts[i, True] = self.facts.stage_counts(g.names, g.narrow, g.stages) + parts[i, True]
        role = {g.role: i for i, g in enumerate(groups)}
        order = [(r, on) for r, on in (("both", True), ("both", False), ("lead", True),
                                       ("rest", True), ("lead", False)) if r in role]
        room, keep = most, {}
        for r, on in order:
            keep[r, on] = parts[role[r], on][:room]
            room -= len(keep[r, on])
        out = []
        for g in groups:                      # shown group by group
            for on in (True, False):
                for ln in keep.get((g.role, on), []):
                    ln.group, ln.about = g.label, g.about(g.names)
                    out.append(ln)
        return out

    def _no_place(self, names: list) -> bool:
        return not names or len(names) == 1 and names[0][0] not in self.st.place_columns

    def by_turns(self, names: list, units: list) -> tuple[list, list]:
        """No place to look inside, so the places, years and so on are the news.
        The topic's facts take turns: each one's main line, then each one's most
        uneven split, then the next, so that no fact crowds out another."""
        sc = self.facts.scope(names[0] if names else None)
        mains, off = self.on_and_off(self.facts.lines(sc), units)
        have = {(ln.subject, ln.measure): ln for ln in mains}
        rows = [[*([have[u]] if u in have else []),
                 *self.facts.splits(sc, self.st.subject(u[0]), u[1])] for u in units]
        return [row[i] for i in range(max(map(len, rows), default=0)) for row in rows if i < len(row)], off

    # -- insights -------------------------------------------------------------------
    def matches(self, names: list, narrow: list) -> list:
        """The sets of the question's names, the closest first: all of them,
        then those with more names, and among equals by the order of kinds in
        the settings. Names side by side count as one. All the names together
        always come first; another set that cannot exist is left out."""
        every = self._every(names, narrow)
        by = {c: ns for c in self.st.match_order if (ns := [n for n in every if n[0] == c])}
        sets = ([n for c in cols for n in by[c]]
                for size in range(len(by), 0, -1) for cols in combinations(by, size))
        ok = (ns for i, ns in enumerate(sets) if i == 0 or not self._apart(ns))
        split = [self.names.split_roles(ns) for ns in islice(ok, self.st.counts["max_matches"])]
        return [Group(*s, "match", self.st.say_group(*s)) for s in split] or [Group([], label=self.st.whole)]

    def insight_lines(self, matches: list, topics: list, facts: list, about: list = (), subject=None) -> list:
        """At most ``max_insights``. ``about``: the names that the subject of
        the question was read as. A match that holds them is in the order of
        the engine's score; in the others the subject's vector has a say, when
        there is one. A finding told by a match is not told again by a part of it."""
        if not self.patterns:
            return []
        p, twins = self.patterns, self.names.twins
        ms, cs = self.topics.measures(topics), self.topics.columns(topics)
        order = self.st.match_order.index
        lead = min((c for c, _ in matches[0].all_names()), key=order, default=None)
        out, told = [], []
        for g in matches:
            mine = set(g.all_names())
            used = set().union(*[fids for names, fids in told if mine < names])
            if g.names:
                values = [self._values(x) for x in g.narrow]
                pools = [p.without(p.about_all(twins(n), values), used) for n in g.names]
            else:                             # the whole table, and the topic's measures
                pools = [p.merged([WHOLE] + [("measure", m) for m in sorted(ms)])]
            told.append((mine, set().union(*[x["fids"] for pool in pools for x in pool])))
            only_on = lead is not None and lead not in {c for c, _ in mine}
            out.append((g, pools, only_on, None if g.holds(about) else subject))
        return p.lines(out, ms, cs, self.topics.is_general(topics), self.facts, facts)

    def _values(self, name) -> list:
        """The twins of each value of a narrowing name."""
        c, v = name
        return [self.names.twins((c, x)) for x in (v if isinstance(v, tuple) else (v,))]
