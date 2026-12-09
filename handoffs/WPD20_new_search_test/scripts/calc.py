# -*- coding: utf-8 -*-
"""WP-D20 revision 4 step 8: the writer's calculator (test only).

Offered to the writer on the comparison questions (TWO-01 to TWO-03) only.
  operations  difference, ratio, percentage_of, percentage_change, sum
  operands    each a figure written exactly as it appears in a record handed
              to the writer on this turn (a place-sheet line, a fact line or
              its figures block), with that record's id. Code checks both:
              the record is one of this turn's, and the figure is in it (the
              written figure, unit included, and its numeral as the number
              check reads numerals). Any other number is refused.
  result      code does the arithmetic and returns it with a new id
              (calc-1, calc-2, ...) and the operands it used. Money is
              written as the service writes money (Rs ... lakh / crore),
              shares with one decimal, counts as whole numbers.

The number check (checks.check_citations) is wrapped in this process only:
the turn's calculator results are handed to it as extra records, the way
place facts are, so a figure that comes from a result cited in the same
sentence binds to it. Nothing in the service changes.
"""
from __future__ import annotations

import re
import threading
from types import SimpleNamespace

import common  # noqa: F401  (sys.path)

TOOL = {
    "name": "calculator",
    "description": (
        "Do one calculation on figures that appear in the records you were "
        "given. Each operand must be a figure copied exactly as a record "
        "writes it (for example 'Rs 7.65 crore', '23.0%', '852'), with the "
        "id of that record. Returns the result with a new id such as "
        "calc-1; cite that id in the sentence that uses the result. "
        "Operations: difference (first minus second), ratio (first divided "
        "by second), percentage_of (first as a percentage of second), "
        "percentage_change (from first to second), sum (all operands). "
        "Operands of one call must be the same kind: all money, all counts "
        "or all percentages."),
    "input_schema": {
        "type": "object",
        "properties": {
            "operation": {"type": "string",
                          "enum": ["difference", "ratio", "percentage_of",
                                   "percentage_change", "sum"]},
            "operands": {
                "type": "array", "minItems": 2, "maxItems": 12,
                "items": {
                    "type": "object",
                    "properties": {
                        "record_id": {"type": "string"},
                        "figure": {"type": "string"}},
                    "required": ["record_id", "figure"],
                    "additionalProperties": False}}},
        "required": ["operation", "operands"],
        "additionalProperties": False},
}

TOOL_NOTE = (
    "For this comparison you also have a calculator tool. Use it when a "
    "comparison needs a figure that no record states (a difference, a ratio, "
    "a share of a total, a change, a sum). Give it figures copied exactly "
    "from the records, each with its record's id. It returns the result "
    "with an id such as [calc-1]: tag the sentence that uses that result "
    "with that id, as you tag records. Apart from calculator results, the "
    "rule above stands: do not work out any number yourself.")

_LAST_LINE = "Return only the finished prose."
_REC = re.compile(r"^\[([^\[\]\n]{1,60})\] (.*)$")
_FIG = re.compile(r"^(Rs\.?\s*)?(-?\d[\d,]*(?:\.\d+)?)\s*(crore|lakh)?\s*(%)?$",
                  re.I)
_tl = threading.local()
_sessions = {}
_lock = threading.Lock()


def with_tool_note(prompt: str) -> str:
    head, sep, tail = prompt.rpartition(_LAST_LINE)
    if not sep:
        return prompt + "\n\n" + TOOL_NOTE
    return head + TOOL_NOTE + "\n\n" + _LAST_LINE + tail


def records_in(prompt: str) -> dict:
    """id -> text of every record line in the writer's request (a record's
    indented note line is added to its text)."""
    out, last = {}, None
    for line in prompt.splitlines():
        m = _REC.match(line)
        if m:
            last = m.group(1).strip()
            out[last] = m.group(2)
        elif last and line.startswith("    ("):
            out[last] += " " + line.strip()
        else:
            last = None if not line.strip() else last
    return out


def _fmt_money(rupees: float) -> str:
    from phase5g_profile_sheets import fmt_money
    return fmt_money(rupees)


def _fmt(kind: str, v: float) -> str:
    if kind == "money":
        return _fmt_money(v)
    if kind == "share":
        return f"{v:.1f}%"
    return f"{int(round(v)):,}" if abs(v - round(v)) < 1e-9 else f"{v:,.1f}"


class Session:
    """One writer turn's calculator: its records, its results."""

    def __init__(self, turn_id: str):
        self.turn_id = turn_id
        self.records = {}
        self.facts = []
        self.calls = []

    @classmethod
    def for_turn(cls, turn_id: str, prompt: str) -> "Session":
        with _lock:
            s = _sessions.get(turn_id)
            if s is None:
                s = _sessions[turn_id] = cls(turn_id)
        s.records = records_in(prompt)
        set_current(s)
        return s

    def operand(self, op: dict):
        from DiscoverChat import checks
        rid = str(op.get("record_id", "")).strip().strip("[]")
        fig = re.sub(r"\s+", " ", str(op.get("figure", "")).strip())
        if rid not in self.records:
            raise ValueError(f"record {rid!r} is not one of the records "
                             f"handed to you")
        text = checks.normalize_dashes(re.sub(r"\s+", " ", self.records[rid]))
        m = _FIG.match(fig)
        if not m:
            raise ValueError(f"figure {fig!r} is not a single figure "
                             f"(write it as the record does, e.g. "
                             f"'Rs 7.65 crore', '23.0%', '852')")
        token = m.group(2).lstrip("-")
        if token not in checks.numerals(text) or fig.lower() not in text.lower():
            raise ValueError(f"figure {fig!r} does not appear in record "
                             f"{rid}")
        value = float(m.group(2).replace(",", ""))
        unit = (m.group(3) or "").lower()
        if m.group(1) or unit:
            kind = "money"
            value *= {"crore": 1e7, "lakh": 1e5}.get(unit, 1.0)
        elif m.group(4):
            kind = "share"
        else:
            kind = "count"
        return rid, fig, kind, value

    def run(self, name: str, inp: dict):
        """Tool handler: (text for the model, is_error)."""
        call = {"input": inp}
        try:
            if name != "calculator":
                raise ValueError(f"unknown tool {name!r}")
            opn = inp.get("operation")
            ops = [self.operand(o) for o in inp.get("operands") or []]
            if len(ops) < 2:
                raise ValueError("give at least two operands")
            kinds = {o[2] for o in ops}
            if len(kinds) != 1:
                raise ValueError("operands must be the same kind (all money, "
                                 "all counts or all percentages)")
            kind = kinds.pop()
            vals = [o[3] for o in ops]
            figs = [o[1] for o in ops]
            if opn != "sum" and len(ops) != 2:
                raise ValueError(f"{opn} takes exactly two operands")
            a, b = vals[0], vals[-1]
            if opn == "difference":
                d = a - b
                if kind == "share":
                    res = f"{abs(d):.1f} percentage points"
                else:
                    res = _fmt(kind, abs(d))
                more = ("the first is larger" if d > 0 else
                        "the second is larger" if d < 0 else "they are equal")
                sentence = (f"The difference between {figs[0]} and {figs[1]} "
                            f"is {res} ({more}).")
            elif opn == "ratio":
                if b == 0:
                    raise ValueError("the second operand is zero")
                r = a / b
                res = f"{r:.2f}" if r < 1 else f"{r:.1f}"
                sentence = f"{figs[0]} is {res} times {figs[1]}."
            elif opn == "percentage_of":
                if kind == "share":
                    raise ValueError("percentage_of takes money or counts")
                if b == 0:
                    raise ValueError("the second operand is zero")
                res = f"{a / b * 100:.1f}%"
                sentence = f"{figs[0]} is {res} of {figs[1]}."
            elif opn == "percentage_change":
                if kind == "share":
                    raise ValueError("percentage_change takes money or "
                                     "counts; for percentages use difference")
                if a == 0:
                    raise ValueError("the first operand is zero")
                c = (b - a) / a * 100
                res = f"{abs(c):.1f}%"
                sentence = (f"From {figs[0]} to {figs[1]} is "
                            f"{res} {'higher' if c >= 0 else 'lower'}.")
            elif opn == "sum":
                if kind == "share":
                    raise ValueError("sum takes money or counts")
                res = _fmt(kind, sum(vals))
                sentence = f"{' plus '.join(figs)} is {res}."
            else:
                raise ValueError(f"unknown operation {opn!r}")
            with _lock:
                cid = f"calc-{len(self.facts) + 1}"
                fact = SimpleNamespace(
                    id=cid, row="CALC", sentence=sentence, note="",
                    is_place_fact=True, is_decomposition=False, data={},
                    operands=[o[0] for o in ops],
                    display_sentence=lambda s=sentence: s)
                self.facts.append(fact)
            call.update(ok=True, id=cid, sentence=sentence,
                        operands=[o[0] for o in ops])
            self.calls.append(call)
            return (f"[{cid}] {sentence} Tag the sentence that uses this "
                    f"result with [{cid}].", False)
        except ValueError as exc:
            call.update(ok=False, refused=str(exc))
            self.calls.append(call)
            return f"Refused: {exc}", True


def set_current(session) -> None:
    _tl.session = session


def current():
    return getattr(_tl, "session", None)


def all_sessions() -> dict:
    return dict(_sessions)


_installed = False


def install_check() -> None:
    """Wrap checks.check_citations in this process: the current turn's
    calculator results join the place facts. Turns without a calculator
    session are untouched."""
    global _installed
    if _installed:
        return
    from DiscoverChat import checks
    real = checks.check_citations

    def wrapped(prose, findings, **kw):
        s = current()
        if s is not None and s.facts:
            kw["place_facts"] = list(kw.get("place_facts") or []) + list(s.facts)
        return real(prose, findings, **kw)

    checks.check_citations = wrapped
    _installed = True
