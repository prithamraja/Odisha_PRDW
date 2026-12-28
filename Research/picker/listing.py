"""The list the judge reads: facts, then insights, numbered 1 to N under their
headings. The model sees the numbers; code keeps the table from number to line,
so the writer's text of a line has the same number."""
from __future__ import annotations

from . import words as w
from .settings import Settings


def number(lines: list) -> str:
    out, head = [], None
    for i, ln in enumerate(lines, 1):
        h = f"{ln.heading}: {w.cap(ln.group)}" if ln.group else ln.heading
        if h != head:
            head = h
            out.append(("" if i == 1 else "\n") + head)
        out.append(f"{i}. {ln.judge_text or ln.text}")
    return "\n".join(out)


class Topics:
    """The numbered topics a question is read into, and the facts behind them."""

    def __init__(self, st: Settings):
        self.st = st
        self.items = [(t.key, t.name) for t in st.topics]
        self.general = next(i for i, t in enumerate(st.topics, 1) if t.general)

    def numbered(self, explained=False) -> str:
        """One topic a line; ``explained`` adds what it means, where the settings say."""
        return "\n".join(f"{i}. {t.name}" + (f": {t.meaning}" if explained and t.meaning else "")
                         for i, t in enumerate(self.st.topics, 1))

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
