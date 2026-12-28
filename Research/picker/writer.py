"""The last step: the points of one question written out as an answer.

The model gets the judge's points and nothing else to say. It writes the
sections first, each with the numbers of its points and then its heading, and
the overview last, so that both are taken from what is already written. Code
puts them in the order they are read in.

The settings' ``writer`` part holds the model and every word of the deployment.
"""
from __future__ import annotations

import re

from . import handover, prompts
from . import words as w

MARK = re.compile(r"^[ \t#>*_]*(HEADING|OVERVIEW)[ \t*_]*:[ \t*_]*", re.M)      # as the prompt asks for them
RANK = r"((?:the |\d+(?:st|nd|rd|th) )(?:highest|lowest)) of (?=\d)"


# ---- what the model is told ----------------------------------------------------------
def who(r) -> list:
    """What the answer is about: (the name, what narrows it), one for each of the
    names side by side."""
    return [([n], r.narrow) for n in r.names] or [([], r.narrow)]


def covers(picker, name: list, narrow: list) -> str:
    """One name, or the whole table: where it is, the years and the size. All
    from the table; the ladder of places says what holds what."""
    st, t, names = picker.st, picker.t, [*name, *narrow]
    wide, unit = st.place_columns[0], st.place_columns[-1]
    rows, n = t.where(names), int(t.where(names).sum())
    if not n:
        return f"{w.cap(st.say_all(names))}: no {st.rows.many} in our records."

    def inside(col, mask=rows):
        return list(t.split(mask, col, t.count))

    def many(col, k):
        return f"{w.number(k)} {st.kind_one(col) if k == 1 else st.kind_many(col)}"
    places = [x for x in names if x[0] in st.place_columns]
    columns = {c for c, _ in places}
    units, wides, held = inside(unit), inside(wide), len(inside(unit, t.where(places)))
    across = [f"in {many(wide, len(wides))}"] if len(wides) > 1 and wide != unit else []
    parts = []
    if not names:
        said = ", ".join([f"all {many(unit, held)} in our records", *across])
    else:
        said = st.say_all(names)
        if columns and wide not in columns and len(wides) == 1:
            said += f", in {st.say(wide, wides[0])}"
        if unit not in columns:
            if len(places) == len(names):     # a place: what it holds
                of = many(unit, held)
            elif len(units) == held > 1:
                of = f"in all {many(unit, held)}"
            else:
                of = f"in {many(unit, held)}" if held == 1 else f"in {w.number(len(units))} of the {many(unit, held)}"
            listed = f" ({w.join(units)})" if len(units) <= st.writer["list_up_to"] else ""
            parts = [f"{of} in our records{listed}", *across]
    time = st.roles.time
    years = sorted(set(inside(time)) - st.not_recorded(time)) if time else []
    if years:
        say = st.writer["period" if len(years) > 1 else "one_period"]
        parts.append(prompts.fill_in(say, first=years[0], last=years[-1]))
    parts.append(f"{w.number(n)} {st.rows.one if n == 1 else st.rows.many}")
    for m in st.roles.money_chain[:1]:
        if t.total(rows, m):
            parts.append(f"{w.money(t.total(rows, m), st.money)} {st.measure_name(m)}")
    return f"{w.cap(said)}: {', '.join(parts)}."


def read_as(picker, r) -> str:
    """How the question was read: its topics, unless it is a general one, and
    who it is about."""
    st = picker.st
    about = st.say_group(r.names, r.narrow)
    if r.stages:
        about += f", {st.say_all(r.stages)}"
    tops = [t.name[:1].lower() + t.name[1:] for t in picker.topics.chosen(r.topics) if not t.general]
    return f"We read this as a question about: {w.join(tops) + ', for ' if tops else ''}{about}."


def as_shares(text: str, rows: str) -> str:
    """"Highest" and "lowest" are always said of a share, "largest" and
    "smallest" of an amount. The writer is told so in words: without them it
    turned "the highest" into the largest number."""
    text = re.sub(r"\((under 1%|over 99%|\d+%), ((?:joint )?" + RANK + ")", rf"(\1 of its {rows}, \2", text)
    return re.sub(RANK, r"\1 share of ", text)


def points(picker, r) -> str:
    """The numbered points with their detail, as handed over by the judge."""
    text, _ = handover.points(r, picker.st.judge["handover_tokens"])
    return as_shares(text.partition(handover.LEAD + "\n")[2], picker.st.rows.many)


def own_words(picker, key: str) -> str:
    """A text of the settings, with the number of the smallest places filled in."""
    unit = picker.st.place_columns[-1]
    return prompts.fill_in(picker.st.writer[key], units=w.number(len(picker.t.values[unit]))).strip()


def prompt(picker, r, folder=None) -> str:
    """A text that the settings leave empty takes its place in the prompt with it."""
    c = picker.st.writer

    def said(key):
        return own_words(picker, key) or "\0"
    good, topic = c["heading_example"] or (None, None)
    text = prompts.fill(
        "write_answer", folder, question=r.question, background=said("background"), whole_note=said("whole_note"),
        terms="\n".join(f"- {k}: {v}" for k, v in c["terms"].items()) or "\0", read_as=read_as(picker, r),
        covers="\n".join(covers(picker, *x) for x in who(r)), points=points(picker, r),
        length=c["length"], covers_what=c["covers_what"], example=said("example"),
        part_example=f' ("{c["part_example"]}")' if c["part_example"] else "",
        heading_example=f', such as "{good}", and not just the topic, such as "{topic}"' if good else "")
    return text.replace("What some words mean:\n\0\n\n", "").replace("\0\n\n", "")


# ---- what comes back -------------------------------------------------------------------
def arrange(reply: str) -> tuple[str, bool]:
    """(the answer in reading order, whether it is whole). A reply without the
    marks is something else that was asked for, such as a speech, and stays as
    it is. A heading belongs to the text above it, as asked; where nothing
    stands above the first one, to the text below it."""
    before, *rest = MARK.split(reply.strip())
    heads, texts, overview = [], [before.strip()], ""
    for mark, said in zip(rest[::2], rest[1::2]):
        if mark == "OVERVIEW":
            overview = said.strip()
        else:
            head, _, after = said.strip().partition("\n")
            heads.append(head.strip("*# \t"))
            texts.append(after.strip())
    if not rest:
        return texts[0], bool(texts[0])
    below = bool(heads) and not texts[0] and bool(texts[-1])
    sections = zip(heads, texts[1:] if below else texts)
    whole = bool(overview and heads)
    loose = "" if below or not whole else texts[-1]      # no heading of its own; of a cut reply, half a section
    return "\n\n".join(x for x in (overview, *(f"### {h}\n{t}" for h, t in sections if t), loose) if x), whole


def plain(picker, r) -> str:
    """Without a reply that can be used: the points as they are, without their detail."""
    return "\n".join(ln for ln in points(picker, r).split("\n") if re.match(r"\d+\. ", ln))


def write(picker, r, ask) -> str:
    """The answer to a question that has its points. ``ask`` None: the prompt
    only. A reply that is empty or stops early is asked for once more. Of two
    that stop early the longer is used, and with no reply at all the points are
    the answer; both then open with what the answer covers."""
    if r.stopped or not r.points:
        return ""
    r.prompts["write"] = text = prompt(picker, r, picker.templates)
    if ask is None:
        return ""
    kept = ""
    for attempt in (1, 2):
        got, whole = arrange(ask("write", text, None) or "")
        if whole:
            r.answer = got
            return got
        r.log.append(f"write: the answer {'stops early' if got else 'is empty'} (try {attempt})")
        kept = max(kept, got, key=len)
    r.log.append("write: used the longer one" if kept else "write: fell back to the list of points")
    r.answer = "\n\n".join([*(covers(picker, *x) for x in who(r)), kept or plain(picker, r)])
    return r.answer
