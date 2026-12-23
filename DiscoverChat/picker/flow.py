"""One question from start to hand-over: small calls with code between.

``ask(call, prompt, schema)`` returns the model's reply as text. Pass None to
run code only (arm A): the first lines of the list in list order.
"""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field

from . import prompts, replies
from .facts import Facts
from .listing import Topics, order
from .names import Names
from .patterns import WHOLE, Patterns
from .settings import Settings
from .table import Table


@dataclass
class Result:
    question: str
    names: list = field(default_factory=list)
    parts_named: list = field(default_factory=list)
    topics: list = field(default_factory=list)
    stopped: bool = False
    lines: list = field(default_factory=list)
    first: list = field(default_factory=list)      # line numbers, from 1
    support: list = field(default_factory=list)
    added: list = field(default_factory=list)      # main lines code added to support
    menu: list = field(default_factory=list)
    opened: list = field(default_factory=list)     # {label, name, part, lines}
    how: list = field(default_factory=list)        # how each word was read; never shown to the user
    missed: list = field(default_factory=list)     # words that are no name of ours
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
        self.short_lists = self.names.short_lists()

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
        return prompts.read(self.st, self.topics, self.short_lists, r.question,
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
            got = call("read", "read_question", ("names", "topics"),
                       lambda d: replies.repair_read(d, n, most))
            items, r.topics = (got[0], got[1]) if got else ([], [self.topics.general])
        self.set_names(r, items)
        r.stopped = r.topics == [0]

    def set_names(self, r: Result, items: list):
        m = self.names.read(items, r.question)
        r.names, r.parts_named = self.names.split_roles(m["names"])
        r.how, r.missed = m["how"], m["missed"]
        for x in m["missed"]:
            r.log.append(f"names: not in our records: {x!r}")
        for x in m["clashes"]:
            r.log.append(f"names: {x['words']!r} could be {x['could_be']}; "
                         f"the live service would ask the user")

    # -- the list ----------------------------------------------------------------
    def build_list(self, r: Result):
        on = self.topics.subjects(r.topics)
        facts = self.facts.build(r.names, on)
        pats = []
        if self.patterns:
            ms, cs = self.topics.measures(r.topics), self.topics.columns(r.topics)
            if r.names:
                groups = [self.names.twins(n) for n in r.names]
            else:                             # the whole table, and the topic's measures
                groups = [[WHOLE] + [("measure", m) for m in sorted(ms)]]
            pats = self.patterns.lines(groups, ms, cs, self.facts,
                                       self.topics.is_general(r.topics))
        r.lines = order(facts, pats, on)
        return r.lines

    # -- Call 2 ----------------------------------------------------------------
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
        own = [t.facts[0][0] for t in self.topics.chosen(r.topics) if not t.general]
        for key in dict.fromkeys(own):
            i = next((i for i, ln in enumerate(r.lines, 1) if ln.subject == key and ln.main), None)
            if i and i not in have:
                r.support.append(i)
                r.added.append(i)
                r.log.append(f"pick: main line of topic '{key}' added to support: {i}")

    # -- Call 3 ----------------------------------------------------------------
    def make_menu(self, r: Result) -> list:
        """The parts named on the first lines that hold enough rows."""
        names = r.names or [None]
        seen, menu = set(), []
        for i in r.first:
            for p in r.lines[i - 1].parts:
                p = tuple(p)
                if p in seen or p[0] not in self.t.codes or p in r.names or p in r.parts_named:
                    continue
                seen.add(p)
                if self._openable(names, p):
                    menu.append(self._item(r, p))
        return menu

    def _openable(self, names, p) -> bool:
        for n in names:
            if n and (p[0] == n[0] or p[0] in self.facts.anc.get(n[0], ())):
                return False
            m = self.t.where([p] + ([n] if n else []))
            if m.sum() < self.st.counts["part_min_rows"]:
                return False
            if n and m.sum() == self.t.where([n]).sum():     # the name itself
                return False
        return True

    def _item(self, r, p):
        inside = " and ".join(self.st.say(*n) for n in r.names)
        lab = self.st.say(*p)
        return dict(part=list(p), label=f"{lab} in {inside}" if inside else lab)

    def open_parts(self, r: Result, ask):
        c = self.st.counts
        named = [self._item(r, p) for p in r.parts_named if self._openable(r.names or [None], p)]
        for m in named[:c["max_parts"]]:
            self._open(r, m, "named in the question")
        r.menu = self.make_menu(r)
        left = c["max_parts"] - len(r.opened)
        if not r.menu or left <= 0:
            return
        if ask is None:
            r.prompts["call3"] = prompts.call3(self.st, r.question, r.menu, self.templates)
            return
        got = self._call(
            r, ask, "call3", prompts.call3(self.st, r.question, r.menu, self.templates),
            replies.schema3(len(r.menu), c["max_parts"]),
            lambda d: replies.repair3(d, len(r.menu), left))
        for i in (got[0] if got else []):
            self._open(r, r.menu[i - 1], "chosen by the model")

    def _open(self, r, item, why):
        part = tuple(item["part"])
        r.opened.append(dict(item, why=why, lines=self.facts.build(r.names, [], part)))

    # -- all of it -----------------------------------------------------------------
    def run(self, question: str, ask=None, given=None) -> Result:
        """``given``: {names: [(column, value)], topics: [numbers]} skips the reading."""
        r = Result(question)
        if given is not None:
            r.names, r.parts_named = self.names.split_roles([tuple(n) for n in given["names"]])
            r.topics = list(given["topics"])
        else:
            self.read_question(r, ask)
        if r.stopped:
            return r
        self.build_list(r)
        self.pick(r, ask)
        self.open_parts(r, ask)
        return r
