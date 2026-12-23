"""The picker's test bench. Code-only parts run free of charge; the model runs
need the key in the environment and stop at the USD limit.

    python -m DiscoverChat.picker.bench coverage   where each key fact is
    python -m DiscoverChat.picker.bench code       arm A: list order, no model
    python -m DiscoverChat.picker.bench prompts --ids K01,K03
    python -m DiscoverChat.picker.bench model --arm B --runs 3 --ids K01,…
    python -m DiscoverChat.picker.bench topics     Call 1 on the question lists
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

from . import handover, settings
from .flow import Picker, Result
from .listing import number
from .patterns import Patterns
from .score import NOWHERE, Scorer
from .table import Table


def load(a):
    st = settings.load(a.pack, a.view)
    if a.model:
        st.model = dict(st.model, id=a.model)
    if getattr(a, "reasoning", None):         # thinking counts as output: a longer limit
        st.model = dict(st.model, reasoning=dict(effort=a.reasoning), timeout=600,
                        max_output_tokens=16000)
    df = pd.read_parquet(os.path.join(a.views_dir, st.file))
    t = Table(df, st.roles, st.groupings)
    pats = Patterns.load(a.patterns, st, t) if a.patterns else None
    return Picker(t, st, pats, a.templates)


def keys(a):
    k = yaml.safe_load(open(a.keys or os.path.join(a.pack, "picker_keys.yaml"), encoding="utf-8"))
    want = set(a.ids.split(",")) if a.ids else None
    qs = [q for q in k["questions"] if (not want or q["id"] in want)
          and (not a.tune or q.get("tune"))]
    return k, qs


def given(p: Picker, q):
    """The key's own names and topics: a perfect Call 1."""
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
    pat = lambda xs: sum(r.lines[i - 1].heading == "Patterns" for i in xs)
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
    cl = Client(p.st.model, a.log, a.stop)
    sc, t0 = Scorer(p), time.time()

    def one(job):
        q, run = job
        ask = lambda call, prompt, schema: cl.ask(call, prompt, schema)
        r = p.run(q["question"], ask, None if full_call1 else given(p, q))
        return dict(summary(p, q, r, sc), run=run, arm=a.arm)
    jobs = [(q, k) for k in range(1, a.runs + 1) for q in qs]
    with ThreadPoolExecutor(a.workers) as ex:
        rows = list(ex.map(one, jobs))
    print(f"{len(rows)} runs, {time.time() - t0:.0f} s, USD {cl.spent:.4f} so far")
    return rows


def topics_run(p, a, k):
    from .client import Client
    cl = Client(p.st.model, a.log, a.stop)

    def one(job):
        kind, q, want = job
        r = Result(q)
        p.read_question(r, lambda c, pr, s: cl.ask(c, pr, s))
        ok = r.stopped if kind == "cannot" else (
            not r.stopped and [list(n) for n in r.names] == want)
        return dict(kind=kind, question=q, topics=r.topics, stopped=r.stopped,
                    names=[list(n) for n in r.names], want=want, ok=ok, log=r.log)
    jobs = [("cannot", q, None) for q in k["cannot_answer"]]
    jobs += [("must_not_stop", x["question"], x["names"]) for x in k["must_not_stop"]]
    with ThreadPoolExecutor(a.workers) as ex:
        rows = list(ex.map(one, jobs))
    for r in rows:
        if not r["ok"]:
            print("  ", r["kind"], "|", r["question"], "| topics", r["topics"], "|", r["names"])
    print("stopped", sum(r["stopped"] for r in rows if r["kind"] == "cannot"), "of",
          len(k["cannot_answer"]), "| wrong stops",
          sum(r["stopped"] for r in rows if r["kind"] != "cannot"), "| names right",
          sum(r["ok"] for r in rows if r["kind"] != "cannot"), "of", len(k["must_not_stop"]),
          f"| USD {cl.spent:.4f}")
    return rows


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("what", choices=["coverage", "code", "prompts", "model", "topics", "balance"])
    ap.add_argument("--pack", required=True)
    ap.add_argument("--view", required=True)
    ap.add_argument("--views-dir", required=True)
    ap.add_argument("--patterns")
    ap.add_argument("--keys")
    ap.add_argument("--templates")
    ap.add_argument("--ids")
    ap.add_argument("--tune", action="store_true")
    ap.add_argument("--arm", default="B")
    ap.add_argument("--runs", type=int, default=3)
    ap.add_argument("--model")
    ap.add_argument("--reasoning", choices=["low", "medium", "high"])
    ap.add_argument("--log", default="local_only/picker_calls_d22.jsonl")
    ap.add_argument("--stop", type=float, default=2.0, help="USD, over the whole log")
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--given", action="store_true", help="model: use the key's names and topics")
    ap.add_argument("--call1-from", help="code: use the names and topics of a saved model run")
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    p = load(a)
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
            from . import prompts
            r.prompts["call1"] = prompts.call1(p.st, p.topics, r.question, a.templates)
            for c in ("call1", "call2", "call3"):
                print(f"\n===== {q['id']} {c} ({handover.count_tokens(r.prompts.get(c, ''))} tokens)"
                      f"\n{r.prompts.get(c, '(no call)')}")
    elif a.what == "model":
        rows = model_run(p, a, qs, not a.given)
        table(rows)
    elif a.what == "topics":
        rows = topics_run(p, a, k)
    elif a.what == "balance":
        from .client import Client
        print(Client(p.st.model, a.log, a.stop).balance())
    if a.out and rows is not None:
        save(a.out, rows)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
