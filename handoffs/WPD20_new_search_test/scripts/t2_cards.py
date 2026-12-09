# -*- coding: utf-8 -*-
"""WP-D20 T2: make the cards (code only). Loose grouping, one line per slice.

    python DiscoverChat/experiments/wpd20/t2_cards.py [--input clean|clean_gap]

A story = same split, same compared group, same family of measures, same
direction (top / bottom / even) and same leading value. One card per story.
Inside a card:
  headline   the line whose slice has the most rows, naming that slice
  clean      one line listing the other slices where the rule holds with no
             odd one out
  lines      one line per other slice (and per measure where they differ)
             with its odd ones out: "has X instead", then "a different kind
             of pattern", then "no clear leader". Nothing folded away.
  repeat     names that are the odd one out in two or more slices of the card
Each line says its measure(s), its slice and "n of m".
Check: every real odd one out of every source finding is on its card.

Writes local_only/wpd20/cards_<input>.pkl and cards_<input>_counts.json.
"""
from __future__ import annotations

import argparse
import collections
import pickle
import time

from common import (BOTTOM, FAMILY, OUT, TOP, group_word, member_name,
                    phrase, save_json, slice_name, value_label)

PATTERN_ORDER = {"OUTSTANDING_1": 0, "ATTRIBUTION": 1, "TOP_TWO": 2,
                 "OUTSTANDING_LAST": 3, "LAST_TWO": 4, "EVENNESS": 5}
RANK = {"HIGHLIGHT_CHANGE": 0, "TYPE_CHANGE": 1, "NO_PATTERN": 2}


def direction(pattern: str) -> str:
    return "top" if pattern in TOP else ("bottom" if pattern in BOTTOM
                                         else "even")


def rule(pattern: str, lead: tuple, bd: str) -> str:
    noun = phrase(bd)
    v = [value_label(bd, x) for x in lead]
    if pattern == "OUTSTANDING_1":
        return f"by {noun}, {v[0]} is clearly the largest"
    if pattern == "ATTRIBUTION":
        return f"by {noun}, {v[0]} holds over half of the total"
    if pattern == "TOP_TWO":
        return f"by {noun}, {v[0]} and {v[1]} are the top two"
    if pattern == "OUTSTANDING_LAST":
        return f"by {noun}, {v[0]} is clearly the smallest"
    if pattern == "LAST_TWO":
        return f"by {noun}, {v[0]} and {v[1]} are the two smallest"
    return f"spread evenly across {noun}"


def odd(e: dict, ext: str, pattern: str, bd: str) -> str:
    x = member_name(ext, e["member"])
    if e["category"] == "HIGHLIGHT_CHANGE" and e["instead"]:
        vals = " and ".join(value_label(bd, v) for v in e["instead"])
        if pattern in BOTTOM:
            return f"{x} has {vals} smallest instead"
        return f"{x} has {vals} {'first' if len(e['instead']) == 1 else 'as the top two'} instead"
    if e["category"] == "TYPE_CHANGE":
        return f"{x} shows a different kind of pattern"
    return f"{x} is not spread evenly" if pattern == "EVENNESS" \
        else f"{x} has no clear leader"


def measures_text(ms: list) -> str:
    if ms == ["(varies)"]:
        return "across measures"
    return ", ".join(phrase(m) for m in ms)


def slice_text(base: tuple, aliases: list) -> str:
    s = slice_name(base)
    if aliases:
        s += " (same activities as " + "; ".join(slice_name(a) for a in aliases) + ")"
    return s


def build(findings: list) -> list:
    stories = collections.defaultdict(list)
    for f in findings:
        lead0 = f["lead"][0] if f["lead"] and f["pattern"] != "EVENNESS" else "EVEN"
        stories[(f["breakdown"], f["ext"], FAMILY[f["measure"]],
                  direction(f["pattern"]), lead0)].append(f)
    cards = []
    for key, fs in sorted(stories.items(), key=lambda kv: -len(kv[1])):
        bd, ext, family, dirn, lead0 = key
        # lines: same pattern, leaders, slice, n, m and odd ones out
        lines = collections.OrderedDict()
        for f in fs:
            ex = tuple(sorted(((e["member"], e["category"], e["instead"])
                               for e in f["exceptions"]),
                              key=lambda t: (RANK[t[1]], t[0])))
            lk = (f["pattern"], f["lead"], f["base"], f["n"], f["m"], ex)
            ln = lines.setdefault(lk, dict(
                pattern=f["pattern"], lead=f["lead"], base=f["base"],
                aliases=list(f["aliases"]), rows=f["rows"], n=f["n"],
                m=f["m"], exceptions=[dict(member=a, category=b, instead=c)
                                      for a, b, c in ex],
                measures=[], fids=[]))
            ln["measures"].append(f["measure"])
            ln["fids"] += [f["fid"]] + f["merged_fids"]
            for a in f["aliases"]:
                if a not in ln["aliases"]:
                    ln["aliases"].append(a)
        lines = list(lines.values())
        for ln in lines:
            ln["measures"] = sorted(set(ln["measures"]))
        lines.sort(key=lambda ln: (-ln["rows"], -len(ln["measures"]),
                                   -(ln["n"] / ln["m"]),
                                   PATTERN_ORDER[ln["pattern"]]))
        head, rest = lines[0], lines[1:]
        clean = [ln for ln in rest if not ln["exceptions"]]
        withex = [ln for ln in rest if ln["exceptions"]]
        withex.sort(key=lambda ln: (min(RANK[e["category"]]
                                        for e in ln["exceptions"]),
                                    -ln["rows"], PATTERN_ORDER[ln["pattern"]]))
        card = dict(card_id=f"card-{len(cards) + 1:05d}", breakdown=bd,
                    ext=ext, family=family, direction=dirn, lead0=lead0,
                    n_findings=sum(len(ln["fids"]) for ln in lines),
                    lines=[head] + clean + withex, n_lines=len(lines),
                    max_rows=head["rows"])
        card["text"] = render(card)
        cards.append(card)
    return cards


def render(card: dict, keep=None) -> list:
    """The card's text, one item per paragraph. keep = a set of line
    numbers to show (the headline, line 0, is always shown)."""
    bd, ext = card["breakdown"], card["ext"]
    group = group_word(ext)
    lines = card["lines"]
    idx = [i for i in range(len(lines)) if keep is None or i == 0 or i in keep]
    head = lines[0]
    clean = [lines[i] for i in idx if i and not lines[i]["exceptions"]]
    withex = [lines[i] for i in idx if i and lines[i]["exceptions"]]

    def one(ln):
        s = (f"{slice_text(ln['base'], ln['aliases'])}; "
             f"{measures_text(ln['measures'])}: "
             f"{rule(ln['pattern'], ln['lead'], bd)} "
             f"in {ln['n']} of {ln['m']} {group}")
        if ln["exceptions"]:
            s += ", except: " + "; ".join(
                odd(e, ext, ln["pattern"], bd) for e in ln["exceptions"])
        return s

    text = [f"Headline. In {one(head)}."]
    if clean:
        byrule = collections.OrderedDict()
        for ln in clean:
            byrule.setdefault((ln["pattern"], ln["lead"],
                               tuple(ln["measures"])), []).append(ln)
        parts = []
        for (p, lead, ms), lns in byrule.items():
            parts.append(
                f"{measures_text(list(ms))}, {rule(p, lead, bd)}: "
                + "; ".join(f"{slice_text(ln['base'], ln['aliases'])} "
                            f"({ln['n']} of {ln['m']} {group})"
                            for ln in lns))
        text.append("Holds with no odd one out in: " + " | ".join(parts) + ".")
    for ln in withex:
        text.append(f"In {one(ln)}.")
    where = collections.defaultdict(set)
    for ln in [head] + withex:
        for e in ln["exceptions"]:
            where[e["member"]].add(ln["base"])
    repeat = sorted(((m, len(b)) for m, b in where.items() if len(b) >= 2),
                    key=lambda t: (-t[1], t[0]))
    if repeat:
        text.append("Odd one out in more than one slice: " + ", ".join(
            f"{member_name(ext, m)} ({k} slices)" for m, k in repeat) + ".")
    return text


def check(findings: list, cards: list) -> dict:
    """Every real odd one out of every source finding is on its card: in a
    line holding that finding, and named in that line's text."""
    where = {}
    for c in cards:
        for ln in c["lines"]:
            for fid in ln["fids"]:
                where[fid] = (c, ln)
    checked = failures = 0
    bad = []
    for f in findings:
        for fid in [f["fid"]] + f["merged_fids"]:
            c, ln = where.get(fid, (None, None))
            for e in f["exceptions"]:
                checked += 1
                ok = (ln is not None and any(
                    (x["member"], x["category"], x["instead"])
                    == (e["member"], e["category"], e["instead"])
                    for x in ln["exceptions"]))
                if ok:
                    blob = " ".join(c["text"])
                    ok = member_name(f["ext"], e["member"]) in blob and all(
                        value_label(f["breakdown"], v) in blob
                        for v in e["instead"])
                if not ok:
                    failures += 1
                    if len(bad) < 20:
                        bad.append((fid, e))
    return {"odd_ones_checked": checked, "failures": failures,
            "examples": bad}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", default="clean")
    args = ap.parse_args(argv)
    t0 = time.time()
    with open(OUT / f"{args.input}.pkl", "rb") as fh:
        findings = pickle.load(fh)
    cards = build(findings)
    chk = check(findings, cards)
    sizes = sorted(len(" ".join(c["text"])) for c in cards)
    lines = sorted(c["n_lines"] for c in cards)
    counts = {
        "input": args.input,
        "clean_findings": len(findings),
        "source_findings_incl_merged": sum(1 + len(f["merged_fids"])
                                           for f in findings),
        "cards": len(cards),
        "cards_by_family": dict(collections.Counter(c["family"] for c in cards)),
        "cards_by_direction": dict(collections.Counter(c["direction"]
                                                       for c in cards)),
        "lines_per_card": {"median": lines[len(lines) // 2],
                           "p90": lines[int(len(lines) * .9)],
                           "max": lines[-1]},
        "chars_per_card": {"median": sizes[len(sizes) // 2],
                           "p90": sizes[int(len(sizes) * .9)],
                           "max": sizes[-1], "total": sum(sizes)},
        "cards_with_one_line": sum(1 for c in cards if c["n_lines"] == 1),
        "check": chk,
        "seconds": round(time.time() - t0, 1),
    }
    with open(OUT / f"cards_{args.input}.pkl", "wb") as fh:
        pickle.dump(cards, fh)
    save_json(OUT / f"cards_{args.input}_counts.json", counts)
    import json
    print(json.dumps(counts, indent=1, default=str))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
