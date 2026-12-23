"""Numbers and names in plain words. The deployment's settings hold the
currency and the words; nothing here belongs to one deployment."""
from __future__ import annotations


def pct(x) -> str:
    if x is None:
        return "no figure"
    p = x * 100
    if 0 < p < 0.5:
        return "under 1%"
    if 99.5 <= p < 100:
        return "over 99%"
    return f"{p:.0f}%"


def number(x) -> str:
    if x is None:
        return "no figure"
    if abs(x - round(x)) < 1e-9:
        return f"{int(round(x)):,}"
    return f"{x:,.1f}"


def money(x, spec) -> str:
    if x is None:
        return "no figure"
    pre = spec.get("prefix", "")
    for step in spec.get("steps", []):
        if abs(x) >= step["at"]:
            return f"{pre}{x / step['at']:,.{step.get('decimals', 2)}f} {step['word']}"
    return f"{pre}{x:,.0f}"


def ordinal(n: int) -> str:
    teens = 10 <= n % 100 <= 20
    return f"{n}{'th st nd rd'.split()[n % 10] if n % 10 < 4 and not teens else 'th'}"


def rank(hi: int, lo: int, of: int, many: str, top="highest", bottom="lowest") -> str:
    """The rank from the nearer end: "3rd highest of 20 towns"."""
    if hi <= lo:
        return f"{'the ' + top if hi == 1 else ordinal(hi) + ' ' + top} of {of} {many}"
    return f"{'the ' + bottom if lo == 1 else ordinal(lo) + ' ' + bottom} of {of} {many}"


def join(items) -> str:
    items = list(items)
    if len(items) < 2:
        return "".join(items)
    return ", ".join(items[:-1]) + " and " + items[-1]


def either(items) -> str:
    items = list(items)
    if len(items) < 2:
        return "".join(items)
    return ", ".join(items[:-1]) + " or " + items[-1]


def cap(s: str) -> str:
    return s[:1].upper() + s[1:]
