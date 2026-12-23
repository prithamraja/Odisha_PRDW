"""Part 2: one list. Facts and patterns together, numbered 1 to N. The model
sees the numbers; code keeps the table from number to line."""
from __future__ import annotations

from .settings import Settings

HEADINGS = ("Facts", "Patterns")


def order(facts: list, patterns: list, on_topic: list) -> list:
    """On-topic lines first inside each heading; off-topic lines are never
    removed, because a wrong topic must not lose a fact."""
    pos = {k: i for i, k in enumerate(on_topic)}
    def key(ix):
        i, ln = ix
        on = ln.subject in pos
        # a subject's main line comes before its other lines
        return (not on, pos.get(ln.subject, 0) if on else 0, not ln.main if on else False,
                ln.order if on and not ln.main else 0.0, i)
    f = [ln for _, ln in sorted(enumerate(facts), key=key)]
    return f + patterns                       # patterns come ready ordered


def number(lines: list) -> str:
    out, head = [], None
    for i, ln in enumerate(lines, 1):
        if ln.heading != head:
            head = ln.heading
            out.append(("" if i == 1 else "\n") + head)
        out.append(f"{i}. {ln.text}")
    return "\n".join(out)


class Topics:
    """The numbered topics a question is read into, and the facts behind them."""

    def __init__(self, st: Settings):
        self.st = st
        self.items = [(t.key, t.name) for t in st.topics]
        self.general = next(i for i, t in enumerate(st.topics, 1) if t.general)

    def numbered(self) -> str:
        return "\n".join(f"{i}. {n}" for i, (_, n) in enumerate(self.items, 1))

    def chosen(self, numbers: list) -> list:
        return [self.st.topics[i - 1] for i in numbers if 1 <= i <= len(self.items)]

    def is_general(self, numbers: list) -> bool:
        return any(t.general for t in self.chosen(numbers))

    def facts(self, numbers: list) -> list:
        """The facts of the chosen topics, each once, as (subject key, measure).
        Several topics take turns, so that none hides behind another."""
        ts, out = [t.facts for t in self.chosen(numbers)], []
        for i in range(max(map(len, ts), default=0)):
            for fs in ts:
                for f in fs[i:i + 1]:
                    ms = self.st.subject(f[0]).own_measures()
                    out += [(f[0], m) for m in ([f[1]] if f[1] else ms or [None])]
        return list(dict.fromkeys(out))

    def subjects(self, numbers: list) -> list:
        return list(dict.fromkeys(k for k, _ in self.facts(numbers)))

    def measures(self, numbers: list) -> set:
        """Every measure that belongs to one of the facts."""
        out = set()
        for k, m in self.facts(numbers):
            s = self.st.subject(k)
            out |= {m} if m and len(s.own_measures()) > 1 else set(s.topic_measures())
            if s.kind == "count":
                out.add(self.st.roles.count_measure)
        return out

    def columns(self, numbers: list) -> set:
        """Every column that belongs to one of the facts."""
        ss = [self.st.subject(k) for k, _ in self.facts(numbers)]
        return {c for s in ss for c in [*s.groupings, *([s.column] if s.column else [])]}
