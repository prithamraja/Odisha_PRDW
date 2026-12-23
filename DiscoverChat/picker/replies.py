"""Reply shapes for the three calls, and the repair. A reply never fails the
question: what cannot be read is retried once, then code's own order is used.
"""
from __future__ import annotations

import json
import re


def _numbers(n_max, count=None, at_most=None, low=1):
    a = {"type": "array", "items": {"type": "integer", "minimum": low, "maximum": n_max}}
    if count is not None:
        a.update(minItems=count, maxItems=count)
    if at_most is not None:
        a["maxItems"] = at_most
    return a


def _obj(props):
    return {"type": "object", "properties": props, "required": list(props),
            "additionalProperties": False}


def schema1(general: int, max_topics: int):
    t = _numbers(general, at_most=max_topics, low=0)
    t["minItems"] = 1
    return _obj({"names": {"type": "array", "items": {"type": "string"}}, "topics": t})


def schema2(n_lines: int, n_first: int, n_support: int):
    p = {"first": _numbers(n_lines, count=n_first)}
    if n_support:
        p["support"] = _numbers(n_lines, count=n_support)
    return _obj(p)


def schema3(n_menu: int, max_parts: int):
    return _obj({"open": _numbers(n_menu, at_most=max_parts)})


def read(text: str):
    """The JSON object in a reply, or None."""
    if not text:
        return None
    m = re.search(r"\{.*\}", text, re.S)
    if not m:
        return None
    try:
        d = json.loads(m.group(0))
    except ValueError:
        return None
    return d if isinstance(d, dict) else None


def _ints(xs):
    out = []
    for x in xs if isinstance(xs, list) else []:
        try:
            out.append(int(x))
        except (TypeError, ValueError):
            out.append(None)
    return out


def repair1(d, general: int, max_topics: int, question: str):
    """(names, topics, notes) or None when the reply cannot be used."""
    if d is None or not isinstance(d.get("topics"), list):
        return None
    notes = []
    q = question.casefold()
    names = []
    for n in d.get("names") or []:
        if isinstance(n, str) and n.strip() and n.strip().casefold() in q:
            if n.strip() not in names:
                names.append(n.strip())
        else:
            notes.append(f"name not in the question dropped: {n!r}")
    topics = []
    for t in _ints(d["topics"]):
        if t is None or not 0 <= t <= general:
            notes.append(f"topic number not on the list dropped: {t}")
        elif t not in topics:
            topics.append(t)
    if len(topics) > 1 and 0 in topics:
        topics.remove(0)
        notes.append("topic 0 given beside others: dropped")
    if len(topics) > max_topics:
        notes.append("too many topics: cut")
        topics = topics[:max_topics]
    if not topics:
        return None
    return names, topics, notes


def repair2(d, n_lines: int, n_first: int, n_support: int):
    """(first, support, notes): valid, no repeats, always full. None when
    there is nothing usable in the reply."""
    if d is None or not isinstance(d.get("first"), list):
        return None
    notes, seen, out = [], set(), {}
    for key, want in (("first", n_first), ("support", n_support)):
        keep = []
        for x in _ints(d.get(key) or []):
            if x is None or not 1 <= x <= n_lines:
                notes.append(f"{key}: number not on the list dropped: {x}")
            elif x in seen:
                notes.append(f"{key}: repeat dropped: {x}")
            elif len(keep) == want:
                notes.append(f"{key}: one too many dropped: {x}")
            else:
                seen.add(x)
                keep.append(x)
        out[key] = keep
    if not out["first"]:
        return None
    for key, want in (("first", n_first), ("support", n_support)):
        for x in range(1, n_lines + 1):
            if len(out[key]) >= want:
                break
            if x not in seen:
                seen.add(x)
                out[key].append(x)
                notes.append(f"{key}: gap filled in list order: {x}")
    return out["first"], out["support"], notes


def repair3(d, n_menu: int, max_parts: int):
    if d is None or not isinstance(d.get("open"), list):
        return None
    notes, out = [], []
    for x in _ints(d["open"]):
        if x is None or not 1 <= x <= n_menu:
            notes.append(f"part not on the menu dropped: {x}")
        elif x not in out:
            out.append(x)
    if len(out) > max_parts:
        notes.append("too many parts: cut")
    return out[:max_parts], notes
