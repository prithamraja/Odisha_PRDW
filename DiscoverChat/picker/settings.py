"""The deployment's settings for the picker.

Read from the deployment's settings folder:
  describe.yaml  column roles (WP-D21): count measure, ladders, time, stages,
                 money chain, kinds
  cleaning.yaml  which labels mean "not recorded"
  picker.yaml    subjects, topics, plain words, counts and floors (WP-D22, WP-D23),
                 and versions of them to choose from (WP-D28)
"""
from __future__ import annotations

import os
import re
import sys
from collections import OrderedDict
from dataclasses import dataclass, field
from pathlib import Path

import yaml

from . import words as w

REPO = Path(__file__).resolve().parents[2]
ENGINE = REPO / "Insights" / "src"

# Every count and floor, with the brief's value. A deployment may change any
# of them in the ``counts`` part of picker.yaml.
COUNTS = dict(
    n_first=8, n_support=17,          # Call 2
    max_topics=3,                     # Call 1
    max_parts=2, part_min_rows=30,    # Call 3
    max_facts=20, max_insights=60,    # the list for the judge
    narrow_min_rows=30,               # fewer rows about several names together: one plain line
    insight_min_rows=30,
    max_matches=5,                    # sets of the question's names that insights are taken from
    closeness_weight=0.5,             # closeness in meaning against the engine's score, in their order
    closeness_seconds=2,              # longer than this, and the score alone decides
    part_min_share=0.10,              # a stand-out part holds at least this much
    part_min_lead=0.05,               # and is this far above its share of rows
    near_same_rows=0.90,              # two parts covering the same rows
    only_here=0.90,                   # a part found (nearly) only in this name
    rate_min_share=0.02,              # floor for "lowest / highest rate"
    list_parts=3,                     # parts named on a whole-table line
    blank_grouping_max=0.50,          # a grouping mostly "not recorded"
    stage_min_rows=10,
    standout_one_member=0.95,         # drafting: one member holds this much
    detail_findings=5,
    writer_token_limit=16000,
)

# How the reading prompt asks for the topics, and its last word on them, where
# the settings do not say it in their own way.
TOPIC_ASK = "Choose up to {max_topics} topics that the question is about, by number:"
TOPIC_NOTE = ('"{general_name}" is only for a question about how a place or thing is doing overall, '
              'or what was found about it.')
# What topic 0 is, and the paragraph under the topics.
TOPIC_ZERO = "None of these"
TOPIC_LAST = ("Our records are about {records_about}. They hold only what the topics name. If the question asks for "
              "some other fact, the answer is 0, even when it names a place or thing in our records. "
              "{counting_note} {topic_note}")
TOPIC_NUMBER = r"\{topic:(\w+)\}"      # in these two: a topic's number in the list, by its key

# How the judge works, with the brief's values. A deployment may change any of
# them in the ``judge`` part of picker.yaml.
JUDGE = dict(
    step="score",                     # score: the model scores every line; pick: it picks 8 and 17
    model={},                         # the model that scores, where it is not the general one
    calls=1,                          # deal the lines out over this many calls at the same time
    max_output_tokens=2400,           # room for a row for each of 80 lines
    fixed_rows=True,                  # the reply's shape pins each row's line number
    may_miss=0.10,                    # more lines without a row than this: ask again
    no_row=[3, 3, 1],                 # the scores of a line that still has no row
    min_answers=3, min_matters=3,     # a line below either is dropped …
    stays_at=9,                       # … but not for MATTERS, with this on one of the other two
    weight_answers=2, weight_matters=1, weight_unusual=1,
    join=True,                        # a fact and a split of its own, both chosen, are one point
    max_lines=25,                     # points for the writer
    handover_tokens=13000,            # the writer's text: detail is added until here
    shuffle=None,                     # tests only: a seed, to show the lines in a random order
)


# How the answer is written. The ``writer`` part of picker.yaml holds the model
# and every word of the deployment that the prompt needs.
WRITER = dict(
    model={},                         # the model that writes, where it is not the general one
    background="",                    # who reads the answer; {units} is the number of the smallest places
    whole_note="",                    # what "all" of them means
    terms={},                         # word -> its meaning, a few words
    length="1,000 to 1,300 words",
    covers_what="the place or subject, the years and the size",   # the first part of the overview
    period="{first} to {last}", one_period="{first}",             # how the years are said
    list_up_to=5,                     # more places than this are counted, not named
    part_example="",                  # the end of a main point that names one part
    heading_example=(),               # a heading that says what was found, and one that does not
    example="",                       # made-up points and the answer to them
)


@dataclass
class Kind:
    """The plain words for one kind of name (one grouping column)."""
    column: str
    one: str
    many: str
    say: str = "{v}"                  # how one value is said
    name: bool = True                 # may a question name it?
    listed: bool = True               # short enough to show the model in full?
    words: dict = field(default_factory=dict)   # value -> plain words
    also: list = field(default_factory=list)    # other words for the kind
    hints: dict = field(default_factory=dict)   # value -> examples of what is filed under it


@dataclass
class Subject:
    key: str
    name: str
    kind: str                         # count amount gap link yes_no stages blanks
    measures: list = field(default_factory=list)
    out_of: str | None = None         # amount this one is read against
    to: str | None = None             # gap / link: the later link
    column: str | None = None         # stages
    groupings: list = field(default_factory=list)   # columns that belong to it
    rate_where: dict = field(default_factory=dict)  # yes_no: the rows it can apply to
    rate_rows_word: str = ""          # plain words for those rows
    direction: dict = field(default_factory=dict)   # gap: {below:…, above:…}
    rate_say: str = ""                # "{p} of the plan is spent"
    rate_name: str = ""               # "share of plan spent"
    noun: str = ""                    # how another line says it: "the gap"

    def own_measures(self) -> list:
        """The measures that have a line each. A gap or a link is one line, and
        a stage or a "not recorded" line is about rows, not about a measure."""
        return list(self.measures) if self.kind in ("amount", "yes_no") else []

    def topic_measures(self) -> list:
        out = list(self.measures)
        if self.to and self.to not in out:
            out.append(self.to)
        return out


@dataclass
class Topic:
    """What a question can be about: a name, and the facts that matter for it,
    most important first. A fact is (subject key, measure), or (subject key,
    None) for all of a subject."""
    key: str
    name: str
    facts: list = field(default_factory=list)
    general: bool = False             # "how is it doing overall"
    meaning: str = ""                 # a few words, for the prompt that reads the question


@dataclass
class Settings:
    view: str
    file: str
    roles: object                     # describe_view.DescribeConfig
    kinds: "OrderedDict[str, Kind]"
    subjects: list
    topics: list
    measure_words: dict
    rows: Kind
    whole: str
    whole_short: str
    money: dict
    aliases: list
    standout_off: dict                # column -> True or [measures]
    peers: str
    rate_rows: str                    # matched | all
    counts: dict
    model: dict
    relabel: dict                     # column -> {raw label: cleaned label}
    pack: str = ""
    blank_say: dict = field(default_factory=dict)   # label -> "have no …"
    match_order: list = field(default_factory=list)  # kinds, the preferred one first
    records_about: str = ""           # one plain sentence part for the reading prompt
    background: str = ""              # who asks and what the records hold, for any prompt
    counting_note: str = ""           # what the records count, for the reading prompt
    subject_ask: str = ""             # how that prompt asks what the question is about
    topic_ask: str = TOPIC_ASK        # how it asks for the topics
    topic_note: str = TOPIC_NOTE      # what it says last about choosing them
    topic_zero: str = TOPIC_ZERO      # what the number 0 is for
    topic_last: str = TOPIC_LAST      # the paragraph under the topics; the two notes have their place in it
    place_cutoff: float = 0           # how alike a place name must be; 0: places are not looked up on their own
    small_line: list = field(default_factory=list)   # facts said of a few rows, after their count
    code_pattern: str = ""            # values that are only a code
    writer_figures: bool = True       # say counts, amounts and shares on the insight lines the writer gets
    judge_figures: bool = False       # and on the same lines when the judge reads them
    judge_opening: str = ""           # takes the place of the background's first sentence in the judge's prompt
    officer_needs: str = ""           # what the reader decides, for the judge's prompt
    judge: dict = field(default_factory=lambda: dict(JUDGE))
    writer: dict = field(default_factory=lambda: dict(WRITER))

    @property
    def judge_model(self) -> dict:
        """The model that scores the lines. What the judge's part does not say
        comes from the general ``model`` part."""
        return {**self.model, **self.judge["model"]}

    @property
    def writer_model(self) -> dict:
        """The model that writes the answer, in the same way."""
        return {**self.model, **self.writer["model"]}

    def subject(self, key) -> Subject:
        return next(s for s in self.subjects if s.key == key)

    def not_recorded(self, col) -> set:
        return set(self.roles.not_recorded.get(col, []))

    def is_code(self, col, v) -> bool:
        """A bare code that nobody has put into words."""
        return bool(self.code_pattern) and v not in self.kinds[col].words \
            and bool(re.match(self.code_pattern, str(v).strip()))

    def is_off(self, col, measure=None) -> bool:
        v = self.standout_off.get(col)
        return v is True or (isinstance(v, list) and measure in v)

    @property
    def groupings(self) -> list:
        g = list(self.roles.groupings)
        for c in self.roles.stages:
            if c not in g:
                g.append(c)
        return g

    def kind_one(self, col) -> str:
        return self.kinds[col].one if col in self.kinds else col.replace("_", " ")

    def kind_many(self, col) -> str:
        return self.kinds[col].many if col in self.kinds else col.replace("_", " ") + " groups"

    def say(self, col, v) -> str:
        k = self.kinds.get(col)
        if k is None:
            return f"{col.replace('_', ' ')} {str(v).strip()}"
        if v in k.words:
            return k.words[v]
        if v in self.not_recorded(col):
            return str(v).strip()
        return k.say.format(v=str(v).strip())

    @property
    def place_columns(self) -> list:
        """The ladder that holds the first kind of the settings: where things are."""
        first = next(iter(self.kinds))
        return next((lad for lad in self.roles.ladders if first in lad), [first])

    def say_all(self, names) -> str:
        """Names of different kinds as one phrase: "heart care in Easton".
        A name may hold several values: ("specialty", ("heart care", "eyes"))."""
        def one(col, v):
            return w.join(self.say(col, x) for x in v) if isinstance(v, (tuple, list)) else self.say(col, v)
        where = [one(*n) for n in names if n[0] in self.place_columns]
        what = [one(*n) for n in names if n[0] not in self.place_columns]
        if not where or not what:
            return ", ".join(what or where)
        return ", ".join(what) + (", in " if len(what) > 1 else " in ") + ", ".join(where)

    def say_frame(self, narrow, short=False) -> str:
        """What a share is a share of: the whole table, or what is left of it."""
        whole = self.whole_short if short else self.whole
        if not narrow:
            return whole
        said = self.say_all(narrow)
        return said if any(c in self.place_columns for c, _ in narrow) else f"{said} in {whole}"

    def say_group(self, names, narrow=()) -> str:
        """A heading: who the lines under it are about."""
        if len(names) > 1:                    # side by side
            both = w.join(self.say(*n) for n in names)
            return f"{both}, {self.say_all(narrow)}" if narrow else both
        all_ = [*names, *narrow]
        if not all_:
            return self.whole
        said = self.say_all(all_)
        return said if any(c in self.place_columns for c, _ in all_) else f"{said}, {self.whole_short}"

    def measure_name(self, m) -> str:
        return self.measure_words.get(m) or m.replace("_", " ")


def _describe():
    if str(ENGINE) not in sys.path:
        sys.path.insert(0, str(ENGINE))
    import describe_view
    return describe_view


def relabels(pack: str, view: str) -> dict:
    """Raw label -> cleaned label, per column, from the cleaning rules. The
    mined patterns still carry the raw labels; the cleaned table does not."""
    out = {}
    cl = yaml.safe_load(open(os.path.join(pack, "cleaning.yaml"), encoding="utf-8"))
    conf = (cl.get("views") or {}).get(view) or {}
    for c, r in (conf.get("columns") or {}).items():
        for raw in r.get("blank_as") or []:
            if r.get("label"):
                out.setdefault(c, {})[raw] = r["label"]
    return out


def mended(pack: str, view: str) -> list:
    """The (column, raw value) pairs the name map mends."""
    p = os.path.join(pack, "name_map.yaml")
    if not os.path.exists(p):
        return []
    m = (yaml.safe_load(open(p, encoding="utf-8")) or {}).get(view) or {}
    return [(c, str(r["raw"])) for c, rows in m.items() for r in rows]


def fact_list(facts: list, subs: list, whose: str) -> list:
    """[(subject key, measure or None)] from the settings' short form: a
    subject's key, or {subject key: measure}."""
    have = {s.key: s for s in subs}
    out = [next(iter(f.items())) if isinstance(f, dict) else (f, None) for f in facts]
    for k, m in out:
        if k not in have or (m is not None and m not in have[k].own_measures()):
            raise ValueError(f"{whose} names a fact the subjects do not have: "
                             f"{k if m is None else (k, m)}")
    return out


def topics(conf: dict, subs: list) -> list:
    """The ``topics`` part of the settings: {key, name, meaning, facts, general}.
    With no such part there is one topic for each subject, and a general one
    over all of them. ``meanings`` {key: meaning} puts other words in place of
    the topics' own."""
    meanings = conf.get("meanings") or {}
    unknown = set(meanings) - {t["key"] for t in conf.get("topics") or []}
    if unknown:
        raise ValueError(f"meanings for topics that are not there: {sorted(unknown)}")
    if not conf.get("topics"):
        return [Topic(s.key, s.name, [(s.key, None)]) for s in subs] + \
               [Topic("general", "General", [(s.key, None) for s in subs], True)]
    out = [Topic(t["key"], t["name"], fact_list(t["facts"], subs, f"topic '{t['name']}'"),
                 bool(t.get("general")), (meanings.get(t["key"]) or t.get("meaning") or "").strip())
           for t in conf["topics"]]
    if len({t.key for t in out}) != len(out):
        raise ValueError("two topics share a key")
    if sum(t.general for t in out) != 1:
        raise ValueError("exactly one topic must be marked general")
    return out


def match_order(conf: dict, kinds) -> list:
    """The kinds a question may name, the preferred one first. Any the settings
    leave out follow in their own order."""
    named = [c for c, k in kinds.items() if k.name]
    first = list(conf.get("match_order") or [])
    if set(first) - set(named):
        raise ValueError(f"match_order names kinds a question cannot name: "
                         f"{sorted(set(first) - set(named))}")
    return first + [c for c in named if c not in first]


def build(conf: dict, roles, file: str, view: str, relabel=None, pack="",
          code_pattern="") -> Settings:
    kinds = OrderedDict()
    for col, k in (conf.get("kinds") or {}).items():
        kinds[col] = Kind(column=col, one=k["one"], many=k["many"],
                          say=k.get("say", "{v}"), name=k.get("name", True),
                          listed=k.get("listed", True),
                          words=dict(k.get("words") or {}),
                          also=list(k.get("also") or []),
                          hints={str(v): h.strip() for v, h in (k.get("hints") or {}).items() if h})
    subs = [Subject(**s) for s in conf["subjects"]]
    keys = [s.key for s in subs]
    if len(set(keys)) != len(keys):
        raise ValueError("two subjects share a key")
    known = set(roles.kinds) | set(roles.stages)
    for s in subs:
        need = list(s.measures) + [x for x in (s.out_of, s.to, s.column) if x]
        bad = [x for x in need if x not in known]
        if bad:
            raise ValueError(f"subject '{s.name}' names columns the roles do not have: {bad}")
    counts = dict(COUNTS)
    unknown = set(conf.get("counts") or {}) - set(COUNTS)
    if unknown:
        raise ValueError(f"unknown counts in the settings: {sorted(unknown)}")
    counts.update(conf.get("counts") or {})
    judge = {**JUDGE, **(conf.get("judge") or {})}
    judge["model"] = judge["model"] or {}
    if set(judge) - set(JUDGE) or judge["step"] not in ("score", "pick") or not isinstance(judge["model"], dict):
        raise ValueError(f"the judge part of the settings is wrong: {conf['judge']}")
    writer = {**WRITER, **(conf.get("writer") or {})}
    writer["model"] = writer["model"] or {}
    if set(writer) - set(WRITER) or len(writer["heading_example"]) not in (0, 2):
        raise ValueError(f"the writer part of the settings is wrong: {sorted(set(writer) - set(WRITER))}")
    tops = topics(conf, subs)
    said = re.findall(TOPIC_NUMBER, " ".join(conf.get(k) or "" for k in ("topic_zero", "topic_last")))
    if set(said) - {t.key for t in tops}:
        raise ValueError(f"the number of a topic that is not there: {sorted(set(said) - {t.key for t in tops})}")
    r = conf["rows"]
    return Settings(
        view=view, file=file, roles=roles, kinds=kinds, subjects=subs,
        topics=tops,
        measure_words=dict(conf.get("measure_words") or {}),
        rows=Kind(column="", one=r["one"], many=r["many"]),
        whole=conf.get("whole", "the whole table"),
        whole_short=conf.get("whole_short", "all"),
        money=conf.get("money") or {"prefix": "", "steps": []},
        aliases=list(conf.get("aliases") or []),
        standout_off=dict(conf.get("standout_off") or {}),
        peers=conf.get("peers", "whole_table"),
        rate_rows=conf.get("rate_rows", "matched"),
        counts=counts, model=dict(conf.get("model") or {}),
        relabel=relabel or {}, pack=pack,
        blank_say=dict(conf.get("blank_say") or {}),
        match_order=match_order(conf, kinds),
        records_about=conf.get("records_about") or conf["rows"]["many"],
        background=(conf.get("background") or "").strip(),
        counting_note=(conf.get("counting_note") or "").strip(),
        subject_ask=(conf.get("subject_ask") or "").strip(),
        topic_ask=(conf.get("topic_ask") or TOPIC_ASK).strip(),
        topic_note=(conf.get("topic_note") or TOPIC_NOTE).strip(),
        topic_zero=conf.get("topic_zero") or TOPIC_ZERO,
        topic_last=(conf.get("topic_last") or TOPIC_LAST).strip(),
        place_cutoff=conf.get("place_cutoff") or 0,
        small_line=fact_list(conf.get("small_line") or [], subs, "small_line"),
        code_pattern=code_pattern,
        writer_figures=bool(conf.get("writer_figures", True)),
        judge_figures=bool(conf.get("judge_figures", False)),
        judge_opening=(conf.get("judge_opening") or "").strip(),
        officer_needs=(conf.get("officer_needs") or "").strip(), judge=judge, writer=writer)


BASE = "base"                         # the settings alone, with no version over them


def over(conf: dict, change: dict) -> dict:
    """The settings with a version's changes laid over them, part by part."""
    out = dict(conf)
    for k, v in change.items():
        out[k] = over(out[k], v) if isinstance(v, dict) and isinstance(out.get(k), dict) else v
    return out


def version(conf: dict, name: str | None = None) -> dict:
    """The settings of one version: the named one, else the one that the
    settings say is on. A version holds only what differs from the rest."""
    name = name or conf.get("version") or BASE
    if name == BASE:
        return conf
    have = conf.get("versions") or {}
    if name not in have:
        raise ValueError(f"no version '{name}' in the settings: {[BASE, *have]}")
    return over(conf, have[name])


def load(pack: str, view: str, use: str | None = None) -> Settings:
    """``use``: a version by name, instead of the one that is on."""
    dv = _describe()
    roles, file = dv.load_config(pack, view)
    conf = yaml.safe_load(open(os.path.join(pack, "picker.yaml"), encoding="utf-8"))
    clean = yaml.safe_load(open(os.path.join(pack, "cleaning.yaml"), encoding="utf-8"))
    return build(version(conf["views"][view], use), roles, file, view, relabels(pack, view), pack,
                 clean.get("code_pattern") or "")


def norm(s: str) -> str:
    return re.sub(r"[^\w]+", " ", str(s).casefold()).strip()
