"""The graphs of an answer: a split that its sentences give figures of, drawn
whole by code. The rules are those of the first report (``DiscoverChat/layout.py``).
The writer is asked for nothing, and every number is worked out from the table
and worded as the points word it.
"""
from __future__ import annotations

from collections import Counter

from . import words as w


def breakdown(picker, split: dict) -> dict | None:
    """One split in full, the largest first. None for an average, which has no parts."""
    st, t, facts = picker.st, picker.t, picker.facts
    m, by, sc = split["measure"], split["by"], picker.facts.scope(None, [tuple(x) for x in split["where"]])
    s = st.subject(split["subject"]) if split["subject"] else None
    key = facts.amount_key(s, m) if s else m
    if t.is_average(key) or by not in t.codes:
        return None
    if s:
        found = [(d["member"], d["amount"], d["share"]) for d in facts.parts_of(sc, s, key, by)]
    else:
        amounts = {v: a for v, (a, _, _) in t.split(sc.mask, by, key).items() if a is not None}
        whole = sum(amounts.values())
        found = [(v, a, a / whole) for v, a in sorted(amounts.items(), key=lambda x: (-x[1], x[0]))] if whole else []
    total, gap = sum(a for _, a, _ in found), s is not None and s.kind == "gap"
    if not found or not total:
        return None
    blank, side = st.not_recorded(by), s.direction.get("below" if total > 0 else "above") if gap else None
    amount = facts.fmt(key, abs(total) if gap else total)
    return dict(
        label=facts._title(s, m) if s else w.cap(st.measure_name(m)), by=st.kind_one(by), scope=w.cap(st.say_group([], sc.narrow)),
        total=f"{amount} {side}" if side else amount, direction=side, time=by == st.roles.time,
        one_sign=len({a > 0 for _, a, _ in found if a}) == 1,
        parts=[dict(member=w.cap(st.say(by, v)), name=str(v), fraction=abs(share), share=w.pct(abs(share)),
                    value=facts.fmt(key, abs(a) if gap else a), zero=not a, role="not_recorded" if v in blank else "member")
               for v, a, share in found])


def _bar(p) -> dict:
    return {k: p[k] for k in ("member", "fraction", "share", "value", "role")}


def _bars(b, c) -> dict:
    """The largest parts. A part with nothing in it is not drawn, but a year with
    nothing in it is, and years stand in their order. What is not recorded is
    always drawn, however small."""
    real, blank = ([p for p in b["parts"] if (p["role"] == "member") is on] for on in (True, False))
    if b["time"]:
        kept = sorted(real[:c["time_bars"]], key=lambda p: p["name"])
    else:
        kept = [p for p in real if not p["zero"]][:c["bars"]]
    return dict(kind="time" if b["time"] else "ranked", shown=len(kept), of=len(real), bars=[_bar(p) for p in [*kept, *blank]],
                **{k: b[k] for k in ("label", "by", "scope", "total", "direction")})


def _compare(group, c) -> dict:
    """Splits of the same two parts, a row for each measure. The first row says
    which part stands first."""
    order = [p["name"] for p in group[0]["parts"]]
    return dict(kind="compare", by=group[0]["by"], scope=group[0]["scope"], members=[p["member"] for p in group[0]["parts"]],
                rows=[dict(id=b["id"], label=b["label"], total=b["total"], direction=b["direction"],
                           parts=[_bar(next(p for p in b["parts"] if p["name"] == n)) for n in order])
                      for b in group[:c["rows"]]])


def cited(picker, reader, links: list) -> list:
    """The splits that the answer gives figures of, each with ``weight``, how
    many, ``row``, the line of the first, and ``id``, the source that tells it."""
    out, seen = {}, {}
    for link in links:
        for split in link.source.splits:
            at = (split["subject"], split["measure"], split["by"], str(split["where"]))
            if at not in seen:
                seen[at] = breakdown(picker, split)
            b = seen[at]
            hit = [p for p in b["parts"] if link.figure in [f for x in (p["value"], p["share"]) for *_, f in reader.figures(x)]
                   and p["member"].lower() in link.source.text.lower()] if b else []
            if not hit:
                continue
            same = (b["by"], tuple((p["name"], p["value"]) for p in b["parts"]))      # told by two measures: one graph
            x = out.setdefault(same, dict(b, id=link.source.key, weight=0, row=link.row, order=(link.source.point, link.source.line),
                                          key=(split["by"], frozenset(p["name"] for p in b["parts"]), str(sorted(split["where"])))))
            x["weight"] += 1
            break
    return list(out.values())


def panels(splits: list, c: dict, points: int) -> list:
    """The graphs, those with the most figures in the text first, and of equal
    ones the one of the earlier point. ``c``: the limits, ``most`` graphs, or
    ``few`` where the answer has fewer than ``enough`` points."""
    pairs, out = {}, []
    for b in sorted(splits, key=lambda b: (-b["weight"], b["order"])):
        if not b["one_sign"] or len(b["parts"]) < 2:
            continue
        if len(b["parts"]) == 2:
            pairs.setdefault(b["key"], []).append(b)
        else:
            out.append((-b["weight"], b["order"], b["row"], [b["id"]], dict(_bars(b, c), id=b["id"])))
    for group in pairs.values():
        used = group[:c["rows"]]
        out.append((-sum(b["weight"] for b in used), min(b["order"] for b in used), min(b["row"] for b in used),
                    [b["id"] for b in used], _compare(used, c)))
    out.sort(key=lambda x: x[:2])
    return [dict(panel, ids=ids, row=row) for _, _, row, ids, panel in out[:c["most" if points >= c["enough"] else "few"]]]
