"""Matching the words the model copied to real names. The model never decides
what a name means: code does, from the values of the table and the aliases.
"""
from __future__ import annotations

import difflib

import numpy as np

from .settings import Settings, norm
from .table import Table


class Names:
    def __init__(self, table: Table, st: Settings):
        self.t, self.st = table, st
        self.index = {}                       # words -> [(column, value)]
        self.kind_words = {}                  # word -> column
        for col, k in st.kinds.items():
            if not k.name or col not in table.values:
                continue
            for word in [k.one, k.many, *k.also, *(a + "s" for a in k.also)]:
                self.kind_words[norm(word)] = col
            nr = st.not_recorded(col)
            for v in table.values[col]:
                if v in nr:
                    continue
                for word in {v, st.say(col, v)}:
                    self._add(word, (col, v))
        for a in st.aliases:
            if a["value"] in table.pos.get(a["column"], {}):
                for word in a["words"]:
                    self._add(word, (a["column"], a["value"]))

    def _add(self, word, name):
        lst = self.index.setdefault(norm(word), [])
        if name not in lst:
            lst.append(name)

    def twins(self, name) -> list:
        """Names that cover exactly the same rows, the given one first."""
        m = self.t.where([name])
        out = [name]
        for col in self.t.values:
            c = np.unique(self.t.codes[col][m])
            if len(c) == 1 and c[0] >= 0:
                other = (col, self.t.values[col][c[0]])
                if other != name and np.array_equal(self.t.where([other]), m):
                    out.append(other)
        return out

    def _candidates(self, words: str) -> tuple[list, str | None]:
        """(names, the kind word said with them)."""
        n = norm(words)
        if n in self.index:
            return self.index[n], None
        toks = n.split()
        for kw in sorted(self.kind_words, key=len, reverse=True):
            k = kw.split()
            for rest in (toks[:-len(k)] if toks[-len(k):] == k else None,
                         toks[len(k):] if toks[:len(k)] == k else None):
                if rest:
                    got = self.index.get(" ".join(rest))
                    if got:
                        return got, kw
        close = difflib.get_close_matches(n, list(self.index), n=1, cutoff=0.85)
        return (self.index[close[0]] if close else []), None

    def _kind_near(self, words: str, question: str):
        """A kind word said right beside the name in the question."""
        q, n = f" {norm(question)} ", norm(words)
        for kw, col in sorted(self.kind_words.items(), key=lambda x: -len(x[0])):
            if f" {n} {kw} " in q or f" {kw} {n} " in q:
                return kw
        # "A and B towns": a plural kind word covers every name in the list
        for col, k in self.st.kinds.items():
            if k.name and f" {n} " in q and f" {norm(k.many)} " in q.split(f" {n} ", 1)[1] + " ":
                return norm(k.many)
        return None

    def match(self, copied: list, question: str) -> dict:
        """Returns names (one per copied word), words not matched, and clashes
        that the live service would turn into a question to the user."""
        out, missed, clashes = [], [], []
        order = {c: i for i, c in enumerate(self.st.kinds)}
        for words in copied:
            cands, kw = self._candidates(words)
            if not cands:
                if norm(words) not in self.kind_words:
                    missed.append(words)
                continue
            kw = kw or self._kind_near(words, question)
            if kw:
                said = [c for c in cands if c[0] == self.kind_words[kw]]
                cands = said or cands
            cands = sorted(cands, key=lambda c: order.get(c[0], 99))
            if len(cands) > 1:
                first = self.t.where([cands[0]])
                if any(not np.array_equal(first, self.t.where([c])) for c in cands[1:]):
                    clashes.append(dict(words=words, could_be=[list(c) for c in cands]))
            if cands[0] not in out:
                out.append(cands[0])
        return dict(names=out, missed=missed, clashes=clashes)

    def split_roles(self, names: list) -> tuple[list, list]:
        """(the names the answer is about, parts named inside them). Names on
        the same column stand side by side; a name of another kind is a part."""
        if not names:
            return [], []
        main = [n for n in names if n[0] == names[0][0]]
        return main, [n for n in names if n[0] != names[0][0]]
