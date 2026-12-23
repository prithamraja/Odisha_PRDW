"""Draft the picker's settings from the column roles, for a person to check.

    python -m DiscoverChat.picker.draft_settings --pack <settings folder> \
        --view <view> --views-dir <cleaned views> [--out draft.yaml]

Code drafts, a person renames and regroups, then saves the result in
picker.yaml. Nothing reads the draft itself.
"""
from __future__ import annotations

import argparse
import os
import re

import numpy as np
import pandas as pd
import yaml

from .settings import COUNTS, _describe
from .table import Table


def _words(c: str) -> str:
    c = re.sub(r"_(name|label|total|lgd|code)$", "", str(c))
    return re.sub(r"^(is|has|n)_", "", c).replace("_", " ").strip()


def draft_subjects(roles) -> list:
    """The subject list, in the brief's order (WP-D22 1.1)."""
    cap = lambda s: s[:1].upper() + s[1:]
    out = [dict(key="count", name=f"Number of {roles.row_noun}", kind="count")]
    chain, used = list(roles.money_chain), {roles.count_measure}
    if chain:
        first, last = chain[0], chain[-1]
        out.append(dict(key="first_money", name=cap(_words(first)), kind="amount", measures=[first]))
        if len(chain) > 1:
            out.append(dict(key="last_money", name=cap(_words(last)), kind="amount",
                            measures=[last], out_of=first))
            out.append(dict(key="gap", name="Gap", kind="gap", measures=[first], to=last,
                            noun="the gap",
                            direction=dict(below="below", above="above"),
                            rate_say="{p} of the " + _words(first) + " reached " + _words(last)))
        for mid in chain[1:-1]:
            out.append(dict(key=f"link_{mid}", name=cap(_words(mid)), kind="link",
                            measures=[mid], to=last, out_of=first,
                            rate_say="{p} of it reached " + _words(last)))
        used |= set(chain)
    for col in roles.stages:
        out.append(dict(key=f"stage_{col}", name=cap(_words(col)), kind="stages", column=col))
    if roles.not_recorded:
        out.append(dict(key="blanks", name="Missing records", kind="blanks"))
    used |= set(roles.stored_gaps.values())
    for m, k in roles.kinds.items():
        if m in used or k == "gap":
            continue
        out.append(dict(key=f"other_{m}", name=cap(_words(m)),
                        kind="yes_no" if k == "yes_no" else "amount", measures=[m]))
    return out


def draft_standout_off(t: Table, roles, code_pattern: str | None) -> tuple[dict, dict]:
    """Groupings that cannot carry news: (marks, the reason for each)."""
    marks, why = {}, {}
    sums = [m for m, k in roles.kinds.items() if k not in ("average", "gap")
            and m != roles.count_measure]
    for col in t.codes:
        sp = t.split(t.all(), col, t.count)
        big = max(sp.items(), key=lambda kv: kv[1][1])
        share = big[1][1] / t.n
        if share >= COUNTS["standout_one_member"]:
            marks[col], why[col] = True, f"'{big[0]}' holds {share:.0%} of all rows"
            continue
        nr = set(roles.not_recorded.get(col, []))
        named = [v for v in sp if v not in nr]
        if code_pattern and named and all(re.match(code_pattern, v) for v in named):
            marks[col], why[col] = True, "the values are only codes"
            continue
        defines = []
        for m in sums:
            if int((np.nan_to_num(t.arr(m)) != 0).sum()) < roles.min_rows:
                continue                 # too few rows to say what defines it
            parts = {v: a for v, (a, _, _) in t.split(t.all(), col, m).items() if a}
            top = max(parts, key=lambda v: abs(parts[v]))
            if len(sp) > 1 and top not in nr and abs(parts[top]) >= \
                    COUNTS["standout_one_member"] * sum(abs(a) for a in parts.values()):
                defines.append((m, top))
        if defines:
            marks[col] = [m for m, _ in defines]
            why[col] = "; ".join(f"'{v}' holds nearly all of {m}" for m, v in defines)
    return marks, why


def draft_kinds(roles, groupings) -> dict:
    out = {}
    for c in groupings:
        one = _words(c)
        out[c] = dict(one=one, many=one + ("" if one.endswith("s") else "s"))
    return out


def draft(df: pd.DataFrame, roles, code_pattern=None) -> tuple[dict, dict]:
    groupings = list(dict.fromkeys(list(roles.groupings) + list(roles.stages)))
    t = Table(df, roles, groupings)
    marks, why = draft_standout_off(t, roles, code_pattern)
    noun = roles.row_noun
    conf = dict(rows=dict(one=noun[:-1] if noun.endswith("s") else noun, many=noun),
                 kinds=draft_kinds(roles, groupings), subjects=draft_subjects(roles),
                 standout_off=marks)
    return conf, why


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--pack", required=True)
    ap.add_argument("--view", required=True)
    ap.add_argument("--views-dir", required=True)
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    roles, file = _describe().load_config(a.pack, a.view)
    cleaning = yaml.safe_load(open(os.path.join(a.pack, "cleaning.yaml"), encoding="utf-8"))
    conf, why = draft(pd.read_parquet(os.path.join(a.views_dir, file)), roles,
                       cleaning.get("code_pattern"))
    txt = yaml.safe_dump(dict(views={a.view: conf}), sort_keys=False, allow_unicode=True)
    txt = ("# DRAFT, made by code. A person checks it before it becomes picker.yaml.\n"
           "# Why each grouping is marked:\n"
           + "".join(f"#   {c}: {r}\n" for c, r in why.items()) + txt)
    if a.out:
        open(a.out, "w", encoding="utf-8").write(txt)
    print(txt)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
