"""Questions from start to finish, with the answer the officer would read.

    python -m DiscoverChat.picker.answer --pack Insights/domain_pack_<name> --view view1 \
        --views-dir … --patterns … --vectors … --out answers.json "First question?" "Second question?"

It reads the question, builds the list, has the judge choose the points and the
writer write the answer, all with the models of the settings. ``--dry`` reads and
sends nothing: it takes the general topic, the first lines in list order, and
prints the writer's prompt.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from types import SimpleNamespace

from . import bench

STEPS = (("reading", "read"), ("choosing", "judge"), ("writing", "write"))


def load(a):
    """The flow with everything from the settings. No part is opened (Call 3):
    the writer gets the judge's points only."""
    p = bench.load(SimpleNamespace(**vars(a), templates=None, model=None))
    p.st.counts["max_parts"] = 0
    return p


def one(p, client, embed, question: str) -> dict:
    """One question: the answer, what it was read as, each step's time and cost,
    and ``result``, everything the flow made on the way."""
    calls, start = [], time.time()
    r = p.run(question, lambda call, prompt, schema: client.ask(call, prompt, schema, dict(q=question), calls),
              embed=embed, write=True)
    steps = {name: dict(seconds=round(sum(c["seconds"] or 0 for c in own), 1),
                        usd=round(sum(c["usd"] or 0 for c in own), 5), calls=len(own))
             for name, call in STEPS for own in [[c for c in calls if c["call"].startswith(call)]]}
    return dict(question=question, names=r.names, narrow=r.narrow, missed=r.missed, stopped=r.stopped,
                topics=[t.name for t in p.topics.chosen(r.topics)], points=len(r.points), answer=r.answer,
                words=len(r.answer.split()), seconds=round(time.time() - start, 1), steps=steps,
                usd=round(sum(c["usd"] or 0 for c in calls), 5), log=r.log, prompt=r.prompts.get("write", ""), result=r)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("questions", nargs="+")
    ap.add_argument("--pack", required=True)
    ap.add_argument("--view", required=True)
    ap.add_argument("--views-dir", required=True)
    ap.add_argument("--patterns", required=True)
    ap.add_argument("--vectors", help="without them the insights stand in the order of their score alone")
    ap.add_argument("--version", help="a version of the settings by name, instead of the one that is on")
    ap.add_argument("--log", default="local_only/logs/answers.jsonl")
    ap.add_argument("--stop", type=float, default=0.25, help="USD, over the whole log")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--dry", action="store_true")
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):    # an answer may hold any sign
        sys.stdout.reconfigure(encoding="utf-8")
    p = load(a)
    if a.dry:
        everything = next(i for i, t in enumerate(p.st.topics, 1) if t.general)
        for q in a.questions:
            print(p.run(q, None, dict(names=[], topics=[everything]), write=True).prompts["write"])
        return 0
    from .client import Client
    client, embed = Client.of(p.st, a.log, a.stop), bench.embedder(a)
    with ThreadPoolExecutor(a.workers) as ex:
        rows = list(ex.map(lambda q: one(p, client, embed, q), a.questions))
    for x in rows:
        del x["result"]
    if a.out:
        Path(a.out).write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
    for x in rows:
        said = ", ".join(f"{k} {v['seconds']} s, USD {v['usd']:.4f}" for k, v in x["steps"].items())
        print(f"\n===== {x['question']}\n{x['answer'] or '(outside our records: no answer)'}\n"
              f"----- {x['seconds']} s, USD {x['usd']:.4f}, {x['words']} words ({said})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
