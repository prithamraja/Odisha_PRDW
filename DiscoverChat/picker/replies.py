"""Reply shapes for the calls, and the repair. A reply never fails the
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


NOT_SAID = "not said"


def schema_read(kinds: list, n_topics: int, max_topics: int, want=("names", "topics")):
    """One call asks for both, and may ask for the subject before them; two
    calls ask for one each."""
    p = {}
    if "subject" in want:                     # first, so that it is written first
        p["subject"] = {"type": "string"}
    if "names" in want:
        text = {"type": "string"}
        p["names"] = {"type": "array", "items": _obj(
            {"words": text, "kind": {"type": "string", "enum": [*kinds, NOT_SAID]}, "name": text})}
    if "topics" in want:
        p["topics"] = dict(_numbers(n_topics, at_most=max_topics, low=0), minItems=1)
    return _obj(p)


def schema2(n_lines: int, n_first: int, n_support: int):
    p = {"first": _numbers(n_lines, count=n_first)}
    if n_support:
        p["support"] = _numbers(n_lines, count=n_support)
    return _obj(p)


def schema_scores(n_lines: int, fixed_rows=True):
    """One row for each line: [line, three scores, the earlier line it repeats or 0].
    ``fixed_rows`` pins each row's line number: a small model may otherwise leave it
    out. A long shape, which some hosts add to the prompt."""
    if not fixed_rows:
        row = dict(_numbers(max(n_lines, 10), low=0), minItems=5, maxItems=5)
        return _obj({"scores": {"type": "array", "items": row, "minItems": n_lines, "maxItems": n_lines}})
    whole = lambda low, high: {"type": "integer", "minimum": low, "maximum": high}
    row = lambda i: {"type": "array", "items": False, "minItems": 5, "maxItems": 5,
                     "prefixItems": [{"type": "integer", "const": i}, *[whole(1, 10)] * 3, whole(0, i - 1)]}
    return _obj({"scores": {"type": "array", "items": False, "minItems": n_lines, "maxItems": n_lines,
                            "prefixItems": [row(i) for i in range(1, n_lines + 1)]}})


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


def repair_subject(d):
    """(subject, notes). Without a subject the rest of the reply still counts."""
    s = d.get("subject")
    return (s.strip(), []) if isinstance(s, str) else ("", ["no subject in the reply"])


def repair_names(d):
    """([{words, kind, name}], notes) or None when the reply cannot be used.
    Whether the words are in the question, and what they mean, is for names.py."""
    if d is None or not isinstance(d.get("names"), list):
        return None
    ok = [x for x in d["names"] if isinstance(x, dict) and x.get("words")]
    for x in ok:
        if x.get("kind") == NOT_SAID:
            x["kind"] = ""
    n = len(d["names"]) - len(ok)
    return ok, [f"{n} name entries without words dropped"] if n else []


def repair_topics(d, n_topics: int, max_topics: int):
    """(topics, notes) or None when the reply cannot be used."""
    if d is None or not isinstance(d.get("topics"), list):
        return None
    notes, topics = [], []
    for t in _ints(d["topics"]):
        if t is None or not 0 <= t <= n_topics:
            notes.append(f"topic number not on the list dropped: {t}")
        elif t not in topics:
            topics.append(t)
    if len(topics) > 1 and 0 in topics:
        topics.remove(0)
        notes.append("topic 0 given beside others: dropped")
    if len(topics) > max_topics:
        notes.append("too many topics: cut")
        topics = topics[:max_topics]
    return (topics, notes) if topics else None


def repair_read(d, n_topics: int, max_topics: int):
    """Both parts of the one-call reply: (names, topics, notes)."""
    a, b = repair_names(d), repair_topics(d, n_topics, max_topics)
    return None if a is None or b is None else (a[0], b[0], a[1] + b[1])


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


def repair_scores(d, n_lines: int, may_miss: float):
    """({line: (answers, matters, unusual, the earlier line it repeats or 0)}, notes).
    None when more lines than ``may_miss`` have no row that can be used."""
    if d is None or not isinstance(d.get("scores"), list):
        return None
    notes, rows = [], {}
    for raw in d["scores"]:
        x = _ints(raw)
        if len(x) != 5 or None in x or not 1 <= x[0] <= n_lines or not all(1 <= v <= 10 for v in x[1:4]):
            notes.append(f"row out of range ignored: {raw}")
        elif x[0] in rows:
            notes.append(f"second row for a line ignored: {raw}")
        else:
            if not 0 <= x[4] < x[0]:
                notes.append(f"same as a line that is not an earlier one, ignored: {raw}")
                x[4] = 0
            rows[x[0]] = tuple(x[1:])
    if n_lines - len(rows) > may_miss * n_lines:
        return None
    return rows, notes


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
