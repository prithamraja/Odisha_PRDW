# -*- coding: utf-8 -*-
"""WP-D20 T5: run one arm through the service's own writer test, on Sonnet 5.5.

    python DiscoverChat/experiments/wpd20/run_arm.py A --label wpd20_A_pilot --only L06 TWO-01 OPN-03
    python DiscoverChat/experiments/wpd20/run_arm.py B --label wpd20_B_pilot --only L06 TWO-01 OPN-03

Both arms: `run_writer_trial.py --sheets` (the service's Assembler.answer, the
live writer prompt, the live checks and fall-back), with every model call on
Claude Sonnet 5.5 (sonnet.install) and the writer's prompt limit at 32,000
tokens (operator, 2026-12-09). Nothing in run_writer_trial.py is edited: this
wrapper swaps, for this process only:
  arm A  nothing else: the held judge picks, the service's insight cap (8)
  arm B  the held picks -> the round-1 fact lines with their detail
         (armb_records.json, from arm_b.py), each a FactRecord; the insight
         cap with a sheet -> 20, so all 20 picked lines reach the writer
--dry replaces Sonnet with a fake that cites the first record, to test the
path without a paid call.
Outputs go to local_only/wpd20/writer_trials/.
"""
from __future__ import annotations

import argparse
import json
import sys

import common  # noqa: F401  (sys.path)
from common import OUT

LEDGER_LIMIT = 7.0   # operator, 2026-12-09


def ledger() -> float:
    """USD spent so far in this test, from the local call log."""
    import sonnet
    tot = 0.0
    if sonnet.LOG.exists():
        for line in sonnet.LOG.read_text(encoding="utf-8").splitlines():
            u = json.loads(line)["usage"]
            tot += sonnet.usd(u["prompt_tokens"], u["completion_tokens"])
    return tot


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("arm", choices=("A", "B"))
    ap.add_argument("--label", required=True)
    ap.add_argument("--only", nargs="+", required=True)
    ap.add_argument("--max-tokens", type=int)
    ap.add_argument("--dry", action="store_true")
    ap.add_argument("--workers", type=int, default=6)
    args = ap.parse_args(argv)

    import sonnet
    if not args.dry and ledger() >= LEDGER_LIMIT:
        print(f"STOP: USD {ledger():.2f} already spent, limit {LEDGER_LIMIT}")
        return 1
    sonnet.install(prompt_cap=32000)
    if args.dry:
        def fake(prompt, max_tokens, purpose, *, turn_id=None, attempt=None):
            import re
            ids = re.findall(r"\[((?:fl|\d)-[\w-]+)\]", prompt)
            pid = [i for i in ids if not i.startswith("p-")][:1]
            text = (f"This is a dry run sentence [{pid[0]}]." if pid
                    else "This is a dry run sentence.")
            return {"response_text": text, "finish_reason": "stop",
                    "seconds": 0.0, "stop_reason": "end_turn",
                    "usage": {"prompt_tokens": 0, "completion_tokens": 0,
                              "total_tokens": 0, "reasoning_tokens": None}}
        sonnet.ask = fake

    from DiscoverChat import config
    from DiscoverChat.corpus import Finding
    from DiscoverChat.experiments import held_picks, run_writer_trial

    if args.arm == "B":
        config.PROFILE_INSIGHT_CAP = 20
        recs = json.loads((OUT / "armb_records.json").read_text(encoding="utf-8"))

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

        entries = [{"id": q, "question": recs[q]["question"],
                    "route": {"move": "retrieve"}} for q in args.only]
        rows = [(e, [to_record(i, r) for i, r in
                     enumerate(recs[e["id"]]["records"])]) for e in entries]
        held_picks.load_held = lambda: {"entries": entries,
                                        "updated_at": "WP-D20 arm B",
                                        "corpus": {}}
        held_picks.usable = lambda held, corpus, **kw: rows

    before = ledger()
    argv2 = ["--label", args.label, "--sheets", "--only", *args.only,
             "--out-dir", str(OUT / "writer_trials"),
             "--workers", str(args.workers)]
    if args.max_tokens:
        argv2 += ["--max-tokens", str(args.max_tokens)]
    rc = run_writer_trial.main(argv2)
    if not args.dry:
        print(f"this run: USD {ledger() - before:.3f}; test so far: "
              f"USD {ledger():.3f} of {LEDGER_LIMIT}")
    return rc


if __name__ == "__main__":
    sys.exit(main())
