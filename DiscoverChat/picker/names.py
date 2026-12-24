"""From the words of a question to real names. The model may correct a spelling
or turn an everyday word into a name, but code has the last word: a name that is
not in the table is never accepted, and a name typed exactly is never changed.
Places are too many to list for the model, so with a ``place_cutoff`` in the
settings they are looked up here by spelling, among the names of places only.
"""
from __future__ import annotations

import difflib
import unicodedata

import numpy as np

from .settings import Settings, norm
from .table import Table


def in_other_script(words: str, question: str) -> bool:
    """Whether words in another script than Latin stand in the question. There
    an ending may be joined to the name, so the start of a word is enough."""
    def whole(s):                             # vowel signs belong to the word
        s = unicodedata.normalize("NFC", s.casefold())
        return " ".join("".join(c if unicodedata.category(c)[0] in "LMN" else " " for c in s).split())
    w = whole(words)
    return any(c.isalpha() and not unicodedata.name(c, "").startswith("LATIN") for c in w) \
        and f" {w}" in f" {whole(question)}"


class Names:
    def __init__(self, table: Table, st: Settings):
        self.t, self.st = table, st
        self.index = {}                       # words -> [(column, value)]
        self.places = {}                      # the same for places, with no kind word beside the name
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
                if col in st.place_columns:
                    for word in {v, k.words.get(v, v)}:
                        self._add(word, (col, v), self.places)
        for a in st.aliases:
            if a["value"] in table.pos.get(a["column"], {}):
                for word in a["words"]:
                    self._add(word, (a["column"], a["value"]))
                    if a["column"] in st.place_columns:
                        self._add(word, (a["column"], a["value"]), self.places)
        # what a name looks like when it comes back with its hint
        self.hinted = sorted(((k.words.get(v, v), h) for k in st.kinds.values()
                              for v, h in k.hints.items()), key=lambda x: -len(x[0]))

    def _add(self, word, name, index=None):
        lst = (self.index if index is None else index).setdefault(norm(word), [])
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

    # -- what the model is shown ----------------------------------------------
    def short_lists(self, explained=False) -> str:
        """The names of every kind short enough to show, in the order that
        decides between two kinds. No "not recorded" label, no bare code.
        ``explained``: a kind with hints has one name a line, each with its own."""
        out = []
        for col in self.st.match_order:
            k = self.st.kinds[col]
            if not k.listed or col not in self.t.values:
                continue
            vs = [(k.words.get(v, v.strip()), k.hints.get(v)) for v in self.t.values[col]
                  if v not in self.st.not_recorded(col) and not self.st.is_code(col, v)]
            if explained and any(h for _, h in vs):
                out.append("\n".join([f"{k.one}:"] + [f"- {v}" + (f": {h}" if h else "") for v, h in vs]))
            elif vs:
                out.append(f"{k.one}: {'; '.join(v for v, _ in vs)}")
        return "\n".join(out)

    def explained_kinds(self) -> list:
        """The kinds that ``short_lists`` explains, in words."""
        return [k.one for k in (self.st.kinds[c] for c in self.st.match_order)
                if k.listed and any(v in k.hints for v in self.t.values.get(k.column, []))]

    def _bare(self, name: str) -> str:
        """The name alone, when the model gives it with words of its hint."""
        n = norm(name)
        if n in self.index:
            return name
        for v, hint in self.hinted:
            if n.startswith(norm(v) + " ") and set(n[len(norm(v)):].split()) <= set(norm(hint).split()):
                return v
        return name

    # -- finding a name ---------------------------------------------------------
    def _exact(self, words: str) -> tuple[list, str | None]:
        """(names written exactly so, the kind word said with them)."""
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
        return [], None

    def _close(self, words: str) -> tuple[list, str | None]:
        got, kw = self._exact(words)
        if got:
            return got, kw
        close = difflib.get_close_matches(norm(words), list(self.index), n=1, cutoff=0.85)
        return (self.index[close[0]] if close else []), None

    def _closest_place(self, words: str) -> list:
        """The place names nearest in spelling, when they are near enough, and
        more than one when several are equally near. Names alone are compared:
        a word such as "town" on both sides would make any two look alike."""
        n = norm(words)
        for kw in sorted((k for k, c in self.kind_words.items() if c in self.st.place_columns), key=len, reverse=True):
            bare = n.removesuffix(f" {kw}").removeprefix(f"{kw} ")
            if bare != n:
                n = bare
                break
        best, got, m = self.st.place_cutoff, [], difflib.SequenceMatcher()
        m.set_seq2(n)
        for word, names in self.places.items():
            m.set_seq1(word)
            if m.real_quick_ratio() < best or m.quick_ratio() < best:
                continue
            near = m.ratio()
            if near > best:
                best, got = near, []
            if near == best:
                got = got + names
        return got

    def _kind_near(self, words: str, question: str):
        """A kind word said with the name, or right beside it in the question."""
        q, n = f" {norm(question)} ", norm(words)
        for kw in sorted(self.kind_words, key=len, reverse=True):
            if f" {n} {kw} " in q or f" {kw} {n} " in q \
                    or n.endswith(f" {kw}") or n.startswith(f"{kw} "):
                return kw
        # "A and B towns": a plural kind word covers every name in the list
        for col, k in self.st.kinds.items():
            if k.name and f" {n} " in q and f" {norm(k.many)} " in q.split(f" {n} ", 1)[1] + " ":
                return norm(k.many)
        return None

    def _find(self, words, kind, name):
        """(names, the kind word said, how they were found). First the words
        as typed; then the model's name in the model's kind; then a close
        spelling of the model's name, and of the words."""
        got, kw = self._exact(words)
        if got:
            return got, kw, "typed"
        col = self.kind_words.get(norm(kind)) if kind else None
        if name:
            got = [c for c in self._exact(name)[0] if c[0] == col]
            if got:
                return got, None, "the model's name"
        if self.st.place_cutoff and (not kind or col in self.st.place_columns):
            if name and not kind:             # written as in our records, whatever its kind
                got, kw = self._exact(name)
                if got:
                    return got, kw, "close to the model's name"
            for what, how in ((name, "close to the model's name"), (words, "close to the words")):
                got = self._closest_place(what) if what else []
                if got:
                    return got, None, how
            return [], None, "not in our records"
        for what, how in ((name, "close to the model's name"), (words, "close to the words")):
            got, kw = self._close(what) if what else ([], None)
            if got:
                return got, kw, how           # the kind is the question's to say
        return [], None, "not in our records"

    def read(self, items: list, question: str) -> dict:
        """items: {words, kind, name} as the model gave them. Returns the names,
        the words not matched, the clashes that the live service would turn into
        a question to the user, and how each one was read (for the log)."""
        rank = {c: i for i, c in enumerate(self.st.match_order)}
        by_words, missed, clashes, how = {}, [], [], []
        q = f" {norm(question)} "
        for it in items:
            words, kind, name = (str(it.get(k) or "").strip() for k in ("words", "kind", "name"))
            note = dict(words=words, kind=kind, name=name, read=None)
            n, name = norm(words), self._bare(name)
            if not n or f" {n} " not in q and not (self.st.place_cutoff and in_other_script(words, question)):
                how.append(dict(note, how="words not in the question"))
                continue
            cands, kw, way = self._find(words, kind, name)
            if not cands:
                if n not in self.kind_words:           # "towns" is a kind, not a lost name
                    missed.append(words)
                    how.append(dict(note, how=way))
                continue
            kw = kw or self._kind_near(words, question)
            if kw:                            # the question's kind goes before the model's
                same = self._exact(name)[0] if self.st.place_cutoff and way == "the model's name" else cands
                cands = [c for c in same if c[0] == self.kind_words[kw]] or cands
            cands = sorted(cands, key=lambda c: rank.get(c[0], 99))
            if len(cands) > 1:
                first = self.t.where([cands[0]])
                if any(not np.array_equal(first, self.t.where([c])) for c in cands[1:]):
                    clashes.append(dict(words=words, could_be=[list(c) for c in cands]))
            how.append(dict(note, read=list(cands[0]), how=way))
            # the same words given twice: the kind earlier in the order wins
            old = by_words.get(n)
            if old is None or rank.get(cands[0][0], 99) < rank.get(old[0], 99):
                by_words[n] = cands[0]
        return dict(names=list(dict.fromkeys(by_words.values())), missed=missed,
                    clashes=clashes, how=how)

    def match(self, copied: list, question: str) -> dict:
        """The same, for bare words copied from the question."""
        return self.read([dict(words=x) for x in copied], question)

    # -- which name does what ---------------------------------------------------
    def split_roles(self, names: list) -> tuple[list, list]:
        """(the names the answer is about, the names that narrow them), whatever
        the order in the question. The kind that comes first in the settings
        leads: a place before a subject. Several names of one kind stand side by
        side, so if only a later kind has several, that kind leads instead."""
        by = {}
        for c in self.st.kinds:
            vs = [n for n in names if n[0] == c]
            if vs:
                by[c] = vs
        for wide in list(by):                 # a town's own county adds nothing to the town
            for c in by:
                if c != wide and any(wide in lad[:lad.index(c)] for lad in self.st.roles.ladders if c in lad):
                    by[wide] = [n for n in by[wide]
                                if not any(self.t.where([m]).sum() == self.t.where([m, n]).sum()
                                           for m in by[c])]
        by = {c: vs for c, vs in by.items() if vs}
        if not by:
            return [], []
        lead = next(iter(by))
        if len(by[lead]) == 1:
            lead = next((c for c in by if len(by[c]) > 1), lead)
        narrow = [vs[0] if len(vs) == 1 else (c, tuple(v for _, v in vs))
                  for c, vs in by.items() if c != lead]
        return by[lead], narrow
