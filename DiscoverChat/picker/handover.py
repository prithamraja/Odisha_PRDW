"""What the writer gets. By scores: one list of points, best first, with detail
from the top down as long as there is room. By picking: the first lines with full
detail, the support lines as one line each. writer.py puts it in the writer's
prompt."""
from __future__ import annotations

from . import judge

LEAD = "Main points, most important first. Do not make the same point twice."


def count_tokens(text: str) -> int:
    try:
        import tiktoken
        return len(tiktoken.get_encoding("o200k_base").encode(text))
    except Exception:
        return len(text) // 4


def text(r, limit: int | None = None) -> str:
    return points(r, limit)[0] if not r.first else picked(r)


def points(r, limit: int | None = None) -> tuple[str, list]:
    """(the text, the lines that got their detail). Every point has its one line,
    and under it the splits of it that were chosen too. Then its other detail,
    whole or not at all, from the top down until the text would pass ``limit``
    tokens. Where the list is about several names or groups of names, a point
    says which one it is about."""
    told, n = _fitted(r, limit)
    return _write(r, told, n), [j for i in r.points[:n] for j in (i, *r.joined.get(i, ())) if r.lines[j - 1].details]


def told(r, limit: int | None = None) -> list:
    """The same points in pieces: for each, its lines as they stand in the text,
    the point itself first. A line is {text, shows}, with the addresses of what
    it shows, so that a figure can be followed back to the table. The first line
    of a pattern has ``splits`` too, those that its own detail tells."""
    points, n = _fitted(r, limit)
    return [head + (rest if k < n else []) for k, (head, rest) in enumerate(points)]


def _fitted(r, limit) -> tuple[list, int]:
    """([(the lines every point has, its other detail)], how many points get that)."""
    several = len({ln.group for ln in r.lines}) > 1
    out = []
    for i in r.points:
        ln = r.lines[i - 1]
        chosen, rest = splits(ln, [r.lines[j - 1] for j in r.joined.get(i, ())])
        own = dict(text=(f"[{ln.group}] " if several and ln.group else "") + ln.text, shows=ln.shows,
                   splits=[d["split"] for d in ln.details if d.get("split")])
        out.append(([own, *chosen], rest))
    n = len(out)
    if limit:
        n, room = 0, limit - count_tokens(_write(r, out, 0))
        while n < len(out):
            rest = out[n][1]
            room -= count_tokens("\n".join(["", *_dashes(rest)])) if rest else 0
            if room < 0:
                break
            n += 1
        while n and count_tokens(_write(r, out, n)) > limit:       # counted piece by piece: make sure
            n -= 1
    return out, n


def _dashes(lines) -> list:
    return [f"   - {x['text']}" for x in lines]


def _write(r, points, n) -> str:
    """The text, with the other detail of the first ``n`` points."""
    body = [x for k, ((own, *chosen), rest) in enumerate(points)
            for x in [f"{k + 1}. {own['text']}", *_dashes(chosen), *(_dashes(rest) if k < n else [])]]
    return "\n".join([f"Question: {r.question}", "", LEAD, *body, *opened(r)])


def splits(fact, chosen: list) -> tuple[list, list]:
    """(the lines of a fact's chosen splits, the fact's other detail). A split is
    told once, by the fact's own detail, which has the amounts too; what only the
    split's line shows is added to it. Notes on a split go with the other detail."""
    out, told, notes = [], [], []
    for ln in chosen:
        own = [d for d in judge.told_by(fact, ln) if d not in told]
        shown = [*fact.shows, *(s for d in own for s in d["shows"])]
        out += own
        more = [x for x in ln.pieces if not all(s in shown for s in x["shows"])]
        out[-1] = dict(out[-1], text=" ".join([out[-1]["text"], *(x["text"] for x in more)]),
                       shows=[*out[-1]["shows"], *(s for x in more for s in x["shows"])])
        told += own
        notes += ln.details
    return out, notes + [d for d in fact.details if d not in told]


def picked(r) -> str:
    out = [f"Question: {r.question}", "",
           "Main points, most important first. Lead with these."]
    for k, i in enumerate(r.first, 1):
        ln = r.lines[i - 1]
        out.append(f"{k}. {ln.text}")
        out += [f"   - {d['text']}" for d in ln.details]
    if r.support:
        out += ["", "Support. Use any that help; leave out the rest."]
        out += [f"- {r.lines[i - 1].text}" for i in r.support]
    return "\n".join(out + opened(r))


def opened(r) -> list:
    out = []
    for o in r.opened:
        out += ["", f"Inside {o['label']}"]
        out += [f"- {ln.text}" for ln in o["lines"]]
    return out
