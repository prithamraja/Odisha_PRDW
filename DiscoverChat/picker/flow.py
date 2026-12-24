"""One question from start to answer: small calls with code between.

``ask(call, prompt, schema)`` returns the model's reply as text; a call with no
schema wants plain text. Pass None to
run code only (arm A): the first lines of the list in list order.
``embed(text)`` returns the vector of the question's subject. Pass None to have
the insights in the order of the engine's score alone.
"""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field

from . import closeness, judge, prompts, replies, writer
from . import words as w
from .facts import Facts
from .fetch import Fetch
from .listing import Topics
from .names import Names
from .patterns import Patterns
from .settings import Settings, norm
from .table import Table


@dataclass
class Result:
    question: str
    names: list = field(default_factory=list)      # who the answer is about, side by side
    narrow: list = field(default_factory=list)     # names of other kinds that narrow it
    stages: list = field(default_factory=list)     # stages with few rows, counted on their own
    topics: list = field(default_factory=list)
    subject: str = ""                              # what it is about, in the question's words
    placed: bool | None = None                     # the subject is one of the names; None: no subject
    about: list = field(default_factory=list)      # the names that the subject was read as
    stopped: bool = False
    lines: list = field(default_factory=list)
    points: list = field(default_factory=list)     # the judge's choice: line numbers, best first
    joined: dict = field(default_factory=dict)     # point -> the splits of it that were chosen too
    scores: dict = field(default_factory=dict)     # line -> (answers, matters, unusual, same as)
    choice: object = None                          # judge.Choice: what was dropped, and why
    first: list = field(default_factory=list)      # line numbers, from 1
    support: list = field(default_factory=list)
    added: list = field(default_factory=list)      # main lines code added to support
    menu: list = field(default_factory=list)
    opened: list = field(default_factory=list)     # {label, name, part, lines}
    read: list = field(default_factory=list)       # every name the words were read as
    how: list = field(default_factory=list)        # how each word was read; never shown to the user
    missed: list = field(default_factory=list)     # words that are no name of ours
    answer: str = ""                               # what the officer reads
    log: list = field(default_factory=list)
    prompts: dict = field(default_factory=dict)


class Picker:
    def __init__(self, table: Table, st: Settings, patterns: Patterns | None, templates=None):
        self.t, self.st = table, st
        self.facts = Facts(table, st)
        self.names = Names(table, st)
        self.patterns = patterns
        self.topics = Topics(st)
        self.templates = templates

    # -- one call with its repair ---------------------------------------------
    def _call(self, r: Result, ask, call, prompt, schema, repair):
        r.prompts[call] = prompt
        for attempt in (1, 2):
            got = repair(replies.read(ask(call, prompt, schema)))
            if got is not None:
                for n in got[-1]:
                    r.log.append(f"{call}: {n}")
                return got
            r.log.append(f"{call}: reply could not be read (try {attempt})")
        r.log.append(f"{call}: fell back to code")
        return None

    # -- reading the question --------------------------------------------------
    def read_prompt(self, r: Result, template="read_question") -> str:
        return prompts.read(self.st, self.topics, self.names, r.question,
                            self.templates, template)

    def read_question(self, r: Result, ask):
        """Names and topics, in one call or in two at the same time."""
        n, most = len(self.topics.items), self.st.counts["max_topics"]
        kinds = [self.st.kinds[c].one for c in self.st.match_order]

        def call(name, template, want, repair):
            return self._call(r, ask, name, self.read_prompt(r, template),
                              replies.schema_read(kinds, n, most, want), repair)
        if self.st.model.get("read_calls", 1) == 2:
            with ThreadPoolExecutor(2) as ex:
                a = ex.submit(call, "read_names", "read_names", ("names",), replies.repair_names)
                b = ex.submit(call, "read_topics", "read_topics", ("topics",),
                              lambda d: replies.repair_topics(d, n, most))
            a, b = a.result(), b.result()
            items, r.topics = a[0] if a else [], b[0] if b else [self.topics.general]
        else:
            ask_subject = prompts.asks_subject(self.st, self.names)

            def repair(d):
                got = replies.repair_read(d, n, most)
                if got and ask_subject:
                    r.subject, notes = replies.repair_subject(d)
                    got = (*got[:2], got[2] + notes)
                return got
            got = call("read", "read_question", ("subject",) * ask_subject + ("names", "topics"), repair)
            items, r.topics = (got[0], got[1]) if got else ([], [self.topics.general])
        self.set_names(r, items)
        self.place_subject(r)
        r.stopped = r.topics == [0]

    def set_names(self, r: Result, items: list):
        m = self.names.read(items, r.question)
        r.names, r.narrow = self.names.split_roles(m["names"])
        r.read, r.how, r.missed = m["names"], m["how"], m["missed"]
        for x in m["missed"]:
            r.log.append(f"names: not in our records: {x!r}")
        for x in m["clashes"]:
            r.log.append(f"names: {x['words']!r} could be {x['could_be']}; "
                         f"the live service would ask the user")

    def place_subject(self, r: Result):
        """Whether the subject reached a name of ours, and which: a word of it was read as one."""
        if r.subject:
            said, read = set(norm(r.subject).split()), set(map(tuple, r.read))
            r.about = list(dict.fromkeys(tuple(h["read"]) for h in r.how if h["read"] and tuple(h["read"]) in read
                                         and said & set(norm(h["words"]).split())))
            r.placed = bool(r.about)
            if not r.placed:
                r.log.append(f"subject not placed: {r.subject!r}")

    # -- the list ----------------------------------------------------------------
    def subject_vector(self, r: Result, matches: list, embed):
        """One call for the subject, where some match does not hold it. None
        when there is no subject or no name, and when the call fails."""
        if not (embed and r.subject and r.names and self.patterns and self.patterns.vectors):
            return None
        if all(m.holds(r.about) for m in matches):
            return None
        as_ = w.join(self.st.say(*n) for n in r.about)
        v, why = closeness.in_time(embed, f"{r.subject} ({as_})" if as_ else r.subject,
                                   self.patterns.vectors.size, self.st.counts["closeness_seconds"])
        if v is None:
            r.log.append(f"insights: in the order of the score alone, no vector for the subject: {why}")
        return v

    def build_list(self, r: Result, embed=None):
        f = Fetch(self.st, self.facts, self.names, self.topics, self.patterns)
        r.names, r.narrow, r.stages = f.without_small_stage(r.names, r.narrow)
        for s in r.stages:
            r.log.append(f"names: few {self.st.rows.many} are {self.st.say(*s)!r}: counted on a line of its own")
        matches = f.matches(r.names, r.narrow)
        facts = f.fact_lines(f.groups(r.names, r.narrow, r.stages), r.topics)
        r.lines = facts + f.insight_lines(matches, r.topics, facts, r.about, self.subject_vector(r, matches, embed))
        return r.lines

    # -- the judge ---------------------------------------------------------------
    def judge(self, r: Result, ask):
        """The points for the writer, best first: by the model's scores, or in
        list order where there is no model or its reply cannot be used."""
        if ask is None:
            r.prompts["judge"] = prompts.score(self.st, r.question, r.lines, self.templates)
        elif r.lines:
            r.scores = judge.ask_scores(self, r, ask) or {}
            if r.scores:
                r.choice = judge.choose(r.lines, r.scores, self.st.judge)
                r.points, r.joined = r.choice.points, r.choice.joined
                if not r.points:
                    r.log.append("judge: every line was dropped: fell back to list order")
        if not r.points:
            r.points, r.joined = judge.fill(range(1, len(r.lines) + 1), r.lines, self.st.judge)
        self.keep_main_lines(r)

    def keep_main_lines(self, r: Result):
        """A chosen topic's main line is never lost: it joins a split of its own
        that was chosen, or else takes the last place. Joining two of them frees
        a place, which goes to the judge's next line."""
        own, c = self.main_lines(r), self.st.judge
        r.points, r.joined = judge.fill((), r.lines, c, r.points, r.joined)      # a copy: the choice stays as it was
        for i in [i for i in own if i not in r.points]:
            ln = r.lines[i - 1]
            r.added.append(i)
            if c["join"] and any(judge.told_by(ln, r.lines[j - 1]) for j in r.points):
                judge.add(r.points, r.joined, i, r.lines)
                r.log.append(f"judge: main line of topic '{ln.subject}' joined its split: {i}")
                continue
            if len(r.points) >= c["max_lines"]:
                out = next(j for j in reversed(r.points) if j not in own)
                r.points.remove(out)
                r.joined.pop(out, None)
            r.points.append(i)
            r.log.append(f"judge: main line of topic '{ln.subject}' put last: {i}")
        if r.choice:
            r.points, r.joined = judge.fill(r.choice.order, r.lines, c, r.points, r.joined)

    def main_lines(self, r: Result) -> list:
        """The main line of each chosen topic: that of its first fact."""
        own = [t.facts[0][0] for t in self.topics.chosen(r.topics) if not t.general]
        at = (next((i for i, ln in enumerate(r.lines, 1) if ln.subject == key and ln.main), None)
              for key in dict.fromkeys(own))
        return [i for i in at if i]

    # -- Call 2: the older way, picking ------------------------------------------
    def pick(self, r: Result, ask):
        n = len(r.lines)
        nf, ns = prompts.sizes(self.st, n)
        in_order = list(range(1, n + 1))
        c = self.st.counts
        if nf == 0 or ask is None:            # eight lines or fewer, or code only
            r.first = in_order[:c["n_first"]]
            r.support = in_order[c["n_first"]:c["n_first"] + c["n_support"]]
            if nf and ask is None:
                r.prompts["call2"] = prompts.call2(self.st, r.question, r.lines, r.names, self.templates)
        else:
            got = self._call(
                r, ask, "call2",
                prompts.call2(self.st, r.question, r.lines, r.names, self.templates),
                replies.schema2(n, nf, ns), lambda d: replies.repair2(d, n, nf, ns))
            if got:
                r.first, r.support = got[0], got[1]
            else:
                r.first, r.support = in_order[:nf], in_order[nf:nf + ns]
            if not ns:
                r.support = [i for i in in_order if i not in r.first]
        # a topic's own main line (its first fact) is never lost
        have = set(r.first) | set(r.support)
        for i in self.main_lines(r):
            if i not in have:
                r.support.append(i)
                r.added.append(i)
                r.log.append(f"pick: main line of topic '{r.lines[i - 1].subject}' added to support: {i}")
        r.points = r.first + r.support

    # -- Call 3 ----------------------------------------------------------------
    def make_menu(self, r: Result) -> list:
        """The parts named on the first lines that hold enough rows."""
        names = r.names or [None]
        seen, menu = set(), []
        for i in r.first or r.points[:self.st.counts["n_first"]]:
            for p in [p for j in (i, *r.joined.get(i, ())) for p in r.lines[j - 1].parts]:
                p = tuple(p)
                if p in seen or p[0] not in self.t.codes or p in r.names or p in r.narrow:
                    continue
                seen.add(p)
                if self._openable(names, p, r.narrow):
                    menu.append(self._item(r, p))
        return menu

    def _openable(self, names, p, narrow=()) -> bool:
        for n in names:
            if n and (p[0] == n[0] or p[0] in self.facts.anc.get(n[0], ())):
                return False
            m = self.t.where([p, *narrow] + ([n] if n else []))
            if m.sum() < self.st.counts["part_min_rows"]:
                return False
            if n and m.sum() == self.t.where([n, *narrow]).sum():     # the name itself
                return False
        return True

    def _item(self, r, p):
        inside = self.st.say_group(r.names, r.narrow) if r.names else ""
        lab = self.st.say(*p)
        return dict(part=list(p), label=f"{lab} in {inside}" if inside else lab)

    def open_parts(self, r: Result, ask):
        c = self.st.counts
        r.menu = self.make_menu(r) if c["max_parts"] else []
        if not r.menu:
            return
        if ask is None:
            r.prompts["call3"] = prompts.call3(self.st, r.question, r.menu, self.templates)
            return
        got = self._call(
            r, ask, "call3", prompts.call3(self.st, r.question, r.menu, self.templates),
            replies.schema3(len(r.menu), c["max_parts"]),
            lambda d: replies.repair3(d, len(r.menu), c["max_parts"]))
        for i in (got[0] if got else []):
            self._open(r, r.menu[i - 1], "chosen by the model")

    def _open(self, r, item, why):
        part = tuple(item["part"])
        r.opened.append(dict(item, why=why, lines=self.facts.about(r.names, [part, *r.narrow])))

    # -- all of it -----------------------------------------------------------------
    def run(self, question: str, ask=None, given=None, embed=None, write=False) -> Result:
        """``given``: {names: [(column, value)], topics: [numbers]} skips the
        reading. A saved reading may also give its subject and how each word
        was read: {subject, how}. ``write``: go on to the answer; without it
        the run ends with the points."""
        r = Result(question)
        if given is not None:
            r.names, r.narrow = self.names.split_roles([tuple(n) for n in given["names"]])
            r.topics, r.read = list(given["topics"]), [tuple(n) for n in given["names"]]
            r.subject, r.how = given.get("subject") or "", list(given.get("how") or [])
            self.place_subject(r)
        else:
            self.read_question(r, ask)
        if r.stopped:
            return r
        self.build_list(r, embed)
        (self.judge if self.st.judge["step"] == "score" else self.pick)(r, ask)
        self.open_parts(r, ask)
        if write:
            writer.write(self, r, ask)
        return r
