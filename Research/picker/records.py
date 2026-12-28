"""What opens when a figure of an answer is followed: the line it was taken
from, and the figures behind that line, worked out again from the table.

They are kept with the answer, so that a link shows what the answer was written
from, also after the data is refreshed. They are kept for a set time: then the
link opens nothing and the file is deleted.
"""
from __future__ import annotations

import json
import re
import time
from contextlib import suppress
from datetime import date
from pathlib import Path

from . import charts
from . import words as w

ID = re.compile(r"a-([0-9a-f]{12})-(\d+)-(\d+)-(\d+)")        # the answer, the point, its line, the part of the line


def title(source, first: str) -> str:
    """What a point is about: the start of its line."""
    return re.split(r"[:.] ", re.sub(r"^\[[^]]*\] ", "", first))[0]


def about(picker, source) -> str:
    """Whose figures they are, for a line of facts; the others say it themselves."""
    say = [picker.st.say_group([a["name"]] if a["name"] else [], [tuple(x) for x in a.get("part", [])])
           for a in source.shows if "subject" in a]
    return w.cap(w.join(dict.fromkeys(say))) if say else ""


def sentence(picker, link, first: str) -> str:
    """The part of the line that holds the figure, with what it is about."""
    s, labels = link.source, list(link.label)
    if not s.line or about(picker, s):
        head = title(s, first)
        kinds = {picker.st.kind_one(x["by"]).lower() for x in s.splits}
        labels = [x for x in labels if x not in (head, first.split(": ")[0])]
        if labels and labels[0].lower() in kinds:
            head, labels = f"{head} by {labels[0]}", labels[1:]
        labels = [head, *labels] if link.part != head else labels
    return f"{', '.join(labels)}: {link.part}" if labels else link.part


# ---- the figures behind a line ---------------------------------------------------------
def tables(picker, source) -> list:
    """Where the line gives a rank, all those it is ranked among; then each split
    that the line tells, in full."""
    out = [t for x in source.splits if (t := _split(picker, x))]
    named = [a for a in source.shows if a.get("name") and "subject" in a]
    held = [a for a in named if a.get("stage") or a.get("grouping") and picker.st.subject(a["subject"]).kind == "blanks"]
    if named and (held or not source.splits or not source.line):
        among = _among(picker, (held or named)[0], {tuple(a["name"]) for a in named})
        out = [among, *out] if among else out
    return out


def _split(picker, x) -> dict | None:
    b, facts, st = charts.breakdown(picker, x), picker.facts, picker.st
    if not b:
        return None
    s = st.subject(x["subject"]) if x["subject"] else None
    rates = facts.rate_split(s, x["measure"], picker.t.where(x["where"]), x["by"]) if s else {}
    full = [p for p in b["parts"] if not p["zero"]]
    none = f"; {len(b['parts']) - len(full)} more with nothing" if len(full) < len(b["parts"]) else ""
    head = [w.cap(b["by"]), b["label"], "Share", *([w.cap(s.rate_name or "rate")] if rates else [])]
    return dict(title=f"{b['label']} by {b['by']}, {b['scope'][:1].lower() + b['scope'][1:] if not x['where'] else b['scope']}",
                note=f"Total: {b['total']}{none}", head=head,
                rows=[[p["member"], p["value"], p["share"], *([w.pct(rates[p["name"]][0]) if p["name"] in rates else ""] if rates else [])]
                      for p in full], marked=[])


def _among(picker, a, names) -> dict | None:
    """The name beside the others of its kind, by the figure that it is ranked on."""
    st, t, facts = picker.st, picker.t, picker.facts
    s, col, narrow = st.subject(a["subject"]), a["name"][0], [tuple(x) for x in a.get("part", [])]
    peers = facts.peer_mask(facts.scope(tuple(a["name"]), narrow))
    inside = (s.column, a["stage"]) if a.get("stage") else (a["grouping"], a["member"]) if a.get("grouping") else None
    if inside:                                    # the rows at a stage, or without a record
        rows = {v: n for v, (_, n, _) in t.split(peers, col, t.count).items()}
        held = {v: n for v, (_, n, _) in t.split(peers & t.member(*inside), col, t.count).items()}
        values = {v: (w.number(held.get(v, 0)), held.get(v, 0) / n) for v, n in rows.items()}
        label, rate = f"{w.cap(st.say(*inside))}, {st.rows.many}", f"Share of its {st.rows.many}"
    elif s.kind in ("stages", "blanks"):
        return None
    else:
        m = a.get("measure") or t.count
        key, rates = facts.amount_key(s, m), facts.rate_split(s, a.get("measure"), peers, col)
        amounts = {v: x for v, (x, _, _) in t.split(peers, col, key).items() if x is not None}
        words = (lambda x: facts._gap_words(s, x)) if s.kind == "gap" else (lambda x: facts.fmt(key, x))
        values = {v: (words(x), rates[v][0] if v in rates else x) for v, x in amounts.items()}
        label, rate = facts._title(s, m), w.cap(s.rate_name or "rate") if rates else ""
    if len(values) < 2:
        return None
    order = sorted(values, key=lambda v: (-values[v][1], v))
    where = w.cap(st.say_all(narrow)) + ", " if narrow else ""
    return dict(title=f"{where}{label} by {st.kind_one(col)}", note=f"The highest {'share' if rate else 'amount'} first.",
                head=[w.cap(st.kind_one(col)), label, *([rate] if rate else [])],
                rows=[[w.cap(st.say(col, v)), values[v][0], *([w.pct(values[v][1])] if rate else [])] for v in order],
                marked=[w.cap(st.say(*n)) for n in sorted(names)])


# ---- kept with the answer ----------------------------------------------------------------
class Records:
    def __init__(self, picker, folder, hours: float = 48):
        self.picker, self.folder, self.hours = picker, Path(folder), hours
        self.folder.mkdir(parents=True, exist_ok=True)
        self.clear()

    def _past(self, path) -> bool:
        return time.time() - path.stat().st_mtime > self.hours * 3600

    def clear(self):
        """Deletes the files that are past their time, and no other file of the
        folder. One that another program holds open goes the next time."""
        for path in self.folder.glob("*.json"):
            with suppress(OSError):
                if re.fullmatch(r"[0-9a-f]{12}", path.stem) and self._past(path):
                    path.unlink()

    def keep(self, turn: str, question: str, given: list, links: list) -> dict:
        """{(point, line, part): what a card shows} for each figure's source."""
        self.clear()
        first = {s.point: s.text for s in given if not s.line}
        cards, used = {}, {}
        for x in links:
            s = x.source
            used.setdefault(s.key, dict(tables=tables(self.picker, s)))
            cards.setdefault((s.point, s.line, x.at), dict(
                id=f"a-{turn}-{s.key}-{x.at}", sentence=s.text, display_sentence=sentence(self.picker, x, first[s.point]),
                scope=about(self.picker, s) if s.point else "", standing=""))
        lines = {}
        for s in given:
            lines.setdefault(str(s.point), []).append(s.text)
        parts = {c["id"]: c["display_sentence"] for c in cards.values()}
        text = json.dumps(dict(question=question, made=date.today().isoformat(), lines=lines, sources=used, parts=parts), ensure_ascii=False)
        (self.folder / f"{turn}.json").write_text(text, encoding="utf-8")
        return cards

    def get(self, record_id: str) -> dict | None:
        m = ID.fullmatch(record_id)
        path = m and self.folder / f"{m[1]}.json"
        if not m or not path.is_file() or self._past(path):
            return None
        kept, point, line = json.loads(path.read_text(encoding="utf-8")), m[2], int(m[3])
        if record_id not in kept["parts"]:
            return None
        lines, says, tables = kept["lines"][point], kept["parts"][record_id], kept["sources"][f"{point}-{line}"]["tables"]
        for t in tables:                          # the rows that the part names
            t["marked"] += [n for n, *_ in t["rows"] if re.search(rf"(?<!\w){re.escape(n)}(?!\w)", says, re.I)]
        return dict(id=record_id, question=kept["question"], made=kept["made"], says=says, line=lines[line],
                    point=lines[0] if line else "", rest=[t for i, t in enumerate(lines) if i not in (0, line)],
                    covers=kept["lines"]["0"], tables=tables)
