# -*- coding: utf-8 -*-
"""WP-D20 revision 4 steps 5-6, on Haiku 5.5 (revision 5): round 1 picks 25
of the 60 lines from r4_select.py; code checks the picks; code pulls each
picked line's detail and rupee figures (arm_b.Detail, unchanged).

    python DiscoverChat/experiments/wpd20/arm_b_r4.py pick    --only L06 TWO-01 OPN-03
    python DiscoverChat/experiments/wpd20/arm_b_r4.py records --only L06 TWO-01 OPN-03

Round 1 prompt: revision 3's, with "20" changed to "25" (arm_b.PICK_PROMPT,
n=25), and the whole place sheet(s). Haiku 5.5, effort "medium".
pick     writes local_only/wpd20/round1_r4/<id>.json
records  writes local_only/wpd20/armb_records_r5.json
"""
from __future__ import annotations

import argparse
import json
import pickle
import re
from concurrent.futures import ThreadPoolExecutor

import common  # noqa: F401
from arm_b import PICK_PROMPT, Detail
from common import OUT, save_json

PICK_N = 25
ROUND1 = OUT / "round1_r4"
MODEL = "haiku"          # or "sol" (--model): the stand-in module that makes the call
RECORDS = "armb_records_r5.json"


def model_mod():
    import importlib
    return importlib.import_module(MODEL)


def load_q():
    with open(OUT / "r4_lines_by_q.pkl", "rb") as fh:
        return pickle.load(fh)


PLAIN = False   # --plain-facts: the named names' plain facts go to round 1 too


def pick_prompt(q: dict) -> str:
    lines = "\n".join(f"[{ln['line_id']}] {ln['sentence']}" for ln in q["lines"])
    sheet = q["sheet"].strip()
    if PLAIN:
        import plainfacts
        bg = ((sheet + "\n\n") if sheet else "") + plainfacts.render(q["names"])
        intro = (" After them, for background only (do not pick from these), "
                 + ("the place sheet and " if sheet else "")
                 + "the plain facts: standard figures about what the question names.")
        return PICK_PROMPT.format(
            question=q["question"], n=PICK_N, lines=lines, sheet_intro=intro,
            sheet="\n\nBACKGROUND\n" + bg)
    return PICK_PROMPT.format(
        question=q["question"], n=PICK_N, lines=lines,
        sheet_intro=(" After them is the place sheet: key figures for the "
                     "place, for background." if sheet else ""),
        sheet=("\n\nPLACE SHEET\n" + sheet) if sheet else "")


def parse_ids(text: str, valid: list):
    """Every id-like token the reply gives, one per line (brackets and list
    marks stripped); those not among the question's lines are dropped and
    counted. No repair: "10385" for fl-10385 is dropped (the brief: drop any
    id that is not a real line; no top-up)."""
    got = []
    for line in text.splitlines():
        t = re.sub(r"^(?:[-*]|\d{1,2}[.)])\s+", "", line.strip())  # list marks only
        t = t.strip().strip("[]").strip()
        if t:
            got.append(t)
    valid_set = set(valid)
    seen, picked, dropped = set(), [], []
    for i in got:
        if i in seen:
            continue
        seen.add(i)
        (picked if i in valid_set else dropped).append(i)
    return got, picked, dropped


def reparse() -> None:
    """Re-run the check on the saved replies (no model call)."""
    Q = load_q()
    for path in sorted(ROUND1.glob("*.json")):
        r = json.loads(path.read_text(encoding="utf-8"))
        if not r.get("call"):
            continue
        valid = [ln["line_id"] for ln in Q[r["id"]]["lines"]]
        got, picked, dropped = parse_ids(r["call"]["response_text"], valid)
        if picked[:PICK_N] != r["picked"]:
            raise SystemExit(f"STOP: {r['id']}: picks differ on reparse")
        r.update(returned=len(got), dropped=dropped,
                 dropped_kinds={
                     "place-sheet ids": sum(1 for d in dropped if d.startswith("p-")),
                     "fl- left off": sum(1 for d in dropped
                                         if re.fullmatch(r"\d{5}", d)
                                         and f"fl-{d}" in valid),
                     "other": sum(1 for d in dropped if not d.startswith("p-")
                                  and not (re.fullmatch(r"\d{5}", d)
                                           and f"fl-{d}" in valid))})
        save_json(path, r)
        print(r["id"], len(r["picked"]), "valid;", r["dropped_kinds"])


def do_pick(qid: str, q: dict) -> dict:
    haiku = model_mod()
    valid = [ln["line_id"] for ln in q["lines"]]
    if len(valid) <= PICK_N:
        out = {"id": qid, "call": None, "picked": valid, "dropped": [],
               "note": f"{len(valid)} lines, all taken, no call"}
    else:
        prompt = pick_prompt(q)
        tid = f"pick-r4-{MODEL}-{qid}"
        rec = (haiku.logged(tid, prompt) if hasattr(haiku, "logged") else None)
        if rec is None:
            rec = haiku.ask(prompt, 16000, "pick", turn_id=tid)
        got, picked, dropped = parse_ids(rec["response_text"], valid)
        out = {"id": qid, "lines_offered": len(valid),
               "returned": len(got), "picked": picked[:PICK_N],
               "beyond_25": picked[PICK_N:], "dropped": dropped,
               "call": {k: rec[k] for k in ("seconds", "finish_reason",
                                            "stop_reason", "usage",
                                            "response_text")},
               "usd": round(haiku.usd(rec["usage"]["prompt_tokens"],
                                      rec["usage"]["completion_tokens"]), 5)}
    ROUND1.mkdir(parents=True, exist_ok=True)
    save_json(ROUND1 / f"{qid}.json", out)
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("step", choices=("pick", "records", "reparse"))
    ap.add_argument("--only", nargs="+", default=[])
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--stop-at", type=float, default=5.0)
    ap.add_argument("--model", choices=("haiku", "sol"), default="haiku")
    ap.add_argument("--plain-facts", action="store_true")
    args = ap.parse_args(argv)
    global MODEL, ROUND1, RECORDS, PLAIN
    MODEL = args.model
    if MODEL == "sol":
        ROUND1 = OUT / "round1_r4_sol"
        RECORDS = "armb_records_sol.json"
    if args.plain_facts:
        PLAIN = True
        ROUND1 = ROUND1.parent / (ROUND1.name + "_pf")
        RECORDS = RECORDS.replace(".json", "_pf.json")
    Q = load_q()
    ids = args.only or list(Q)
    if args.step == "reparse":
        reparse()
        return 0
    if args.step == "pick":
        haiku = model_mod()
        if haiku.ledger() >= args.stop_at:
            print(f"STOP: USD {haiku.ledger():.3f} spent in this model's log, "
                  f"limit {args.stop_at}")
            return 1
        with ThreadPoolExecutor(args.workers) as pool:
            res = list(pool.map(lambda i: do_pick(i, Q[i]), ids))
        tot = 0.0
        for r in res:
            u = (r.get("call") or {}).get("usage") or {}
            tot += r.get("usd", 0)
            print(f"{r['id']:<7} offered {r.get('lines_offered', '-'):>4}  picked "
                  f"{len(r['picked']):>2}  dropped {len(r['dropped'])}  "
                  f"in {u.get('prompt_tokens', 0):>6} out "
                  f"{u.get('completion_tokens', 0):>5}  ${r.get('usd', 0):.4f}  "
                  f"{(r.get('call') or {}).get('finish_reason', '')}")
        print(f"round 1 total ${tot:.4f}; this model's log so far "
              f"${haiku.ledger():.4f}")
        return 0
    det = Detail()
    path = OUT / RECORDS
    allrec = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    for qid in ids:
        r1 = json.loads((ROUND1 / f"{qid}.json").read_text(encoding="utf-8"))
        q = Q[qid]
        names = {nm for grp in q["names"] for nm in grp}
        by_id = {ln["line_id"]: ln for ln in q["lines"]}
        recs = [det.record(by_id[i], names) for i in r1["picked"]]
        allrec[qid] = {"question": q["question"], "records": recs}
        print(qid, len(recs), "records; chars",
              sum(len(r["sentence"]) for r in recs))
    save_json(path, allrec)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
