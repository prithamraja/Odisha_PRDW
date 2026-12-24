"""Fill the prompt templates. A template holds slots only: a sentence whose
slot has nothing to say (no name in the question) is left out. What stands
between << and >> is about the question's subject, and goes when it is not asked."""
from __future__ import annotations

import re
from pathlib import Path

from . import words as w
from .listing import Topics, number
from .names import Names
from .settings import TOPIC_NUMBER, Settings

HERE = Path(__file__).parent / "prompts"


def fill(name: str, folder=None, subject=False, **slots) -> str:
    text = (Path(folder or HERE) / f"{name}.txt").read_text(encoding="utf-8")
    text = re.sub("<<(.*?)>>", r"\1" if subject else "", text, flags=re.S)
    known = set(re.findall(r"\{([a-z_0-9]+)\}", text))
    missing = known - set(slots)
    if missing:
        raise ValueError(f"template {name} has slots nobody filled: {sorted(missing)}")
    return fill_in(text, **slots).strip()


def fill_in(text: str, **slots) -> str:
    """One pass, so a question that contains braces is never filled in turn. A
    slot that nobody fills stays as it is."""
    return re.sub(r"\{([a-z_0-9]+)\}", lambda m: str(slots.get(m.group(1), m.group(0))), text)


def asks_subject(st: Settings, names: Names) -> bool:
    """Whether the one call asks first what the question is about: the settings
    say how to ask, and there are hints to say what a subject is filed under."""
    return bool(st.subject_ask and names.explained_kinds())


def read(st: Settings, topics: Topics, names: Names, question: str, folder=None,
         template="read_question") -> str:
    """The reading step: one template asks for names and topics together, two
    others ask for one each. All three draw on the same slots. A slot the
    settings leave empty takes its line, or its place in the line, with it;
    with no hints, the whole sentence about them goes."""
    ask = asks_subject(st, names)
    kinds = [st.kinds[c] for c in st.match_order]
    hidden = [k.many for k in kinds if not k.listed]
    general = topics.items[topics.general - 1][1]
    at = {key: str(i) for i, (key, _) in enumerate(topics.items, 1)}

    def said(text):                           # the settings' own words, with their slots
        text = text.replace("{max_topics}", str(st.counts["max_topics"])).replace("{general_name}", general)
        return re.sub(TOPIC_NUMBER, lambda m: at[m.group(1)], text)
    last = fill_in(st.topic_last, records_about=st.records_about, counting_note=st.counting_note or "\0",
                   topic_note=st.topic_note)
    text = fill(template, folder, ask, question=question, subject_ask=st.subject_ask,
                step_names=1 + ask, step_topics=2 + ask, short_lists=names.short_lists(),
                explained_lists=names.short_lists(explained=True),
                explained_kind=w.either(names.explained_kinds()) or "\1",
                unlisted_sentence=f"The names of {w.join(hidden)} are not listed." if hidden else "\0",
                name_kinds=w.either([k.one for k in kinds]),
                max_topics=st.counts["max_topics"], numbered_topics=topics.numbered(),
                explained_topics=topics.numbered(explained=True),
                background=st.background or "\0", counting_note=st.counting_note or "\0",
                records_about=st.records_about,
                topic_ask=said(st.topic_ask), topic_zero=said(st.topic_zero), topic_last=said(last),
                topic_names=w.join([n for _, n in topics.items]), general_name=general)
    text = re.sub("[^\n]*\1[^\n]*\n", "", text)
    return text.replace("\0\n", "").replace("\0 ", "").strip()


def call2(st: Settings, question: str, lines: list, names: list, folder=None) -> str:
    n_first, n_support = sizes(st, len(lines))
    text = fill("call2_pick", folder, numbered_list=number(lines), question=question,
                n_first=n_first, n_support=n_support or st.counts["n_support"],
                names=w.join(st.say(*n) for n in names) or "\0",
                peer_noun=st.kind_many(names[0][0]) if names else "\0")
    if "\0" in text:                          # no name: drop that sentence
        text = re.sub(r"(?<=\. )[^.\n]*\0[^.\n]*\0[^.\n]*\. ?", "", text)
    if not n_support:                         # short list: ask for "first" only
        text = re.sub(r'\n"support":[^\n]*', "", text).replace(', "support": [numbers]', "")
    return text


def opened_by(text: str, sentence: str) -> str:
    """A text with ``sentence`` in the place of its first one, which ends at the
    first full stop. A text without one gets the sentence in front."""
    if not sentence:
        return text
    first = re.match(r".*?[.?!](?=\s|$)", text)
    return sentence + (text[first.end():] if first else f" {text}".rstrip())


def score(st: Settings, question: str, lines: list, folder=None) -> str:
    """The judge's prompt: every line gets its scores. The numbers run from 1."""
    text = fill("judge_score", folder, question=question, numbered_list=number(lines),
                background=opened_by(st.background, st.judge_opening) or "\0",
                officer_needs=st.officer_needs or "\0")
    return text.replace("\0\n", "").replace("\0 ", "").strip()


def sizes(st: Settings, n: int) -> tuple[int, int]:
    """(first, support) to ask for, given how long the list is."""
    f, s = st.counts["n_first"], st.counts["n_support"]
    if n <= f:
        return 0, 0                           # no call at all
    return (f, 0) if n <= f + s else (f, s)


def call3(st: Settings, question: str, menu: list, folder=None) -> str:
    return fill("call3_open", folder, question=question,
                numbered_parts="\n".join(f"{i}. {m['label']}" for i, m in enumerate(menu, 1)),
                max_parts=st.counts["max_parts"])
