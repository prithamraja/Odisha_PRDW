# -*- coding: utf-8 -*-
"""WP-D20 T4 (revision 2): the fact lines each held question gets. Code only.

    python DiscoverChat/experiments/wpd20/t4b_fact_select.py [--claude-count]

Per question: every fact line of the named names, each name widened to its
same-row twins (Kalimela GP = Kalimela block = Malkangiri district). Twins'
lines with the same key are one line (their "inside" lines are the same set
three times over). T3b order. No cap.
  two names  cross lines first: lines of either name resting on at least one
             finding that mentions both. When a line of each name rests on the
             same findings, the one where the name differs or leads is kept
             and the "inside" one dropped. Then the rest of each name's lines,
             taken in turn.
  GEO-06     lines holding on a money measure first.
Size: tokens of the lines as the writer would see them ("[id] sentence"), by
the service's own counter (llm.count_tokens), with the place sheet as
`--sheets` hands it, against config.MAX_PROMPT_TOKENS. --claude-count also
asks Anthropic's free token-counting endpoint for Sonnet 5.5's count (no
model is run; the key is read from the Drive folder's Insights/.env into this
process only).

Writes local_only/wpd20/fact_select.json (line ids per question) and
fact_select_counts.json.
"""
from __future__ import annotations

import argparse
import collections
import json
import pickle
import time
from pathlib import Path

from common import OUT, phrase, save_json, slice_name
from t3b_facts import KIND_ORDER, WHOLE, sentence
from t4_select import QUESTIONS

DRIVE_ENV = Path(r"I:\My Drive\ASC Lab\LMIC AI Code repo\Odisha_PRDW\Insights\.env")


def twins_of(names_df, field, value):
    row = names_df[(names_df.field == field) & (names_df.value == value)]
    if row.empty:
        raise SystemExit(f"STOP: no name {field}={value}")
    g = row.iloc[0].twin_group
    t = names_df[names_df.twin_group == g]
    # the asked name first
    out = [(field, value)] + [(f, v) for f, v in zip(t.field, t.value)
                              if (f, v) != (field, value)]
    return out


def role_key(ln):
    role = "differs" if ln["kind"].startswith("differs") else ln["kind"]
    if role == "differs":
        return (role, ln["breakdown"], ln["ext"], ln["direction"], ln["lead"],
                ln["instead"], ln["category"])
    if role == "leads":
        return (role, ln["breakdown"], ln["ext"], ln["direction"])
    return (role, ln["breakdown"], ln["ext"], ln["direction"], ln["lead"])


def group_lines(facts, names):
    """One name's lines, twins merged: same role key -> one line."""
    merged = collections.OrderedDict()
    twin_note = "; ".join(slice_name(((f, v),)) for f, v in names[1:])
    for nm in names:
        for ln in facts.get(nm, []):
            k = role_key(ln) + ((nm,) if ln["kind"] != "inside" else ())
            m = merged.get(k)
            if m is None:
                m = merged[k] = dict(ln, fids=list(ln["fids"]),
                                     measures=list(ln["measures"]),
                                     slices=list(ln["slices"]),
                                     source_ids=[ln["line_id"]])
                if ln["kind"] == "inside":
                    m["name"] = names[0]
                continue
            m["source_ids"].append(ln["line_id"])
            m["fids"] = sorted(set(m["fids"]) | set(ln["fids"]))
            m["measures"] = sorted(set(m["measures"]) | set(ln["measures"]))
            seen = {s["base"] for s in m["slices"]}
            m["slices"] += [s for s in ln["slices"] if s["base"] not in seen]
            if ln["broadest"]["rows"] > m["broadest"]["rows"]:
                m["broadest"] = ln["broadest"]
    out = list(merged.values())
    for m in out:
        m["sentence"] = sentence(m)
        if len(names) > 1:
            # say which asked name a twin's line is about
            own = m["name"] if m["kind"] != "inside" else names[0]
            others = "; ".join(slice_name(((f, v),)) for f, v in names
                               if (f, v) != own)
            label = slice_name((own,))
            m["sentence"] = m["sentence"].replace(
                label, f"{label} (same activities as {others})", 1)
        m["line_id"] = m["source_ids"][0]
    out.sort(key=lambda ln: (KIND_ORDER[ln["kind"]], -ln["broadest"]["rows"],
                             -len(ln["measures"]), -len(ln["slices"])))
    return out


def order_two(a, b):
    fa = {fid for ln in a for fid in ln["fids"]}
    fb = {fid for ln in b for fid in ln["fids"]}
    both = fa & fb
    ca = [ln for ln in a if set(ln["fids"]) & both]
    cb = [ln for ln in b if set(ln["fids"]) & both]
    # "rests on the same findings" read as: the two lines share findings
    # (the PM's 32 pairs for Kalimela and Drinking water are this reading;
    # identical finding sets give 2). In a pair, an "inside" line is dropped
    # when the other side differs or leads.
    drop, pairs = set(), 0
    for x in ca:
        for y in cb:
            if set(x["fids"]) & set(y["fids"]):
                pairs += 1
                if x["kind"] == "inside" and y["kind"] != "inside":
                    drop.add(id(x))
                elif y["kind"] == "inside" and x["kind"] != "inside":
                    drop.add(id(y))
    cross = [ln for ln in ca + cb if id(ln) not in drop]
    cross.sort(key=lambda ln: (KIND_ORDER[ln["kind"]], -ln["broadest"]["rows"],
                               -len(ln["measures"])))
    crossed = {id(ln) for ln in ca + cb}
    ra = [ln for ln in a if id(ln) not in crossed]
    rb = [ln for ln in b if id(ln) not in crossed]
    rest = []
    for i in range(max(len(ra), len(rb))):
        rest += ra[i:i + 1] + rb[i:i + 1]
    info = {"findings_mentioning_both": len(both), "cross_lines_a": len(ca),
            "cross_lines_b": len(cb), "same_fact_pairs": pairs,
            "inside_dropped_as_other_side": len(drop),
            "cross_lines_kept": len(cross)}
    return cross + rest, info


def sheet_text(question, service):
    geo = service["extractor"].geography(question)
    plan = service["place"].resolve(question, geo["mentions"], service["store"])
    if not plan.places:
        return "", []
    groups = service["place"].groups_for(plan, service["store"])
    return service["place"].render_for_writer(groups), [
        p.get("name") for p in plan.places]


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", default="clean")
    ap.add_argument("--claude-count", action="store_true")
    ap.add_argument("--check-kalimela-dw", action="store_true",
                    help="reproduce the PM's two-name example and stop")
    args = ap.parse_args(argv)
    t0 = time.time()
    import duckdb
    with open(OUT / f"facts_{args.input}.pkl", "rb") as fh:
        facts = pickle.load(fh)
    con = duckdb.connect(str(OUT / f"index_{args.input}.duckdb"), read_only=True)
    names_df = con.execute("SELECT field, value, twin_group FROM names").df()
    con.close()

    if args.check_kalimela_dw:
        for label, kal in (("GP alone", [("gp_name", "Kalimela")]),
                           ("GP with twins", twins_of(names_df, "gp_name", "Kalimela"))):
            a = group_lines(facts, kal)
            b = group_lines(facts, twins_of(names_df, "focus_area_name", "Drinking water"))
            _, info = order_two(a, b)
            print(label, info)
        return 0

    from DiscoverChat import llm, config, place
    from DiscoverChat.slots import SlotExtractor
    store, why = place.open_store()
    service = {"extractor": SlotExtractor(), "place": place, "store": store}
    held = json.load(open(OUT.parent.parent / "DiscoverChat" / "experiments"
                          / "judge_picks.json", encoding="utf-8"))
    question = {e["id"]: e["question"] for e in held["entries"]}

    client = None
    if args.claude_count:
        import anthropic
        key = None
        for line in DRIVE_ENV.read_text(encoding="utf-8").splitlines():
            if line.strip().startswith("ANTHROPIC_API_KEY="):
                key = line.split("=", 1)[1].strip().strip('"').strip("'")
        if not key:
            raise SystemExit("STOP: no ANTHROPIC_API_KEY in Insights/.env")
        client = anthropic.Anthropic(api_key=key)

    per_q, rows, full = {}, [], {}
    for qid, groups in QUESTIONS:
        gnames = [twins_of(names_df, *g[0]) for g in groups]
        glines = [group_lines(facts, n) for n in gnames]
        info = {}
        if len(glines) == 1:
            lines = glines[0]
        else:
            lines, info = order_two(glines[0], glines[1])
        if qid == "GEO-06":
            lines = ([ln for ln in lines if "money" in ln["families"]]
                     + [ln for ln in lines if "money" not in ln["families"]])
        text = "\n".join(f"[{ln['line_id']}] {ln['sentence']}" for ln in lines)
        sheet, places = sheet_text(question[qid], service)
        t_lines = llm.count_tokens(text)
        t_sheet = llm.count_tokens(sheet)
        row = {"id": qid, "names": [[f"{f}={v}" for f, v in n] for n in gnames],
               "lines": len(lines),
               "lines_by_kind": dict(collections.Counter(ln["kind"] for ln in lines)),
               "tokens_lines": t_lines, "tokens_sheet": t_sheet,
               "sheet_places": places,
               "over_prompt_limit": t_lines + t_sheet > config.MAX_PROMPT_TOKENS}
        if info:
            row["two_names"] = info
        if client is not None:
            r = client.messages.count_tokens(
                model="claude-sonnet-5-5",
                messages=[{"role": "user", "content": text + "\n\n" + sheet}])
            row["claude_tokens_lines_and_sheet"] = r.input_tokens
        if qid == "GEO-06":
            row["money_lines_first"] = sum(1 for ln in lines if "money" in ln["families"])
        rows.append(row)
        full[qid] = {"question": question[qid], "names": gnames,
                     "lines": lines, "sheet": sheet}
        per_q[qid] = {"names": row["names"],
                      "lines": [dict(line_id=ln["line_id"], kind=ln["kind"],
                                     sentence=ln["sentence"], fids=ln["fids"],
                                     source_ids=ln["source_ids"])
                                for ln in lines]}
    save_json(OUT / "fact_select.json", per_q)
    with open(OUT / "fact_lines_by_q.pkl", "wb") as fh:
        pickle.dump(full, fh)
    counts = {"questions": rows,
              "total_lines": sum(r["lines"] for r in rows),
              "total_tokens_lines": sum(r["tokens_lines"] for r in rows),
              "total_tokens_lines_and_sheet": sum(r["tokens_lines"] + r["tokens_sheet"]
                                                  for r in rows),
              "prompt_limit": config.MAX_PROMPT_TOKENS,
              "questions_over_limit": [r["id"] for r in rows if r["over_prompt_limit"]],
              "seconds": round(time.time() - t0, 1)}
    if client is not None:
        counts["total_claude_tokens_lines_and_sheet"] = sum(
            r["claude_tokens_lines_and_sheet"] for r in rows)
    save_json(OUT / "fact_select_counts.json", counts)
    print(f"{'id':<7}{'lines':>6}{'diff+':>6}{'diff':>5}{'lead':>5}{'ins':>5}"
          f"{'tok':>7}{'sheet':>6}{'claude':>8}  over  cross")
    for r in rows:
        k = r["lines_by_kind"]
        print(f"{r['id']:<7}{r['lines']:>6}{k.get('differs-instead', 0):>6}"
              f"{k.get('differs', 0):>5}{k.get('leads', 0):>5}{k.get('inside', 0):>5}"
              f"{r['tokens_lines']:>7}{r['tokens_sheet']:>6}"
              f"{r.get('claude_tokens_lines_and_sheet', ''):>8}  "
              f"{'YES' if r['over_prompt_limit'] else '-':<4}  "
              f"{r.get('two_names', '')}")
    print({k: v for k, v in counts.items() if k != "questions"})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
