"""The scoring judge's test bench: every set-up on the same lists and keys.

    python -m DiscoverChat.picker.judge_bench run --setup S1 --runs 3 --out …/S1.json
    python -m DiscoverChat.picker.judge_bench report --saved …/runs     the results table
    python -m DiscoverChat.picker.judge_bench look --saved … --setup S1 --ids K05
    python -m DiscoverChat.picker.judge_bench balance

Each question comes with its own names and topics from the key, so that only the
choice of lines is tested. No part is opened (Call 3).
"""
from __future__ import annotations

import argparse
import copy
import itertools
import json
import statistics
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from . import bench, handover, judge
from .score import Scorer

THINKS = dict(id="deepseek/deepseek-v4.1-flash-1017", reasoning=dict(effort="low"),
              timeout=600, max_output_tokens=16000)
# Billed to the account's own key. The host does not take the shape that pins the rows.
CLAUDE = dict(reasoning=dict(effort="low"), temperature=None, timeout=600, max_output_tokens=16000,
              provider=dict(order=["anthropic"], allow_fallbacks=False))


def pinned(model, host, **more):
    """A model that thinks whatever is asked, on one host and no other. The
    thinking is paid as output, so there is plenty of room for it."""
    return dict(id=model, reasoning=dict(effort="low"), timeout=600, max_output_tokens=32000,
                provider=dict(order=[host], allow_fallbacks=False), **more)


def first(shown=True, **conf):
    """WP-D26's: its weights, the background's own opening, and the figures for
    both the judge and the writer or for neither."""
    return (dict(dict(step="score", weight_answers=2, weight_matters=1, weight_unusual=1), **conf),
            dict(judge_opening="", judge_figures=shown, writer_figures=shown))


def now(**conf):
    """WP-D32's: the opening, the weights and the figures as picker.yaml has them."""
    return dict(step="score", calls=1, **conf), {}


SETUPS = {                                    # model settings, judge settings, the other settings
    "C": ({}, *first()),
    "P1": ({}, *first(step="pick")),
    "P2": (THINKS, *first(step="pick")),
    "S1": ({}, *first(calls=1)),
    "S2": ({}, *first(calls=3)),
    "S3": (THINKS, *first(calls=1, fixed_rows=False)),
    "S1x": ({}, *first(calls=1, shuffle=7)),
    "S3x": (THINKS, *first(calls=1, shuffle=7, fixed_rows=False)),
    "S1n": ({}, *first(False, calls=1)),
    "S3n": (THINKS, *first(False, calls=1, fixed_rows=False)),
    "G": ({}, *now()),
    "D": (THINKS, *now(fixed_rows=False)),
    "N": (dict(CLAUDE, id="anthropic/claude-sonnet-5.6"), *now(fixed_rows=False)),
    "O": (dict(CLAUDE, id="anthropic/claude-opus-5.6"), *now(fixed_rows=False)),
    "M": (pinned("meta/muse-glimmer-1.5", "inworld/us"), *now()),
    "E": (pinned("amazon/ergo-1.0", "amazon-bedrock/global", temperature=None), *now()),
    "K": (pinned("meta/muse-spark-open", "together"), *now()),
    "F": (pinned("mistralai/mistral-5-flash", "mistral/zdr", temperature=None), *now()),    # the host that keeps nothing
}
SUMS = {"as decided": {}, "plain sum": dict(weight_answers=1, weight_unusual=0), "answers once": dict(weight_answers=1)}


def set_up(p, name):
    """One set-up, whatever the picker was set to before. It names its own model:
    the judge's model in the settings has no say here."""
    p.as_loaded = st = getattr(p, "as_loaded", None) or copy.copy(p.st)
    model, conf, other = SETUPS[name]
    for k in ("judge_opening", "judge_figures", "writer_figures"):
        setattr(p.st, k, other.get(k, getattr(st, k)))
    p.st.model, p.st.judge = dict(st.model, **model), dict(st.judge, model={}, **conf)
    p.st.counts["max_parts"] = 0
    return p


# ---- running ---------------------------------------------------------------------
def result(p, sc, q, r) -> dict:
    """One question of one run, ready to save."""
    text, detailed = handover.points(r, p.st.judge["handover_tokens"]) if not r.first else (handover.text(r), r.first)
    full = handover.count_tokens(handover.points(r)[0]) if not r.first else None
    return dict(id=q["id"], question=q["question"], tune=bool(q.get("tune")), n=len(r.lines),
                facts=sum(ln.heading == "Facts" for ln in r.lines), lines=[ln.text for ln in r.lines],
                judge_lines=[ln.judge_text or ln.text for ln in r.lines],
                points=r.points, joined=r.joined, scores=r.scores, added=r.added, log=r.log,
                places=sc.places(r, q, r.points), given=sc.places(r, q, r.points, set(detailed)),
                handover=handover.count_tokens(text), full_handover=full, detailed=len(detailed))


def run(p, a, qs) -> list:
    from .client import Client
    cl = Client.of(p.st, a.log, a.stop)
    sc, before, t0 = Scorer(p), cl.spent, time.time()

    def one(job):
        q, k = job
        use, start = [], time.time()
        ask = lambda call, prompt, schema: cl.ask(call, prompt, schema, dict(setup=a.arm, id=q["id"], run=k), use)
        r = p.run(q["question"], None if a.arm == "C" else ask, bench.given(p, q))
        return dict(result(p, sc, q, r), run=k, setup=a.arm, calls=use, wall=round(time.time() - start, 2))
    jobs = [(q, k) for k in range(1, a.runs + 1) for q in qs]
    with ThreadPoolExecutor(a.workers) as ex:
        rows = list(ex.map(one, jobs))
    print(f"{a.arm}: {len(rows)} questions, {time.time() - t0:.0f} s, USD {cl.spent - before:.4f}; "
          f"{cl.spent:.4f} in all")
    return rows


# ---- reading the results ------------------------------------------------------------
def upto(places, k, lead=False) -> int:
    return sum(x["at"] is not None and x["at"] <= k for x in places if x["lead"] or not lead)


def measures(rows) -> dict:
    """One run of one set-up over all its questions."""
    m, u = [x for r in rows for x in r["places"]["must"]], [x for r in rows for x in r["places"]["unusual"]]
    g = [x for r in rows for x in r["given"]["must"]]
    return dict(must=len(m), must_25=upto(m, 25), must_8=upto(m, 8), given_25=upto(g, 25),
                lead=sum(x["lead"] for x in m), lead_5=upto(m, 5, True),
                unusual=len(u), unusual_25=upto(u, 25), unusual_8=upto(u, 8),
                failed=sum(any("fell back to code" in x for x in r["log"]) for r in rows),
                retried=sum(any("could not be read (try 1)" in x for x in r["log"]) for r in rows))


def mean(xs):
    xs = list(xs)
    return statistics.mean(xs) if xs else 0


def overlap(a: list, b: list) -> float:
    """The lines two choices share, of the longer one."""
    return len(set(a) & set(b)) / max(len(a), len(b), 1)


def load_saved(folder, tune=None) -> dict:
    out = {}
    for f in sorted(Path(folder).glob("*.json")):
        for r in json.loads(f.read_text(encoding="utf-8")):
            if tune is None or r["tune"] == tune:
                r["scores"] = {int(i): tuple(s) for i, s in r["scores"].items()}
                out.setdefault(r["setup"], {}).setdefault(r["run"], []).append(r)
    return out


def by_question(run) -> dict:
    return {r["id"]: r for r in run}


def re_choose(p, sc, qs, lists, rows, conf) -> list:
    """The same scores added up in another way, at no cost."""
    out = []
    for r in rows:
        if not r["scores"]:
            out.append(r)
            continue
        x = lists[r["id"]]
        c = judge.choose(x.lines, r["scores"], dict(p.st.judge, **conf))
        x.points, x.joined, x.choice = c.points, c.joined, c
        p.keep_main_lines(x)
        out.append(dict(r, points=x.points, places=sc.places(x, qs[r["id"]], x.points),
                        given=dict(must=[], unusual=[])))
    return out


def report(p, a, k):
    qs, sc = {q["id"]: q for q in k["questions"]}, Scorer(p)
    lists = {i: p.run(q["question"], None, bench.given(p, q)) for i, q in qs.items()}
    saved = load_saved(a.saved, True if a.tune else None)
    print(f"{'':<5}{'runs':>5}{'qs':>4}{'must 25':>9}{'must 8':>8}{'given':>7}{'lead 5':>8}{'unus 25':>9}{'unus 8':>8}"
          f"{'failed':>8}{'retried':>9}")
    for s in [s for s in SETUPS if s in saved]:
        ms = [measures(rows) for rows in saved[s].values()]
        f = lambda key: f"{mean(m[key] for m in ms):.1f}"
        print(f"{s:<5}{len(ms):>5}{len(next(iter(saved[s].values()))):>4}{f('must_25'):>9}{f('must_8'):>8}{f('given_25'):>7}"
              f"{f('lead_5'):>8}{f('unusual_25'):>9}{f('unusual_8'):>8}{sum(m['failed'] for m in ms):>8}{sum(m['retried'] for m in ms):>9}"
              f"   {'  '.join('/'.join(str(m[x]) for x in ('must_25', 'must_8', 'lead_5', 'unusual_25', 'unusual_8')) for m in ms)}")
    m = measures(next(iter(next(iter(saved.values())).values())))
    print(f"out of: {m['must']} must-haves, {m['lead']} lead points, {m['unusual']} unusual insights")
    print("\nseconds, tokens and cost for each question")
    for s in [s for s in SETUPS if s in saved]:
        rows = [r for run in saved[s].values() for r in run if r["calls"]]
        if not rows:
            continue
        w = sorted(r["wall"] for r in rows)
        t = lambda key: mean(sum(c[key] or 0 for c in r["calls"]) for r in rows)
        print(f"{s:<5} middle {statistics.median(w):.1f}  19 in 20 under {w[max(0, -(-len(w) * 19 // 20) - 1)]:.1f}  "
              f"slowest {w[-1]:.1f}  in {t('tokens_in'):.0f}  out {t('tokens_out'):.0f} (thinking {t('tokens_thinking'):.0f})  "
              f"USD {t('usd'):.5f}  | hand-over {mean(r['handover'] for r in rows):.0f} tokens on average, most {max(r['handover'] for r in rows)}, "
              f"points {mean(len(r['points']) for r in rows):.1f}, with detail {mean(r['detailed'] for r in rows):.1f}, "
              f"full detail for {sum(r['detailed'] >= sum(bool(lists[r['id']].lines[i - 1].details) for i in r['points']) for r in rows)} of {len(rows)}")
    print("\nsame lines in the 25")
    for s in SETUPS:
        runs = list(saved.get(s, {}).values())
        for x, y in itertools.combinations(runs, 2):
            print(f"  {s} run {x[0]['run']} and run {y[0]['run']}: "
                  f"{mean(overlap(r['points'], by_question(y)[r['id']]['points']) for r in x if r['id'] in by_question(y)):.0%}")
        for z in saved.get(s + "x", {}).values():
            o = [overlap(r["points"], by_question(z)[r["id"]]["points"]) for x in runs for r in x if r["id"] in by_question(z)]
            print(f"  {s} and shuffled: {mean(o):.0%} (the lowest question {min(o):.0%})")
    print("\nscores")
    for s in [s for s in SETUPS if s in saved and s not in ("C", "P1", "P2")]:
        details(set_up(p, s), s, saved[s], lists, sc, qs)


def details(p, s, runs, lists, sc, qs):
    rows = [r for run in runs.values() for r in run if r["scores"]]
    if not rows:
        return
    print(f"\n {s}")
    for k, name in enumerate(("ANSWERS", "MATTERS", "UNUSUAL")):
        c = Counter(x[k] for r in rows for x in r["scores"].values())
        n = sum(c.values())
        fa = [x[k] for r in rows for i, x in r["scores"].items() if i <= r["facts"]]
        ins = [x[k] for r in rows for i, x in r["scores"].items() if i > r["facts"]]
        print(f"  {name:<8}" + " ".join(f"{v}:{c[v] / n:>4.0%}" for v in range(1, 11))
              + f"   facts {mean(fa):.1f}, insights {mean(ins):.1f}")
    pairs = [(r["scores"][i], o["scores"][i]) for x, y in itertools.combinations(runs.values(), 2) for r in x
             for o in [by_question(y).get(r["id"])] if o and o["scores"] and r["scores"] for i in r["scores"]]
    if pairs:
        print("  between two runs a score moves by " + ", ".join(f"{mean(abs(x[k] - y[k]) for x, y in pairs):.2f} ({n})"
              for k, n in enumerate(("ANSWERS", "MATTERS", "UNUSUAL")))
              + f"; all three the same on {mean(x[:3] == y[:3] for x, y in pairs):.0%} of lines")
    conf, n = p.st.judge, len(rows)
    ch = [(r, judge.choose(lists[r["id"]].lines, r["scores"], conf)) for r in rows]
    links = Counter(why or "used" for _, c in ch for *_, why in c.links)
    print(f"  for each question: dropped for ANSWERS {sum(list(c.dropped.values()).count('answers') for _, c in ch) / n:.1f}, "
          f"for MATTERS {sum(list(c.dropped.values()).count('matters') for _, c in ch) / n:.1f} (kept by a 9 or 10 {sum(len(c.spared) for _, c in ch) / n:.1f}), "
          f"left out as repeats {sum(len(c.repeats) for _, c in ch) / n:.1f}; links {dict(links)} in {n} questions")
    ties, short = [], 0
    for r, c in ch:
        if len(c.points) < conf["max_lines"]:
            short += 1
            continue
        kept = [i for i in r["scores"] if i not in c.dropped and i not in c.repeats]
        last = judge.total(conf, r["scores"][c.points[-1]])
        ties.append(sum(judge.total(conf, r["scores"][i]) == last for i in kept))
    print(f"  lines with the same total as the 25th: {mean(ties):.1f} on average, most {max(ties, default=0)}; "
          f"fewer than 25 points in {short} of {n}; main line put last in {sum(bool(r['added']) for r in rows)}")
    for name, w in SUMS.items():
        ms = [measures(re_choose(p, sc, qs, lists, run, w)) for run in runs.values()]
        print(f"  {name:<13}" + "  ".join(f"{key} {mean(m[key] for m in ms):.1f}"
                                          for key in ("must_25", "must_8", "lead_5", "unusual_25", "unusual_8")))


def look(p, a, k):
    """The points of one run with their scores, and every link the model made."""
    saved = load_saved(a.saved)[a.arm][a.run]
    want = a.ids.split(",") if a.ids else None
    qs = {q["id"]: q for q in k["questions"]}
    for r in saved:
        if want and r["id"] not in want:
            continue
        x = p.run(r["question"], None, bench.given(p, qs[r["id"]]))
        print(f"\n######## {r['id']} {r['question']}  ({r['n']} lines, {r['facts']} facts) {r['places']}")
        for j, i in enumerate(r["points"][:a.top], 1):
            print(f"{j:>3}. [{i}] {r['scores'].get(i, ('', '', ''))[:3]} {r['lines'][i - 1]}")
        if r["scores"] and a.links:
            for i, same, why in judge.choose(x.lines, r["scores"], p.st.judge).links:
                print(f"  LINK {why or 'used'}\n     {i}. {r['lines'][i - 1]}\n     {same}. {r['lines'][same - 1]}")
        for z in r["log"][:8]:
            print("  log:", z)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("what", choices=["run", "report", "look", "balance"])
    for x in ("pack", "view", "views-dir"):
        ap.add_argument(f"--{x}", required=True)
    for x in ("patterns", "keys", "templates", "ids", "log", "out", "saved", "model"):
        ap.add_argument(f"--{x}")
    ap.add_argument("--setup", dest="arm", choices=list(SETUPS), default="C")
    ap.add_argument("--runs", type=int, default=1)
    ap.add_argument("--run", type=int, default=1, help="look: which run")
    ap.add_argument("--stop", type=float, default=0.0, help="USD, over every log in the folder")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--tune", action="store_true", help="only the questions prompts may be tuned on")
    ap.add_argument("--top", type=int, default=25)
    ap.add_argument("--links", action="store_true")
    a = ap.parse_args(argv)
    p = bench.load(a)
    k, qs = bench.keys(a)
    if a.what == "run":
        rows = run(set_up(p, a.arm), a, qs)
        if a.out:
            bench.save(a.out, rows)
    elif a.what == "report":
        report(set_up(p, "S1"), a, k)
    elif a.what == "look":
        look(set_up(p, a.arm), a, k)
    else:
        from .client import Client
        print(Client.of(p.st, a.log, a.stop).balance())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
