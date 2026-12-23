"""The judge: the model scores every line, and code does the rest.

The model gives each line three scores (does it answer the question, does it
matter for what the reader does next, does it set the place apart) and says
which earlier line makes the same point. Code drops the weak lines, takes out
repeats, adds up, sorts and cuts.
"""
from __future__ import annotations

import random
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field

from . import prompts, replies


@dataclass
class Choice:
    points: list = field(default_factory=list)     # line numbers, best first
    dropped: dict = field(default_factory=dict)    # line -> the score it was dropped for
    spared: list = field(default_factory=list)     # low on MATTERS, but kept for another score
    repeats: dict = field(default_factory=dict)    # line -> the line kept instead of it
    links: list = field(default_factory=list)      # (line, earlier line, "" or why it was ignored)


def ask_scores(picker, r, ask) -> dict | None:
    """{line: (answers, matters, unusual, same as)} for every line, from one call
    or from several at the same time. None when a reply cannot be used."""
    c, n = picker.st.judge, len(r.lines)
    order = list(range(1, n + 1))
    if c["shuffle"] is not None:
        random.Random(c["shuffle"]).shuffle(order)
    hands = [h for k in range(c["calls"]) if (h := order[k::c["calls"]])]    # dealt out in turn

    def one(k, hand):
        """The numbers in a prompt always run from 1; here they turn back into lines."""
        got = picker._call(r, ask, "judge" if len(hands) == 1 else f"judge_{k}",
                           prompts.score(picker.st, r.question, [r.lines[i - 1] for i in hand],
                                         picker.templates),
                           replies.schema_scores(len(hand), c["fixed_rows"]),
                           lambda d: replies.repair_scores(d, len(hand), c["may_miss"]))
        return got and {hand[i - 1]: (*s, hand[same - 1] if same else 0)
                        for i, (*s, same) in got[0].items()}
    with ThreadPoolExecutor(len(hands)) as ex:
        got = list(ex.map(one, range(1, len(hands) + 1), hands))
    if not all(got):
        return None
    rows = {i: s for g in got for i, s in g.items()}
    for i in set(order) - set(rows):
        r.log.append(f"judge: line {i} has no row: scored {c['no_row']}")
        rows[i] = (*c["no_row"], 0)
    return dict(sorted(rows.items()))


def total(c: dict, s) -> float:
    return c["weight_answers"] * s[0] + c["weight_matters"] * s[1] + c["weight_unusual"] * s[2]


def cannot_repeat(a, b) -> str:
    """Why two lines are two points, whatever the model says; or nothing."""
    if a.heading == b.heading == "Facts":
        return "both are facts"               # built so that they never tell the same
    return "" if a.about == b.about else "about different names"


def choose(lines: list, rows: dict, c: dict) -> Choice:
    """From the scores to the points: drop, take out repeats, add up, sort, cut."""
    out = Choice()
    rank = lambda i: (-total(c, rows[i]), *(-x for x in rows[i][:3]), i)
    for i, (answers, matters, unusual, _) in rows.items():
        if answers < c["min_answers"]:
            out.dropped[i] = "answers"
        elif matters < c["min_matters"]:
            if max(answers, unusual) >= c["stays_at"]:
                out.spared.append(i)
            else:
                out.dropped[i] = "matters"
    group = {i: {i} for i in rows}            # lines linked by "same as", one set for each group
    for i, (*_, same) in rows.items():
        if same:
            why = cannot_repeat(lines[i - 1], lines[same - 1])
            out.links.append((i, same, why))
            if not why and group[i] is not group[same]:
                group[i] |= group[same]
                for j in group[i]:
                    group[j] = group[i]
    kept = []
    for i in sorted((i for i in rows if i not in out.dropped), key=rank):     # best of its group first
        best = next((j for j in kept if j in group[i] and not cannot_repeat(lines[i - 1], lines[j - 1])), None)
        if best:
            out.repeats[i] = best
        else:
            kept.append(i)
    out.points = kept[:c["max_lines"]]
    return out
