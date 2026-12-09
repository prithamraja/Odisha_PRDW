# -*- coding: utf-8 -*-
"""WP-D20 T5, arm B steps 1-3: round 1 (Sonnet 5.5 picks 20 fact lines),
code checks the picks, code pulls each picked line's detail and rupee figures.

    python DiscoverChat/experiments/wpd20/arm_b.py pick    --only L06 TWO-01 OPN-03
    python DiscoverChat/experiments/wpd20/arm_b.py records --only L06 TWO-01 OPN-03

pick     writes local_only/wpd20/round1/<id>.json (the call, its cost, the
         ids returned, the valid picks, any dropped ids)
records  writes local_only/wpd20/armb_records.json: per question, the picked
         lines as writer records (id = line id, sentence = the line's sentence,
         then its broadest 5 findings, then its figures blocks)
"""
from __future__ import annotations

import argparse
import json
import pickle
import re
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd

from common import (FAMILY, OUT, Slices, load_table, phrase, save_json,
                    slice_name, value_label, group_word, member_name)
from t2_cards import measures_text, odd, rule

PICK_N = 20
ROUND1 = OUT / "round1"

PICK_PROMPT = """An officer in Odisha's Panchayati Raj department asked:

"{question}"

Below are the facts our analysis found about what the question names, one per line, each with an id in square brackets.{sheet_intro}

Pick the {n} fact lines most worth reporting to this officer, judged by what the question asks. Think it through. Put them in order of importance.

Reply with the {n} ids only, one per line, most important first. Nothing else.

FACT LINES
{lines}{sheet}"""


def load_q():
    with open(OUT / "fact_lines_by_q.pkl", "rb") as fh:
        return pickle.load(fh)


def pick_prompt(q: dict) -> str:
    lines = "\n".join(f"[{ln['line_id']}] {ln['sentence']}" for ln in q["lines"])
    sheet = q["sheet"].strip()
    return PICK_PROMPT.format(
        question=q["question"], n=PICK_N, lines=lines,
        sheet_intro=(" After them is the place sheet: key figures for the "
                     "place, for background." if sheet else ""),
        sheet=("\n\nPLACE SHEET\n" + sheet) if sheet else "")


def do_pick(qid: str, q: dict) -> dict:
    import sonnet
    valid = [ln["line_id"] for ln in q["lines"]]
    if len(valid) <= PICK_N:
        out = {"id": qid, "call": None, "picked": valid, "dropped": [],
               "note": f"{len(valid)} lines, all taken, no call"}
    else:
        prompt = pick_prompt(q)
        rec = sonnet.ask(prompt, 16000, "pick", turn_id=f"pick-{qid}")
        got = re.findall(r"fl-\d{5}", rec["response_text"])
        seen, picked, dropped = set(), [], []
        for i in got:
            if i in seen:
                continue
            seen.add(i)
            (picked if i in valid else dropped).append(i)
        out = {"id": qid, "lines_offered": len(valid),
               "returned": len(got), "picked": picked[:PICK_N],
               "beyond_20": picked[PICK_N:], "dropped": dropped,
               "call": {k: rec[k] for k in ("seconds", "finish_reason",
                                            "stop_reason", "usage",
                                            "response_text")},
               "usd": round(sonnet.usd(rec["usage"]["prompt_tokens"],
                                       rec["usage"]["completion_tokens"]), 4)}
    ROUND1.mkdir(parents=True, exist_ok=True)
    save_json(ROUND1 / f"{qid}.json", out)
    return out


# ── step 3: detail and figures, code only ───────────────────────────────────

MONEY_ORDER = ["total_cost", "total_expenditure", "fund_sanctioned_total",
               "work_proposed_cost", "fund_tied_total", "fund_untied_total",
               "gen_amount", "sc_amount", "st_amount", "fund_abandoned_total"]


def fmt(measure: str, value: float) -> str:
    from phase5g_profile_sheets import fmt_count, fmt_money
    if FAMILY.get(measure) == "money":
        return fmt_money(value)
    return fmt_count(value)


def share(x: float, tot: float) -> str:
    return f"{x / tot * 100:.1f}%" if tot else "-"


class Detail:
    def __init__(self):
        with open(OUT / "clean.pkl", "rb") as fh:
            self.by_fid = {f["fid"]: f for f in pickle.load(fh)}
        self.df = load_table()
        self.sl = Slices(self.df)

    def lead_measure(self, line) -> str:
        ms = set(line["measures"])
        if "(varies)" in ms:
            for fid in line["fids"]:
                f = self.by_fid[fid]
                if f["measure"] == "(varies)":
                    ms |= set(f["members"])
            ms.discard("(varies)")
        for m in MONEY_ORDER + ["n_activities"]:
            if m in ms:
                return m
        return sorted(ms)[0] if ms else "n_activities"

    def finding_sentence(self, f, names: set) -> str:
        s = (f"In {slice_name(f['base'])}; {measures_text([f['measure']])}: "
             f"{rule(f['pattern'], f['lead'], f['breakdown'])} in {f['n']} of "
             f"{f['m']} {group_word(f['ext'])}")
        afield = "measure" if f["ext"] == "measure" else f["ext"]
        mine = [e for e in f["exceptions"] if (afield, e["member"]) in names]
        others = len(f["exceptions"]) - len(mine)
        if mine:
            s += ", except: " + "; ".join(odd(e, f["ext"], f["pattern"],
                                               f["breakdown"]) for e in mine)
        if others:
            s += (f" ({others} other odd one{'s' if others != 1 else ''} out)"
                  if mine else f", with {others} odd one"
                  f"{'s' if others != 1 else ''} out")
        return s

    def split(self, mask, bd, measure):
        vals = self.sl.col(bd)[mask]
        meas = np.nan_to_num(self.df[measure].to_numpy()[mask].astype(float))
        s = pd.Series(meas).groupby(pd.Series(vals)).sum()
        s = s[[v is not None for v in s.index]]
        return s.sort_values(ascending=False), float(s.sum())

    def figures(self, line, names) -> list:
        bd, ext = line["breakdown"], line["ext"]
        base = line["broadest"]["base"]
        m = self.lead_measure(line)
        mlabel = phrase(m)
        mlabel = mlabel[0].upper() + mlabel[1:]
        where = slice_name(base)
        mask = self.sl.mask(base)
        blocks = []
        if line["kind"] == "leads":
            s, tot = self.split(mask, bd, m)
            me = line["name"][1]
            if me in s.index:
                nxt = [(v, x) for v, x in s.items() if v != me][:1]
                txt = (f"{mlabel} by {phrase(bd)}, {where}: "
                       f"{value_label(bd, me)} {fmt(m, s[me])} ({share(s[me], tot)})")
                if nxt:
                    v, x = nxt[0]
                    word = "next largest" if x <= s[me] else "largest other"
                    txt += (f"; {word} {value_label(bd, v)} "
                            f"{fmt(m, x)} ({share(x, tot)})")
                blocks.append(txt)
            return blocks
        if line["kind"].startswith("differs") and ext != "measure":
            who = line["name"]
            sub = mask & (self.sl.col(ext) == who[1])
            s, tot = self.split(sub, bd, m)
            blocks.append(f"{mlabel} by {phrase(bd)}, {where}, "
                          f"{slice_name((who,))}: " + "; ".join(
                              f"{value_label(bd, v)} {fmt(m, x)} ({share(x, tot)})"
                              for v, x in list(s.items())[:3]))
            s, tot = self.split(mask, bd, m)
            blocks.append(f"{mlabel} by {phrase(bd)}, {where}, all "
                          f"{group_word(ext)} together: " + "; ".join(
                              f"{value_label(bd, v)} {fmt(m, x)} ({share(x, tot)})"
                              for v, x in list(s.items())[:3]))
            return blocks
        # inside (and differs across measures): the slice's own split; the
        # compared group taken together is the same slice, so one block
        s, tot = self.split(mask, bd, m)
        blocks.append(f"{mlabel} by {phrase(bd)}, {where}: " + "; ".join(
            f"{value_label(bd, v)} {fmt(m, x)} ({share(x, tot)})"
            for v, x in list(s.items())[:3]))
        return blocks

    def record(self, line, names: set) -> dict:
        fs = sorted((self.by_fid[i] for i in line["fids"]),
                    key=lambda f: (-f["rows"], -(f["n"] / f["m"])))[:5]
        finds = [self.finding_sentence(f, names) for f in fs]
        figs = self.figures(line, names)
        sentence = (line["sentence"]
                    + " Findings: " + " | ".join(finds) + "."
                    + (" Figures: " + " | ".join(figs) + "." if figs else ""))
        return {"id": line["line_id"], "sentence": sentence,
                "kind": line["kind"], "slice": list(line["broadest"]["base"]),
                "slice_aliases": [list(a) for a in line["broadest"].get("aliases", [])],
                "n_findings": len(line["fids"])}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("step", choices=("pick", "records"))
    ap.add_argument("--only", nargs="+", default=[])
    ap.add_argument("--workers", type=int, default=6)
    args = ap.parse_args(argv)
    Q = load_q()
    ids = args.only or list(Q)
    if args.step == "pick":
        with ThreadPoolExecutor(args.workers) as pool:
            res = list(pool.map(lambda i: do_pick(i, Q[i]), ids))
        tot = 0.0
        for r in res:
            u = (r.get("call") or {}).get("usage") or {}
            tot += r.get("usd", 0)
            print(f"{r['id']:<7} offered {r.get('lines_offered', '-'):>4}  picked "
                  f"{len(r['picked']):>2}  dropped {len(r['dropped'])}  "
                  f"in {u.get('prompt_tokens', 0):>6} out "
                  f"{u.get('completion_tokens', 0):>5}  ${r.get('usd', 0):.3f}  "
                  f"{(r.get('call') or {}).get('finish_reason', '')}")
        print(f"round 1 total ${tot:.3f}")
        return 0
    det = Detail()
    path = OUT / "armb_records.json"
    allrec = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    for qid in ids:
        r1 = json.loads((ROUND1 / f"{qid}.json").read_text(encoding="utf-8"))
        q = Q[qid]
        names = {nm for grp in q["names"] for nm in grp}
        by_id = {ln["line_id"]: ln for ln in q["lines"]}
        recs = [det.record(by_id[i], names) for i in r1["picked"]]
        allrec[qid] = {"question": q["question"], "records": recs}
        print(qid, len(recs), "records; chars", sum(len(r["sentence"]) for r in recs))
    save_json(path, allrec)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
