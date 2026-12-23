"""What the writer gets. By scores: one list of points, best first, with detail
from the top down as long as there is room. By picking: the first lines with full
detail, the support lines as one line each. Built and measured here; no writer
runs."""
from __future__ import annotations


def count_tokens(text: str) -> int:
    try:
        import tiktoken
        return len(tiktoken.get_encoding("o200k_base").encode(text))
    except Exception:
        return len(text) // 4


def text(r, limit: int | None = None) -> str:
    return points(r, limit)[0] if not r.first else picked(r)


def points(r, limit: int | None = None) -> tuple[str, list]:
    """(the text, the lines that got their detail). Every point has its one line.
    Then its detail, whole or not at all, from the top down until the text would
    pass ``limit`` tokens. Where the list is about several names or groups of
    names, a point says which one it is about."""
    several = len({ln.group for ln in r.lines}) > 1
    heads, details = [], []
    for k, i in enumerate(r.points, 1):
        ln = r.lines[i - 1]
        heads.append(f"{k}. " + (f"[{ln.group}] " if several and ln.group else "") + ln.text)
        details.append([f"   - {d['text']}" for d in ln.details])

    def write(n):                             # with the detail of the first n points
        body = [x for k, h in enumerate(heads) for x in [h, *(details[k] if k < n else [])]]
        return "\n".join([f"Question: {r.question}", "",
                          "Main points, most important first. Do not make the same point twice.",
                          *body, *opened(r)])
    n = len(heads)
    if limit:
        n, room = 0, limit - count_tokens(write(0))
        while n < len(heads):
            room -= count_tokens("\n".join(["", *details[n]])) if details[n] else 0
            if room < 0:
                break
            n += 1
        while n and count_tokens(write(n)) > limit:       # counted piece by piece: make sure
            n -= 1
    return write(n), [i for i, d in list(zip(r.points, details))[:n] if d]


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
