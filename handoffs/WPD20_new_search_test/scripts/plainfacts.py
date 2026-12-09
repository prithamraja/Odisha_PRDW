# -*- coding: utf-8 -*-
"""WP-D20 + WP-D21: the plain facts of the names a question asks about, as
lines a model can read and cite (test only; operator, 2026-12-09: "re-run the
new run with relevant plain facts in addition to the 60 insights").

Reads WP-D21's plain-fact file (C:\\dev\\odisha-d21\\local_only\\
view1_plain_facts_d21.json; structured figures, no sentences) and turns each
fact of the chosen sheets into one plain sentence, written by code. Money as
the service writes it (Rs lakh / crore), shares with one decimal, gaps with
their direction in words. No figure is worked out here beyond formatting and
the share of a part in a stored total (shares are stored by WP-D21).

Which sheets ("relevant"): for each name the question asks about, the sheet
of its highest same-rows twin in the place ladder (Kalimela GP = Kalimela
block = Malkangiri district: the district sheet, whose parent is the whole
table, so its shares and ranks compare it with something). Sector, scheme
and fund names use their own sheet. Facts whose every share is 100% of an
identical parent are dropped (they say nothing).

Ids start "p-pf-" so the writer prompt's place-facts paragraph and the
service's checks treat them as place facts.
"""
from __future__ import annotations

import json
from pathlib import Path
from types import SimpleNamespace

import common  # noqa: F401
from common import group_word, phrase, slice_name

PF_FILE = Path(r"C:\dev\odisha-d21\local_only\view1_plain_facts_d21.json")
RANK = {"district_name": 0, "block_name": 1, "gp_name": 2}
_DOC = None


def doc():
    global _DOC
    if _DOC is None:
        _DOC = json.loads(PF_FILE.read_text(encoding="utf-8"))
        _DOC["_by"] = {(s["name"]["column"], s["name"]["value"]): s
                       for s in _DOC["sheets"]}
    return _DOC


def money(v) -> str:
    from phase5g_profile_sheets import fmt_money
    return "no figure" if v is None else fmt_money(abs(v))


def fmt(measure: str, v) -> str:
    from common import FAMILY
    if measure in ("total_expenditure - total_cost",
                   "total_expenditure - fund_sanctioned_total"):
        return money(v)
    if FAMILY.get(measure) == "money":
        return money(v)
    return f"{int(round(v)):,}" if abs(v - round(v)) < 1e-9 else f"{v:,.1f}"


def pct(x) -> str:
    return "no figure" if x is None else f"{x * 100:.1f}%"


def ordinal(n: int) -> str:
    suf = "th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
    return f"{n}{suf}"


def label(name: dict) -> str:
    c, v = name["column"], name["value"]
    if c is None:
        return "all work"
    v = v.strip()
    if c in RANK:
        return slice_name(((c, v),))
    return f"{v} ({phrase(c)})"


def parent_label(p: str) -> str:
    if p in (None, "(whole table)", "whole table"):
        return "all work"
    c, v = p.split(" = ", 1)
    return label({"column": c, "value": v})


GAP_WORD = {"total_expenditure - total_cost": "plan",
            "total_expenditure - fund_sanctioned_total": "sanction"}


def mname(m: str) -> str:
    return phrase(m)


def gval(g) -> str:
    return str(g).strip()


def sentence(f: dict, who: str) -> str | None:
    t, F, m, sp = f["type"], f["figures"], f["measure"], f["split"]
    if t == "size":
        tot = F["totals"]
        parts = [f"{fmt('n_activities', tot['n_activities'])} activities"]
        for k, w in (("total_cost", "planned"), ("fund_sanctioned_total", "sanctioned"),
                     ("total_expenditure", "spent")):
            if k in tot and tot[k] is not None:
                parts.append(f"{money(tot[k])} {w}")
        # say what the "of" counts (WP-D20 fix: "2 of 4 GPs" was read as the
        # block's own GPs; the 4 are the GPs in the parent's sample)
        mem = "; ".join(
            f"{x['present']} of the {x['of']} {group_word(c)} in "
            + ("the whole sample" if x.get("of_where") in (None, "whole table", "(whole table)")
               else f"{parent_label(x.get('of_where'))}'s sample")
            for c, x in (F.get("members") or {}).items())
        return f"{who}: " + ", ".join(parts) + "." + (f" It covers {mem}." if mem else "")
    if t == "share":
        if F["share"] is None or F["value"] is None:
            return f"{who} has no {mname(m)} figure."
        if F["share"] == 1 and F["value"] == F["parent_value"]:
            return None
        s = (f"{who} holds {pct(F['share'])} of {parent_label(F['parent'])}'s "
             f"{mname(m)} ({fmt(m, F['value'])} of {fmt(m, F['parent_value'])})")
        if "siblings" in F:
            rank = (f"{ordinal(F['rank_high'])} highest" if F["rank_high"] <= F["rank_low"]
                    else f"{ordinal(F['rank_low'])} lowest")
            s += f"; {rank} of {F['siblings']}"
        return s + "."
    if t == "make_up":
        top = "; ".join(f"{gval(g['group'])} {fmt(m, g['value'])} ({pct(g['share'])})"
                        for g in F["top"])
        s = f"{who}, {mname(m)} by {phrase(sp)}: largest {top}"
        if F.get("smallest"):
            g = F["smallest"]
            s += f"; smallest {gval(g['group'])} {fmt(m, g['value'])} ({pct(g['share'])})"
        s += f"; {F['groups']} groups"
        nr = F.get("not_recorded") or []
        if nr:
            s += "; not recorded: " + "; ".join(
                f"{gval(g['group'])} {fmt(m, g['value'])} ({pct(g['share'])})" for g in nr)
        return s + "."
    if t == "members":
        if F["members"] <= 1:
            return None
        a, b = F["top"], F["bottom"]
        return (f"{who}, {mname(m)}: largest member {gval(a['member'])} {fmt(m, a['value'])} "
                f"({pct(a['share'])}); smallest {gval(b['member'])} {fmt(m, b['value'])} "
                f"({pct(b['share'])}); {F['members']} members.")
    if t == "over_time":
        per = "; ".join(f"{p} {fmt(m, v)}" for p, v in F["periods"].items())
        return (f"{who}, {mname(m)} by fiscal year: {per}. Largest "
                f"{F['largest']['period']}.")
    if t == "stages":
        rows = []
        for st, x in F["stages"].items():
            r = f"{st.strip()} {fmt('n_activities', x['n_activities'])}"
            extra = []
            if x.get("total_cost"):
                extra.append(f"{money(x['total_cost'])} planned")
            if x.get("total_expenditure"):
                extra.append(f"{money(x['total_expenditure'])} spent")
            rows.append(r + (f" ({', '.join(extra)})" if extra else ""))
        return f"{who}, activities by status: " + "; ".join(rows) + "."
    if t == "gap":
        if F.get("size") is None:
            return None
        w = GAP_WORD.get(m, m)
        return (f"{who}: spending is {money(F['size'])} {F['direction']} {w} "
                f"({fmt('n_activities', F['rows_below'])} activities below, "
                f"{fmt('n_activities', F['rows_above'])} above).")
    if t == "gap_members":
        if F.get("size_of_total") is None:
            return None
        w = GAP_WORD.get(m, m)
        s = (f"{who}, spending against {w} by {phrase(sp)}: in all {money(F['size_of_total'])} "
             f"{F['direction_of_total']} {w}")
        if F.get("adds_most_below"):
            s += "; adds most below: " + "; ".join(
                f"{gval(g['group'])} {money(g['size'])} ({pct(g['share_of_below'])} of the amount below)"
                for g in F["adds_most_below"])
        if F.get("adds_most_above"):
            s += "; adds most above: " + "; ".join(
                f"{gval(g['group'])} {money(g['size'])}" for g in F["adds_most_above"])
        return s + f"; {F['groups']} groups."
    if t == "blanks":
        ms = F["measures"]
        bits = []
        for k in ("total_cost", "total_expenditure"):
            if k in ms and ms[k].get("share") is not None:
                bits.append(f"{pct(ms[k]['share'])} of {mname(k)}")
        for gk, g in (F.get("gaps") or {}).items():
            if g.get("share"):
                bits.append(f"{pct(g['share'])} of the gap {g['direction']} {GAP_WORD.get(gk, gk)}")
        return (f"{who}: {fmt('n_activities', F['rows'])} activities ({pct(F['share_of_rows'])}) "
                f"are \"{F['label']}\"" + (f"; they hold {', '.join(bits)}" if bits else "") + ".")
    if t == "mismatch":
        far = [x for x in F["furthest"] if abs(x["difference"]) >= 0.05]
        if not far:
            return None
        return (f"{who} has {pct(F['count_share'])} of {parent_label(F['parent'])}'s activities, "
                f"but " + "; ".join(
                    f"{pct(x['share'])} of its {mname(x['measure'])} "
                    f"({x['rows_with_figure']:,} rows have a figure)" for x in far) + ".")
    return None


def sheet_for(names: list) -> dict:
    """names: one asked name with its same-rows twins, asked name first."""
    by = doc()["_by"]
    places = [n for n in names if n[0] in RANK]
    pick = min(places, key=lambda n: RANK[n[0]]) if places else names[0]
    return by[(pick[0], pick[1])], pick


def lines_for(names: list) -> tuple:
    """(label for the block, [(id, sentence)]) for one asked name."""
    s, pick = sheet_for(names)
    who = label(s["name"])
    others = [n for n in names if n != pick]
    if others:
        who_head = who + " (same activities as " + "; ".join(
            label({"column": c, "value": v}) for c, v in others) + ")"
    else:
        who_head = who
    out = []
    for f in s["facts"]:
        txt = sentence(f, who)
        if txt:
            out.append((f"p-pf-{f['id']}", txt))
    return who_head, out


def render(groups_of_names: list) -> str:
    blocks = []
    for names in groups_of_names:
        head, lines = lines_for(names)
        blocks.append(f"PLAIN FACTS — {head}\n" + "\n".join(
            f"[{i}] {t}" for i, t in lines))
    return "\n\n".join(blocks)


def place_groups(groups_of_names: list) -> list:
    """Groups the service's writer path can carry (place.Group of PlaceFact)."""
    from DiscoverChat import place
    out = []
    for names in groups_of_names:
        head, lines = lines_for(names)
        pl = {"level": "plain", "code": names[0][1], "name": names[0][1],
              "label": f"Plain facts — {head}"}
        facts = [place.PlaceFact({"id": i, "row": "PF", "sentence": t}, pl)
                 for i, t in lines]
        out.append(place.Group(place=pl, facts=facts))
    return out
