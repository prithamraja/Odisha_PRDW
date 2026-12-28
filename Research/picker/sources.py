"""Where each figure of an answer comes from.

The writer copies its figures from the points. So every figure of the answer
stands in at least one line of the points, and code can find it there: the same
figure, in the line whose words fit the words around it best. No model is asked.
A link shows where a number came from. It does not prove the sentence right.
"""
from __future__ import annotations

import math
import re
from collections import Counter
from dataclasses import dataclass, field

from . import handover, writer

ENDS = "highest|lowest|largest|smallest"
SMALL = set("the of and to in for on at by is it an as or are was with from its that this than be has have they their them one".split())
SAME = str.maketrans("\u2010\u2011\u2012\u2013\u2014\u2212\u00a0\u202f\u2009", "------   ")     # one sign for one, so places stay
MARKS = re.compile(r"^[ \t]*\[(\d+(?:, ?\d+)*)\][ \t]*$")                 # the numbers under a section
JOINS = re.compile(r"\W*(?:(?:or|the|is|also|of|its|all)\b\W*)*")            # "4 of 6", "Rs 40, or 39%, the 2nd largest"
AMONG = re.compile(r"(?: [a-z]+){0,3} (?:of|among)(?: the| all)? ")       # "the 2nd largest share of the 9 towns"
RULE = re.compile(r"^\s*\|?\s*:?-+:?\s*(\|\s*:?-+:?\s*)*\|?\s*$")         # the line under a table's head


@dataclass
class Source:
    """One line that the writer was given."""
    point: int                        # 0: what the answer covers
    line: int                         # 0: the point itself; from 1: its detail
    text: str
    shows: list = field(default_factory=list)      # the addresses of what it shows
    splits: list = field(default_factory=list)     # {subject, measure, by, where} of each split it tells

    @property
    def key(self) -> str:
        return f"{self.point}-{self.line}"


@dataclass
class Link:
    row: int                          # the line of the answer
    start: int
    end: int
    figure: tuple                     # what it says
    source: Source
    at: int                           # which part of the source's line holds the figure
    part: str                         # that part
    label: tuple                      # what the line says it is about
    said: str                         # the figure, as the answer has it
    prose: bool                       # in a sentence or a bullet, not in a table or a heading


def given(picker, r) -> list:
    """Every line the writer got, as it got it."""
    rows = picker.st.rows.many
    said = [*(writer.covers(picker, *x) for x in writer.who(r)), writer.own_words(picker, "whole_note")]
    out = [Source(0, k, t) for k, t in enumerate(said) if t]
    for k, lines in enumerate(handover.told(r, picker.st.judge["handover_tokens"]), 1):
        out += [Source(k, n, writer.as_shares(x["text"], rows), x["shows"], splits(picker, x)) for n, x in enumerate(lines)]
    return out


def splits(picker, line: dict) -> list:
    """The splits a line tells: one measure, cut one way, for one slice of the
    table. A line of facts has them in its addresses, a pattern's own are given.
    Shares of a rate and missing records are no parts of an amount."""
    st, out = picker.st, []
    for a in line["shows"]:
        s = st.subject(a["subject"]) if "subject" in a else None
        by = s and (s.column if "stage" in a else a.get("grouping"))
        if not by or s.kind == "blanks" or a.get("what") == "rate":
            continue
        where = [a["name"]] if a["name"] else []
        x = dict(subject=None if s.kind == "stages" else s.key, measure=a.get("measure") or picker.t.count, by=by,
                 where=where + a.get("part", []))
        if x not in out:
            out.append(x)
    return out + [dict(x, subject=None) for x in [*line.get("splits", ()), line.get("split")] if x]


class Reader:
    """Finds the figures and the telling words of a text. A number that is part
    of a name ("Zone 6", "2021-2022") is no figure. The names are the table's."""

    def __init__(self, st, table):
        names, short = set(), set()
        for col, values in table.values.items():
            for form in {f.translate(SAME) for v in values for f in (st.say(col, v), str(v).strip())}:
                if re.search(r"\d", form):
                    names.add(form)
                    short |= {*re.findall(r"\b[A-Z][a-z]+ \d[\d,]*(?!\S)", form),
                              *re.findall(r"(?<![\d,])\d[\d,]* (?:to|and) (?:\d[\d,]*|[a-z]+)", form),
                              *(f"{a}-{b[2:]}" for a, b in re.findall(r"\b(\d{4})-(\d{4})\b", form))}

        def loose(n):
            return re.escape(n).replace(r"\ to\ ", r"(?:\ to\ |-to-|\ ?-\ ?|\ and\ )")
        longest = dict(key=lambda n: (-len(n), n))
        every = [loose(n) for n in sorted(names | short, **longest)]
        every += [rf"{re.escape(x)}s \d+(?:(?:, (?:and )?| and )\d+(?![\d%]))*"            # "Zones 4 and 6"
                  for x in sorted({n.split()[0] for n in short if re.fullmatch(r"[A-Z][a-z]+ \d+", n)})]
        self.names = re.compile(r"(?<![\w.,])(?:%s)(?!\w|,\d)" % "|".join(every), re.I) if every else None
        self.short = [(n.lower(), re.compile(rf"(?<![\w,]){re.escape(n)}(?!\w|,\d)", re.I))
                      for n in sorted(short | {n for n in names if len(n) < 12}, **longest)]
        pre = re.escape(st.money.get("prefix", "").strip())
        unit = "|".join(re.escape(s["word"]) for s in st.money.get("steps", []))
        self.unit = re.compile(rf"\b({unit})\b", re.I) if unit else None
        self.figure = re.compile(
            r"(?:\b(?P<edge>under|over|less than|more than) )?(?<![\w.,-])(?P<share>\d+(?:\.\d+)?) ?(?:%|per ?cent\b)"
            rf"|(?<![\w.,-])(?P<rank>\d+)(?:st|nd|rd|th) (?P<end>{ENDS})\b"
            rf"|(?:(?P<pre>{pre or '(?!)'}) ?|(?<![\w.,-]))(?P<num>\d[\d,]*(?:\.\d+)?)(?: ?(?P<unit>{unit or '(?!)'})\b)?"
            r"(?!\w|[.,-]\d)", re.I)

    def figures(self, text: str, unit: str = "") -> list:
        """[(start, end, what it says)]. ``unit``: what the bare numbers are in,
        where that is said once for a whole column of a table."""
        text, out, at = text.translate(SAME), [], 0
        shut = [m.span() for m in self.names.finditer(text)] if self.names else []
        while m := self.figure.search(text, at):
            name = next((s for s in shut if s[0] < m.end() and m.start() < s[1]), None)
            at = max(m.end(), name[1] if name else 0)
            if not name:
                end = m.end() - len(m[0]) + len(m[0].rstrip(", "))
                out.append((m.start(), end, self._says(m, unit)))
        return out

    @staticmethod
    def _says(m, unit) -> tuple:
        if m["rank"]:
            return "rank", int(m["rank"]), m["end"].lower()
        if m["share"]:
            edge = (m["edge"] or "").lower()
            return "share", float(m["share"]), {"less than": "under", "more than": "over"}.get(edge, edge)
        x, own = float(m["num"].replace(",", "")), (m["unit"] or "").lower() or unit
        return ("money", x, own) if own or m["pre"] else ("number", x, "")

    def words(self, text: str) -> set:
        """The telling words: a name with a number is one, any other is its stem."""
        text = text.translate(SAME)
        out = {n for n, found in self.short if found.search(text)}
        for x in re.findall(r"[^\W\d_][^\W\d_'’]+", text.lower()):
            if x not in SMALL:
                out.add(stem(x))
        return out


def stem(x: str) -> str:
    """One form for "party" and "parties", "plan" and "planned", "lent" and "lending"."""
    if len(x) > 4:
        x = re.sub(r"ies$", "y", x)
        x = re.sub(r"(?<=[sxz])es$|(?<=[cs]h)es$|(?<!s)s$", "", x)
        x = re.sub(r"([^aeiouls])\1$", r"\1", y) if (y := re.sub(r"(?:ing|ed)$", "", x)) != x else x
        x = x[:-1] if len(x) > 4 and x.endswith("e") else x
    return re.sub(r"^(.{1,2})ent$", r"\1end", x)


# ---- the lines, cut into the parts that hold one name's figures ------------------------
def parts(reader: Reader, text: str, detail: bool = True) -> list:
    """[(the part, the same without its figures, its labels, its figures)]: "Zone:
    Zone 1 40 (39%), Zone 2 35 (35%)" has two, with the label "Zone". A label
    holds until the next one. The first one of a line of detail holds to its end.
    Nothing is cut inside brackets."""
    out, first, label, at = [], "", "", 0
    figures = reader.figures(text)
    cuts = [(m.start(), m.end(), m[0]) for m in re.finditer(r"; |\. |, |: ", text)
            if text.count("(", 0, m.start()) == text.count(")", 0, m.start())
            and (m[0] != ", " or re.search(r"[)%\d]$", text[:m.start()]))]
    for a, b, sign in [*cuts, (len(text), len(text), "")]:
        if sign == ": ":
            label = text[at:a]
            first = first or (label if detail else "")
        elif at < a:
            own = [z for z in figures if at <= z[0] < a]
            bare = "".join(c for i, c in enumerate(text[at:a], at) if not any(x <= i < y for x, y, _ in own))
            out.append((text[at:a], bare, tuple(dict.fromkeys(x for x in (first, label) if x)), {f for *_, f in own}))
        at = b
    return out


class Finder:
    """The parts of every line, by the figures they hold, with what each word is
    worth: a word that stands in few parts says more than one that most have."""

    def __init__(self, reader: Reader, sources: list):
        self.by_figure, self.count, self.n = {}, Counter(), 0
        title = {s.point: re.split(r"[:.]", s.text)[0] for s in sources if not s.line}
        name = {k: reader.words(re.sub(r"^\[[^]]*\] ", "", t)) for k, t in title.items()}       # without whose it is
        title = {k: reader.words(t) for k, t in title.items()}
        for s in sources:
            cut = parts(reader, s.text, detail=s.line > 0)
            line = {f for *_, own in cut for f in own}
            for k, (text, bare, label, own) in enumerate(cut):
                words = reader.words(bare)
                part = dict(source=s, at=k, text=text, words=words, said=label, label=reader.words(" ".join(label)) - words,
                            title=title.get(s.point, set()), name=name.get(s.point, set()), figures=own, line=line)
                self.n += 1
                self.count.update(words | part["label"])
                for f in own:
                    self.by_figure.setdefault(f, []).append(part)

    def _worth(self, words) -> float:
        return sum(math.log(1 + self.n / (1 + self.count[x])) for x in words)

    def _fit(self, words, near) -> float:
        """How much of what the words say is said near the figure: 0 to 1."""
        return self._worth(words & near) / self._worth(words) if words else 0.5

    def find(self, figure, near, wide, far, beside, joined, points, top=()) -> dict | None:
        """The part that a figure comes from. ``near``, ``wide``, ``far``: the
        words next to it, those of its sentence, and those before that and in its
        heading. ``beside``: the other figures of the sentence. ``joined``: those
        said of the same thing, as in "Rs 40 (39%)". ``points``: the numbers of
        its section. ``top``: the head of its column, in a table."""
        known, top = ({x for x in words if self.count[x]} for words in (near, top))

        def score(part):
            s, about = part["source"], self._fit(part["words"], wide | far)
            return (3 * self._fit(part["words"], near) + 1.5 * self._fit(part["words"], wide) + about
                    + 2 * self._fit(known, part["words"] | part["label"] | part["title"])
                    - (0 if about else 1.5)                               # of something that is not named here
                    + 2 * self._fit(part["label"], wide) + self._fit(part["label"], wide | far)
                    + 1.5 * self._fit(part["title"], wide | far) + self._fit(part["name"], wide)
                    + (2 * self._fit(top, part["words"] | part["label"] | part["title"]) if top else 0)
                    + (1.5 if s.point in points else 0)
                    + min(len(part["figures"] & beside), 2) + 2 * len(part["figures"] & joined)
                    + 0.5 * min(len(part["line"] & beside), 3))
        return min(self.by_figure.get(figure, ()), default=None,
                   key=lambda x: (-round(score(x), 6), x["source"].point, x["source"].line, x["at"]))


# ---- the answer, line by line ---------------------------------------------------------
def rows(tagged: str) -> list:
    """[(a line of the answer, the numbers of its section's points)], without the
    lines that hold those numbers."""
    out, start = [], 0

    def close():
        while out and not out[-1][0].strip():
            out.pop()
    for line in tagged.strip().split("\n"):
        if m := MARKS.match(line):
            close()
            out[start:] = [(t, [int(x) for x in m[1].split(",")]) for t, _ in out[start:]]
            start = len(out)
            continue
        if line.startswith("#"):
            start = len(out)
        out.append((line, []))
    close()
    return out


def cells(line: str) -> list:
    """[(start, end)] of the cells of a table's row."""
    line = line.rstrip()
    edges = [m.start() for m in re.finditer(r"(?<!\\)\|", line)]
    if not line.lstrip().startswith("|"):
        edges.insert(0, -1)
    if not line.endswith("|"):
        edges.append(len(line))
    return [(a + 1, b) for a, b in zip(edges, edges[1:])]


def links(reader: Reader, sources: list, text: list) -> list:
    """A Link for each figure of the answer (``rows``) that stands in a line of
    the points. A figure that stands in none has no link."""
    finder, out = Finder(reader, sources), []
    used = {i for _, ids in text for i in ids}
    heading, before, head = "", "", None

    def add(row, a, b, said, figure, near, wide, far, beside, joined, ids, prose, top=()):
        part = finder.find(figure, near, near | wide, far, beside - {figure}, joined - {figure}, set(ids) or {0} | used, top)
        if part:
            out.append(Link(row, a, b, figure, part["source"], part["at"], part["text"], part["said"], said, prose))

    for n, (line, ids) in enumerate(text):
        if line.startswith("#"):
            heading, before = line, ""
        if "|" not in line:
            head = None
        elif n + 1 < len(text) and "|" in text[n + 1][0] and RULE.match(text[n + 1][0]):
            head = [line[a:b] for a, b in cells(line)]
            continue
        if head and RULE.match(line):
            continue
        far = reader.words(f"{heading} {before[-300:]}")
        if head:                              # a row says what it is about in its first cell, a column in its head
            spans = cells(line)
            tops = [*head, *[""] * len(spans)]
            units = [m[1].lower() if reader.unit and (m := reader.unit.search(h)) else "" for h in tops]
            found = [[(a + x, a + y, f) for x, y, f in reader.figures(line[a:b], u)] for (a, b), u in zip(spans, units)]
            every = {f for cell in found for *_, f in cell}
            for c, cell in enumerate(found):
                here = f"{line[slice(*spans[0])]} {tops[c]} {line[slice(*spans[c])]}"
                for a, b, f in cell:
                    add(n, a, b, line[a:b], f, reader.words(here), reader.words(f"{line} {tops[0]}"), far, every,
                        {g for *_, g in cell}, ids, False, reader.words(tops[c]))
            continue
        at = 0
        for end in re.finditer(r"(?<=[.!?:;])[*\"”)]*\s+(?=\S)|$", line):
            said, start, at = line[at:end.start()], at, end.end()
            found, wide = reader.figures(said), reader.words(said)
            # which of them are said of the same thing as the one before
            bound = [False, *(bool(JOINS.fullmatch(said[x[1]:y[0]]) or x[2][0] == "rank" and AMONG.fullmatch(said[x[1]:y[0]]))
                             for x, y in zip(found, found[1:])), False]
            near = set()
            for k, (a, b, f) in enumerate(found):
                left, right = said[found[k - 1][1] if k else 0:a], said[b:found[k + 1][0] if k + 1 < len(found) else None]
                near = ((near if bound[k] else set()) | reader.words(re.split(r"[,;] ", left)[-1] if k else left)
                        | reader.words(re.split(r"[,;] ", right)[0]))
                joined = {found[j][2] for j, on in ((k - 1, bound[k]), (k + 1, bound[k + 1])) if on}
                add(n, start + a, start + b, said[a:b], f, near, wide, far | reader.words(before[-300:]),
                    {g for *_, g in found}, joined, ids, not line.startswith("#"))
            before += " " + said
    return out
