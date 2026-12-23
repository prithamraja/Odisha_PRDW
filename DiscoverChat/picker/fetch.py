"""Fetch the material for a question: facts and insights about all its names
together, then about the leading name, then about the others everywhere.

"Heart care in Easton" opens with heart care in Easton, widens to Easton, then
to heart care in all towns. Each group has its own heading, so that a reader
never takes one for another.
"""
from __future__ import annotations

from dataclasses import dataclass, field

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
                    ln.group = g.label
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
    def insight_lines(self, groups: list, topics: list, facts: list) -> list:
        """At most ``max_insights``, in this order: about all the names; the
        leading name's, on topic, then its others; the rest's, on topic."""
        if not self.patterns:
            return []
        p, twins = self.patterns, self.names.twins
        ms, cs = self.topics.measures(topics), self.topics.columns(topics)
        everything = self.topics.is_general(topics)
        role = {g.role: g for g in groups}
        stages, used = [], set()
        if "both" in role:
            g = role["both"]
            pools = [p.about_all(twins(n), [self._values(x) for x in g.narrow]) for n in g.names]
            stages += [(g, pools, None)]
            used = set().union(*[x["fids"] for pool in pools for x in pool])
        g = role["lead"]
        if g.names:
            pools = [p.without(p.merged(twins(n)), used) for n in g.names]
        else:                                 # the whole table, and the topic's measures
            pools = [p.merged([WHOLE] + [("measure", m) for m in sorted(ms)])]
        stages += [(g, pools, True), (g, pools, False)]
        if "rest" in role:
            g = role["rest"]
            pools = [p.about_all(twins(n), [self._values(x) for x in g.narrow]) for n in g.names]
            stages += [(g, [p.without(x, used) for x in pools], True)]
        return p.lines(stages, ms, cs, everything, self.facts, facts)

    def _values(self, name) -> list:
        """The twins of each value of a narrowing name."""
        c, v = name
        return [self.names.twins((c, x)) for x in (v if isinstance(v, tuple) else (v,))]

    # -- the list ---------------------------------------------------------------------
    def build(self, names: list, narrow: list, topics: list, stages: list = ()) -> list:
        groups = self.groups(names, narrow, stages)
        facts = self.fact_lines(groups, topics)
        return facts + self.insight_lines(groups, topics, facts)
