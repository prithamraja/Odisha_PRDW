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
    """The numbered topic list of Call 1."""

    def __init__(self, st: Settings):
        self.st = st
        self.items = [(s.key, s.name) for s in st.subjects] + \
                     [(t["key"], t["name"]) for t in st.topics_elsewhere]
        self.general = len(self.items) + 1

    def numbered(self) -> str:
        return "\n".join(f"{i}. {n}" for i, (_, n) in enumerate(self.items, 1))

    def subjects(self, numbers: list) -> list:
        """Topic numbers -> subject keys that have plain facts, in order."""
        keys = [self.items[i - 1][0] for i in numbers if 1 <= i < self.general]
        have = {s.key for s in self.st.subjects}
        return [k for k in keys if k in have]
