"""The picker's test bench. Code-only parts run free of charge; the model runs
need the key in the environment and stop at the USD limit.

    python -m DiscoverChat.picker.bench coverage   where each key fact is
    python -m DiscoverChat.picker.bench code       arm A: list order, no model
    python -m DiscoverChat.picker.bench prompts --ids K01,K03
    python -m DiscoverChat.picker.bench model --arm B --runs 3 --ids K01,…
    python -m DiscoverChat.picker.bench read --setup G1 --runs 3   the reading step
    python -m DiscoverChat.picker.bench lists --reference …        the list, before any judge
    python -m DiscoverChat.picker.bench balance
"""
from __future__ import annotations

import argparse
import json
import os
import statistics
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pandas as pd
import yaml

from . import closeness, handover, settings
from .flow import Picker, Result
from .listing import number
from .patterns import Patterns
from .score import NOWHERE, Scorer
from .table import Table


def load(a):
    st = settings.load(a.pack, a.view, getattr(a, "version", None))
    if a.model:
        st.model = dict(st.model, id=a.model)
    if getattr(a, "setup", None):
        st.model = dict(st.model, **SETUPS[a.setup])
    if getattr(a, "reasoning", None):         # thinking counts as output: a longer limit
        st.model = dict(st.model, reasoning=dict(effort=a.reasoning), timeout=600,
                        max_output_tokens=16000)
    if getattr(a, "host", None):              # this host and no other
        st.model = dict(st.model, provider=dict(order=[a.host], allow_fallbacks=False))
    if getattr(a, "room", None):
        st.model = dict(st.model, max_output_tokens=a.room)
    if getattr(a, "no_temperature", False):   # leave the field out of the request
        st.model = dict(st.model, temperature=None)
    leave_out(st, getattr(a, "leave_out", None))
    df = pd.read_parquet(os.path.join(a.views_dir, st.file))
    t = Table(df, st.roles, st.groupings)
    pats = Patterns.load(a.patterns, st, t) if a.patterns else None
    if pats and getattr(a, "vectors", None):
        pats.vectors = closeness.Vectors.load(a.vectors, pats.key, closeness.pin().semantic_pin())
    return Picker(t, st, pats, a.templates)


def embedder(a):
    """The service for the subject of a question, where there are vectors to compare it with."""
    return closeness.Service().question if a.vectors else None


def leave_out(st, parts):
    """Blank some of the settings' texts for the reading prompt, to see what
    each one does. Left out here, or missing from the settings: the same prompt."""
    for x in filter(None, (parts or "").split(",")):
        if x == "meanings":
            for t in st.topics:
                t.meaning = ""
        elif x == "hints":
            for kind in st.kinds.values():
                kind.hints = {}
        elif x in ("background", "counting_note", "subject_ask"):
            setattr(st, x, "")
        else:
            raise SystemExit(f"nothing called '{x}' to leave out")


def keys(a):
    k = yaml.safe_load(open(a.keys or os.path.join(a.pack, "picker_keys.yaml"), encoding="utf-8"))
    want = set(a.ids.split(",")) if a.ids else None
    qs = [q for q in k["questions"] if (not want or q["id"] in want)
          and (not a.tune or q.get("tune"))]
    return k, qs


def given(p: Picker, q):
    """The key's own names and topics: a perfect reading."""
    pos = {k: i for i, (k, _) in enumerate(p.topics.items, 1)}
    return dict(names=q["names"], topics=[pos.get(t, p.topics.general) for t in q["topics"]])


def coverage(p, qs):
    sc, tot = Scorer(p), Counter()
    for q in qs:
        r = p.run(q["question"], None, given(p, q))
        print(f"\n{q['id']}  {q['question']}  ({len(r.lines)} lines, "
              f"{sum(x.heading == 'Patterns' for x in r.lines)} patterns)")
        for m in sc.score(r, q)["rows"]:
            s = m.get("status", "opened part")
            tot[s] += 1
            print(f"   {s:<15} {m['say']}")
            for g in m["gaps"]:
                print(f"        gap: {g}")
    print("\n", dict(tot))


def summary(p, q, r: Result, sc: Scorer) -> dict:
    s = sc.score(r, q)
    text = handover.text(r)
    pat = lambda xs: sum(r.lines[i - 1].heading == "Insights" for i in xs)
    return dict(id=q["id"], question=q["question"], names=[list(n) for n in r.names],
                topics=r.topics, stopped=r.stopped, lines=len(r.lines), first=r.first,
                support=r.support, added=r.added, score=s,
                patterns_first=pat(r.first), patterns_all=pat(r.first + r.support),
                menu=[m["label"] for m in r.menu], opened=[o["label"] for o in r.opened],
                log=r.log, handover_tokens=handover.count_tokens(text))


def table(rows):
    print(f"{'id':<5}{'lines':>6}{'first 8':>10}{'in 25':>9}{'seen 8':>8}{'seen 25':>8}{'pat 8':>7}{'pat 25':>8}"
          f"{'handover':>10}  opened / log")
    for r in rows:
        s = r["score"]
        print(f"{r['id']:<5}{r['lines']:>6}{s['first']:>6} of{s['scored']:>2}{s['all']:>6} of"
              f"{s['scored']:>2}{s['seen_first']:>8}{s['seen_all']:>8}{r['patterns_first']:>6}{r['patterns_all']:>8}"
              f"{r['handover_tokens']:>10}  {', '.join(r['opened'])} {'; '.join(r['log'])[:110]}")
    print("total", sum(r["score"]["first"] for r in rows), "and",
          sum(r["score"]["all"] for r in rows), "of", sum(r["score"]["scored"] for r in rows),
          "| seen on the line itself", sum(r["score"]["seen_first"] for r in rows), "and",
          sum(r["score"]["seen_all"] for r in rows))


def save(path, obj):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=1, default=list), encoding="utf-8")


def model_run(p, a, qs, full_call1=True):
    """Runs questions side by side; each keeps its own calls in order."""
    from .client import Client
    cl = Client.of(p.st, a.log, a.stop)
    sc, embed, t0 = Scorer(p), embedder(a), time.time()

    def one(job):
        q, run = job
        ask = lambda call, prompt, schema: cl.ask(call, prompt, schema)
        r = p.run(q["question"], ask, None if full_call1 else given(p, q), embed)
        return dict(summary(p, q, r, sc), run=run, arm=a.arm)
    jobs = [(q, k) for k in range(1, a.runs + 1) for q in qs]
    with ThreadPoolExecutor(a.workers) as ex:
        rows = list(ex.map(one, jobs))
    print(f"{len(rows)} runs, {time.time() - t0:.0f} s, USD {cl.spent:.4f} so far")
    return rows


# ---- the reading step -------------------------------------------------------
SETUPS = {                                    # calls, reasoning
    "G1": dict(read_calls=1, reasoning=dict(effort="none")),
    "G2": dict(read_calls=2, reasoning=dict(effort="none")),
    "G3": dict(read_calls=1, reasoning=dict(effort="high"), timeout=600, max_output_tokens=16000),
}


ASKED = {"new": "reading", "check": "reading_check",      # set -> part of the key file
         "in_hints": "reading_in_hints", "beyond": "reading_beyond_hints", "refuse": "reading_refuse",
         "subject": "reading_subject", "no_subject": "reading_no_subject", "refuse_too": "reading_refuse_too",
         "places": "reading_places", "people": "reading_people", "topics": "reading_topics",
         "refuse_more": "reading_refuse_more", "grants": "reading_grants"}


def reading_questions(k, tune=False) -> list:
    """Every question whose reading is checked, with what is right: {set, id,
    question, names: [right answers] or None, topics or None, decline}."""
    out = [dict(q, set=s) for s, part in ASKED.items() for q in k.get(part) or []]
    cut = k.get("tune_first", 0)
    out += [dict(set="cannot", id=f"C{i:02}", question=q, decline=True, tune=i <= cut)
            for i, q in enumerate(k["cannot_answer"], 1)]
    out += [dict(set="extra", id=f"X{i:02}", question=q, decline=True)
            for i, q in enumerate(k.get("cannot_answer_extra") or [], 1)]
    out += [dict(set="held", id=f"H{i:02}", question=x["question"], names=[x["names"]])
            for i, x in enumerate(k["must_not_stop"], 1)]
    have = {x["question"] for x in out}       # the scored questions not asked above
    out += [dict(set="key", id=q["id"], question=q["question"], names=[q["names"]],
                 topics=q["topics"]) for q in k["questions"] if q["question"] not in have]
    return [q for q in out if q.get("tune")] if tune else out


def judge_reading(p, q, r) -> dict:
    names = {tuple(n) for n in r.read}
    keys = [t.key for t in p.topics.chosen(r.topics)]
    row = dict(subject=r.subject, placed=r.placed, names=sorted(map(list, names)), topics=keys, stopped=r.stopped,
               missed=r.missed, how=r.how, log=r.log)
    if q.get("decline"):
        return dict(row, ok=r.stopped)
    right = [{tuple(n) for n in x} for x in q["names"]]
    row["names_ok"] = names in right
    swap = {tuple(v): k for k, v in (q.get("harmless") or {}).items()}
    row["harmless"] = not row["names_ok"] and any(
        {n if n not in swap else next(m for m in x if m[1] == swap[n]) for n in names} == x
        for x in right)
    row["topic_ok"] = bool(set(keys) & set(q["topics"])) if q.get("topics") else None
    if "allowed" in q:                        # strict: no topic beyond the right ones and these
        row["topic_ok"] = row["topic_ok"] and set(keys) <= {*q["topics"], *q["allowed"]}
    row["ok"] = row["names_ok"] and row["topic_ok"] is not False and not r.stopped
    return row


def read_run(p, a, k) -> list:
    from .client import Client
    qs = reading_questions(k, a.tune)
    if a.ids:
        qs = [q for q in qs if q["id"] in a.ids.split(",")]
    if a.sets:
        qs = [q for q in qs if q["set"] in a.sets.split(",")]
    cl = Client.of(p.st, a.log, a.stop)

    def one(job):
        q, run = job
        r, t0 = Result(q["question"]), time.time()
        p.read_question(r, lambda c, pr, s: cl.ask(c, pr, s))
        return dict(id=q["id"], set=q["set"], question=q["question"], run=run, setup=a.setup,
                    seconds=round(time.time() - t0, 2), **judge_reading(p, q, r))
    jobs = [(q, n) for n in range(1, a.runs + 1) for q in qs]
    before = cl.spent
    with ThreadPoolExecutor(a.workers) as ex:
        rows = list(ex.map(one, jobs))
    print(f"{a.setup}: {len(rows)} readings, USD {cl.spent - before:.4f}, {cl.spent:.4f} so far in all")
    reading_table(rows)
    return rows


def reading_table(rows):
    """Per run: each measure of the brief's table; then every miss."""
    def count(xs, f):
        xs = [x for x in xs if f(x) is not None]
        return f"{sum(bool(f(x)) for x in xs)} of {len(xs)}" if xs else "-"
    runs = sorted({r["run"] for r in rows})
    asked = lambda r: "names_ok" in r
    lines = [("names right, held 24", lambda r: r["names_ok"] if r["set"] == "held" else None)]
    for s in [s for s in ASKED if any(r["set"] == s for r in rows)]:
        lines += [(f"names right, {s}", lambda r, s=s: r["names_ok"] if r["set"] == s and asked(r) else None),
                  ("  wrong but harmless", lambda r, s=s: r["harmless"] if r["set"] == s and asked(r) else None),
                  (f"topic right, {s}", lambda r, s=s: r["topic_ok"] if r["set"] == s and asked(r) else None),
                  (f"declined, {s}", lambda r, s=s: r["stopped"] if r["set"] == s and not asked(r) else None)]
    lines += [("declined, 20 and 10", lambda r: r["stopped"] if r["set"] in ("cannot", "extra") else None),
              ("wrongly declined", lambda r: r["stopped"] if asked(r) else None)]
    print(f"{'':<24}" + "".join(f"{'run ' + str(n):>12}" for n in runs))
    for name, f in lines:
        print(f"{name:<24}" + "".join(f"{count([r for r in rows if r['run'] == n], f):>12}" for n in runs))
    ts = sorted(r["seconds"] for r in rows)
    print(f"seconds for each question: middle {statistics.median(ts):.1f}, "
          f"19 in 20 under {ts[int(len(ts) * .95) - 1]:.1f}, slowest {ts[-1]:.1f}")
    bad = {}
    for r in rows:
        if not r["ok"]:
            what = f"names {[n[1] for n in r['names']]} topics {r['topics']}" + (" STOPPED" if r["stopped"] else "")
            bad.setdefault((r["id"], r["question"], what), []).append(r["run"])
    for (i, q, what), ns in sorted(bad.items()):
        print(f"   {i} {q} -> {what} (runs {','.join(map(str, ns))})")


# ---- the list, before any judge ----------------------------------------------
def lists(p, a, k, qs) -> list:
    """The brief's checks on the list: the must-haves are on it, a question
    about two or more names opens with them together, and no list is too long.
    On the key's own reading, or on a saved model reading (--reading)."""
    pos = {key: i for i, (key, _) in enumerate(p.topics.items, 1)}
    read = {}
    if a.reading:
        for x in json.load(open(a.reading, encoding="utf-8")):
            if x["run"] == a.run:
                read[x["question"]] = dict(names=x["names"], topics=[pos[t] for t in x["topics"]] or [0],
                                           subject=x.get("subject"), how=x.get("how"))
    ref = {x["id"]: {m["say"]: m["gaps"] for m in x["score"]["rows"] if m["kind"] != "gap"}
           for x in json.load(open(a.reference, encoding="utf-8"))} if a.reference else {}
    c, sc, rows, tot, embed = p.st.counts, Scorer(p), [], Counter(), embedder(a)
    asked = [dict(q, names=q["names"][0]) for part in ASKED.values() for q in k.get(part) or []
             if not q.get("decline")]
    for q in [*qs, *asked]:
        g = read.get(q["question"]) or given(p, dict(q, topics=q["topics"] if "must" in q else q["topics"][:1]))
        r = p.run(q["question"], None, g, embed)
        n = Counter(ln.heading for ln in r.lines)
        row = dict(id=q["id"], question=q["question"], names=g["names"],
                   topics=[t.key for t in p.topics.chosen(g["topics"])],
                   facts=n["Facts"], insights=n["Insights"],
                   matches=Counter(ln.group for ln in r.lines if ln.heading == "Insights"),
                   too_long=n["Facts"] > c["max_facts"] or n["Insights"] > c["max_insights"])
        if q["id"] in ref:
            row["must"] = sc.must_haves(r, q, ref[q["id"]])
            for m in row["must"]:
                tot[m["where"]] += 1
        if r.narrow:
            row["opens"] = opening(p, r)
        rows.append(row)
        kept = [m for m in row.get("must", []) if m["where"] != NOWHERE]
        print(f"{q['id']} {n['Facts']:>3} facts {n['Insights']:>3} insights"
              + (f"  must-haves {len(kept)} of {len(row['must'])}" if "must" in row else "")
              + (f"  opens with {row['opens']}" if "opens" in row else "")
              + ("  TOO LONG" if row["too_long"] else "") + f"  {q['question']}")
        for m in row.get("must", []):
            if m["lost"]:
                print(f"       lost: {m['say']}  {m['lost']}")
    if tot:
        print(f"must-haves on the list: {sum(tot.values()) - tot[NOWHERE]} of {sum(tot.values())}", dict(tot))
    print("lists that are too long:", sum(x["too_long"] for x in rows), "of", len(rows))
    return rows


def opening(p, r) -> str:
    """What the list of a question with several kinds of name opens with."""
    units = p.topics.facts(r.topics)
    label = p.st.say_group(r.names, r.narrow)
    head = [ln for ln in r.lines if ln.heading == "Facts" and ln.group == label]
    n = sum(ln.opens for ln in head)          # a plain line for few rows, or for a stage
    if n and r.lines[:n] != [ln for ln in head if ln.opens]:
        return "SOMETHING ELSE"
    first, head = f"{n} plain line{'s' * (n > 1)}, then " if n else "", head[n:]
    if n and not head:
        then = [ln for ln in r.lines if ln.heading == "Facts"][n:]
        want = [u for u in units if u in {(ln.subject, ln.measure) for ln in then}]
        ok = [(ln.subject, ln.measure) for ln in then][:len(want)] == want
        return first + then[0].group + ("" if ok else " NOT ON TOPIC")
    have = {(ln.subject, ln.measure) for ln in head}
    want = [u for u in units if u in have]
    ok = r.lines[n:n + len(want)] == head[:len(want)] \
        and [(ln.subject, ln.measure) for ln in head[:len(want)]] == want
    return f"{first}{len(want)} facts of the topic about {label}" if ok and want else "SOMETHING ELSE"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("what", choices=["coverage", "code", "prompts", "model", "read", "lists", "balance"])
    ap.add_argument("--pack", required=True)
    ap.add_argument("--view", required=True)
    ap.add_argument("--views-dir", required=True)
    ap.add_argument("--patterns")
    ap.add_argument("--vectors", help="made from these patterns by closeness.py; the subject of a question is then "
                                      "sent to the embedding service")
    ap.add_argument("--keys")
    ap.add_argument("--templates")
    ap.add_argument("--ids")
    ap.add_argument("--reading", help="lists: a saved run of the reading step, instead of a perfect one")
    ap.add_argument("--run", type=int, default=1, help="lists: which run of it")
    ap.add_argument("--reference", help="lists: a saved `code` run with no limit on the list")
    ap.add_argument("--tune", action="store_true")
    ap.add_argument("--setup", choices=list(SETUPS), help="read: which of the three set-ups")
    ap.add_argument("--sets", help="read: only these sets of questions (new,check,in_hints,beyond,refuse,subject,no_subject,"
                                   "refuse_too,places,people,topics,refuse_more,grants,cannot,extra,held,key)")
    ap.add_argument("--version", help="a version of the settings by name, or 'base', instead of the one that is on")
    ap.add_argument("--leave-out", help="blank these texts of the reading prompt: background,meanings,counting_note,hints,subject_ask")
    ap.add_argument("--arm", default="B")
    ap.add_argument("--runs", type=int, default=3)
    ap.add_argument("--model", help="the general model; a judge with a model of its own keeps it")
    ap.add_argument("--reasoning", choices=["low", "medium", "high"])
    ap.add_argument("--host", help="ask only this host for the model")
    ap.add_argument("--no-temperature", action="store_true", help="for a model that does not take one")
    ap.add_argument("--room", type=int, help="the most tokens a reply may have, thinking included")
    ap.add_argument("--log", default="local_only/picker_calls_d23.jsonl")
    ap.add_argument("--stop", type=float, default=0.19, help="USD, over the whole log")
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--given", action="store_true", help="model: use the key's names and topics")
    ap.add_argument("--call1-from", help="code: use the names and topics of a saved model run")
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    p = load(a)
    p.st.judge["step"] = "pick"               # the older way; judge_bench.py tests the scores
    k, qs = keys(a)
    rows = None
    if a.what == "coverage":
        coverage(p, qs)
    elif a.what == "code":
        sc, g = Scorer(p), {q["id"]: given(p, q) for q in qs}
        if a.call1_from:                      # list order on the model's own reading
            for r in json.load(open(a.call1_from, encoding="utf-8")):
                if r["run"] == 1 and r["id"] in g:
                    g[r["id"]] = dict(names=r["names"], topics=r["topics"])
        rows = [dict(summary(p, q, p.run(q["question"], None, g[q["id"]]), sc), run=1, arm="A")
                for q in qs]
        table(rows)
    elif a.what == "prompts":
        for q in qs:
            r = p.run(q["question"], None, given(p, q))
            r.prompts["read"] = p.read_prompt(r)
            for c in ("read", "call2", "call3"):
                print(f"\n===== {q['id']} {c} ({handover.count_tokens(r.prompts.get(c, ''))} tokens)"
                      f"\n{r.prompts.get(c, '(no call)')}")
    elif a.what == "model":
        rows = model_run(p, a, qs, not a.given)
        table(rows)
    elif a.what == "read":
        rows = read_run(p, a, k)
    elif a.what == "lists":
        rows = lists(p, a, k, qs)
    elif a.what == "balance":
        from .client import Client
        print(Client.of(p.st, a.log, a.stop).balance())
    if a.out and rows is not None:
        save(a.out, rows)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
