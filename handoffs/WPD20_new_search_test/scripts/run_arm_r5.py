# -*- coding: utf-8 -*-
"""WP-D20 revisions 4 + 5: run one arm through the service's own writer test,
on Claude Haiku 5.5.

    python DiscoverChat/experiments/wpd20/run_arm_r5.py A --label r5_A_t0 --only L01 L06 ...
    python DiscoverChat/experiments/wpd20/run_arm_r5.py B --label r5_B_pilot --only L06 TWO-01 OPN-03 \
        --prompt-file DiscoverChat/experiments/wpd20/writer_prompts/haiku_v3.txt --calculator

Both arms: `run_writer_trial.py --sheets` (the service's Assembler.answer, the
live checks and fall-back), every model call on Haiku 5.5 (haiku.install),
the writer's prompt limit at 32,000 tokens (operator, revision 3).
`--prompt-file` is passed through to run_writer_trial.py (its own switch).
Nothing in run_writer_trial.py or the service is edited; for this process only:
  arm A  nothing else: the held judge picks, the service's insight cap (8),
         the place sheets as the service picks them
  arm B  the held picks -> the round-1 fact lines with their detail
         (armb_records_r5.json, from arm_b_r4.py), each a FactRecord; the
         insight cap -> 25 (revision 4 step 7); the WHOLE sheet of every
         named place (revision 4 step 4: the service hands only rows A1-A7
         when two places are named); --calculator offers the calculator to
         the writer on TWO-01..03 (revision 4 step 8)
--stop-at: USD for the whole revision-5 call log; the run refuses to start
past it. --dry: a fake writer that cites the first record (no paid call).
Outputs go to local_only/wpd20/writer_trials/.
"""
from __future__ import annotations

import argparse
import json
import sys

import common  # noqa: F401  (sys.path)
from common import OUT


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("arm", choices=("A", "B"))
    ap.add_argument("--label", required=True)
    ap.add_argument("--only", nargs="+", required=True)
    ap.add_argument("--prompt-file")
    ap.add_argument("--effort", default="medium")
    ap.add_argument("--records", default="armb_records_r5.json")
    ap.add_argument("--calculator", action="store_true")
    ap.add_argument("--cap", type=int, help="insight limit with a sheet (service 8; arm B default 25)")
    ap.add_argument("--full-sheet", action="store_true", help="whole sheet of every named place, either arm (arm B always)")
    ap.add_argument("--match-held", action="store_true", help="arm B: hand only as many lines as the judge kept for that question, the first of round 1's order")
    ap.add_argument("--max-tokens", type=int)
    ap.add_argument("--stop-at", type=float, default=5.0)
    ap.add_argument("--dry", action="store_true")
    ap.add_argument("--model", choices=("haiku", "sol"), default="haiku",
                    help="sol: gpt-6.2-sol on the OpenAI key, as the service calls it")
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--plain-facts", action="store_true",
                    help="add the named names' plain facts (WP-D21) as place-fact groups, beside the sheets")
    ap.add_argument("--prompt-cap", type=int, default=32000)
    args = ap.parse_args(argv)

    import importlib
    haiku = importlib.import_module(args.model)
    if not args.dry and haiku.ledger() >= args.stop_at:
        print(f"STOP: USD {haiku.ledger():.3f} already spent in revision 5, "
              f"limit {args.stop_at}")
        return 1
    if args.model == "sol":
        haiku.STOP_AT = None if args.dry else args.stop_at
        haiku.install(prompt_cap=args.prompt_cap, calculator=args.calculator)
    else:
        haiku.install(prompt_cap=32000, effort=args.effort,
                      calculator=args.calculator)
    if args.dry:
        def fake(prompt, max_tokens, purpose, *, turn_id=None, attempt=None,
                 **kw):
            import re
            from DiscoverChat import llm as _llm
            print(f"DRYTOKENS {turn_id} {_llm.count_tokens(prompt)} "
                  f"plainfacts={prompt.count('[p-pf-')}")
            ids = re.findall(r"^\[([^\]]+)\]", prompt, re.M)
            text = (f"This is a dry run sentence [{ids[0]}]." if ids
                    else "This is a dry run sentence.")
            return {"response_text": text, "finish_reason": "stop",
                    "seconds": 0.0, "stop_reason": "end_turn",
                    "usage": {"prompt_tokens": 0, "completion_tokens": 0,
                              "total_tokens": 0, "reasoning_tokens": None}}
        haiku.ask = fake

    from DiscoverChat import config, place
    from DiscoverChat.corpus import Finding
    from DiscoverChat.experiments import held_picks, run_writer_trial

    if args.arm == "B" or args.full_sheet:
        real_resolve = place.resolve

        def resolve_full(*a, **kw):
            plan = real_resolve(*a, **kw)
            if plan.places:
                plan.mode = place.FULL
            return plan
        place.resolve = resolve_full
    if args.plain_facts:
        import pickle
        import plainfacts
        Q = pickle.load(open(OUT / "r4_lines_by_q.pkl", "rb"))
        names_by_q = {x["question"]: x["names"] for x in Q.values()}
        real_resolve2 = place.resolve

        def resolve_pf(message, *a, **kw):
            plan = real_resolve2(message, *a, **kw)
            plan._pf_names = names_by_q.get(message)
            if plan._pf_names and not plan.places:
                nm = plan._pf_names[0][0]
                plan.places = [{"level": "plain", "code": nm[1], "name": nm[1],
                                "label": nm[1]}]
                plan.mode = place.FULL
            return plan
        place.resolve = resolve_pf
        real_groups = place.groups_for

        def groups_pf(plan, store):
            real = [p for p in plan.places if p["level"] != "plain"]
            saved = plan.places
            plan.places = real
            try:
                groups = real_groups(plan, store) if real else []
            finally:
                plan.places = saved
            names = getattr(plan, "_pf_names", None)
            return groups + (plainfacts.place_groups(names) if names else [])
        place.groups_for = groups_pf
    if args.arm == "B":
        config.PROFILE_INSIGHT_CAP = 25

        recs = json.loads((OUT / args.records).read_text(encoding="utf-8"))

        class FactRecord(Finding):
            """A fact line handed to the writer as a record (test only)."""
            def display_sentence(self) -> str:
                return self.data["sentence"]

            def coverage_line(self) -> str:
                return (f"a fact line built from {self.data['n_findings']} "
                        f"mined findings")

        def to_record(i, r):
            return FactRecord(i, {
                "finding_id": r["id"], "sentence": r["sentence"],
                "view": "view1", "view_title": "Activity Lifecycle",
                "score": 0.0, "in_feed": False, "view_rank": None,
                "feed_rank": None, "measures": [], "geography": {},
                "record_type": "fact_line", "base_subspace": r["slice"],
                "breakdown": "", "measure": "", "pattern_type": "FACT_LINE",
                "exceptions": [], "named_members": [], "figures": None,
                "n_findings": r["n_findings"]})

        if args.match_held:
            held_n = {e["id"]: len(e["findings"]) for e in held_picks.load_held()["entries"]}
            for q in args.only:
                recs[q]["records"] = recs[q]["records"][:held_n[q]]
        entries = [{"id": q, "question": recs[q]["question"],
                    "route": {"move": "retrieve"}} for q in args.only]
        rows = [(e, [to_record(i, r) for i, r in
                     enumerate(recs[e["id"]]["records"])]) for e in entries]
        held_picks.load_held = lambda: {"entries": entries,
                                        "updated_at": "WP-D20 arm B r4",
                                        "corpus": {}}
        held_picks.usable = lambda held, corpus, **kw: rows

    if args.cap:
        config.PROFILE_INSIGHT_CAP = args.cap
    before = haiku.ledger()
    argv2 = ["--label", args.label, "--sheets", "--only", *args.only,
             "--out-dir", str(OUT / "writer_trials"),
             "--workers", str(args.workers)]
    if args.prompt_file:
        argv2 += ["--prompt-file", args.prompt_file]
    if args.max_tokens:
        argv2 += ["--max-tokens", str(args.max_tokens)]
    rc = run_writer_trial.main(argv2)
    if args.calculator:
        import calc
        sess = {t: s.calls for t, s in calc.all_sessions().items()
                if f"-{args.label}-" in t}
        (OUT / "writer_trials" / f"{args.label}_calc.json").write_text(
            json.dumps(sess, ensure_ascii=False, indent=1), encoding="utf-8")
        for t, calls in sess.items():
            ok = sum(1 for c in calls if c.get("ok"))
            print(f"calculator {t}: {len(calls)} calls, {ok} done, "
                  f"{len(calls) - ok} refused")
    if not args.dry:
        print(f"this run: USD {haiku.ledger() - before:.4f}; revision 5 so "
              f"far: USD {haiku.ledger():.4f} (stop at {args.stop_at})")
    return rc


if __name__ == "__main__":
    sys.exit(main())
