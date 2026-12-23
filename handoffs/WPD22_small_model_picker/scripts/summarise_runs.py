"""The measures of the brief's 6.4, from the saved runs and the call logs.
Run from the repo root; reads local_only/, prints only counts."""
import glob
import json
import re
import statistics as S
from collections import Counter, defaultdict
from itertools import combinations

import yaml

L = lambda f: json.load(open(f"local_only/runs/{f}.json", encoding="utf-8"))
key = {q["id"]: q for q in yaml.safe_load(open("Insights/domain_pack_prdw/picker_keys.yaml", encoding="utf-8"))["questions"]}
order = [s["key"] for s in yaml.safe_load(open("Insights/domain_pack_prdw/picker.yaml", encoding="utf-8"))["views"]["view1"]["subjects"]] + ["payments", "general"]
ARMS = {"A perfect topics": L("arm_A"), "A Gemma's topics": L("arm_A_gemmatopics_tune") + L("arm_A_gemmatopics_check"),
        "B": L("arm_B_tune") + L("arm_B_check"), "C (round 1)": L("arm_C1_tune") + L("arm_C_check"),
        "Gemma, perfect topics": L("arm_B_given_tune") + L("arm_C_given_check"),
        "round 2, tuning six": L("arm_C2_tune"),
        "Gemma thinking": L("gemma_all"), "A, its topics": L("arm_A_gemmathink"),
        "DeepSeek low": L("dslow_all"), "A, DS low topics": L("arm_A_dslowtopics"),
        "DeepSeek high": L("dshigh_all"), "A, DS high topics": L("arm_A_dshightopics")}
per = {}
for name, rows in ARMS.items():
    by = defaultdict(list)
    for r in rows:
        by[r["id"]].append(r)
    m = lambda f: sum(S.mean(f(r) for r in v) for v in by.values())
    tot = sum(v[0]["score"]["scored"] for v in by.values())
    print(f"{name}: of {tot}: first {m(lambda r: r['score']['first']):.1f} all {m(lambda r: r['score']['all']):.1f}"
          f" | seen {m(lambda r: r['score']['seen_first']):.1f} {m(lambda r: r['score']['seen_all']):.1f}"
          f" | patterns per question: first {m(lambda r: r['patterns_first'])/len(by):.1f} all {m(lambda r: r['patterns_all'])/len(by):.1f}"
          f" | largest hand-over {max(r['handover_tokens'] for r in rows)}")
    per[name] = {k: (round(S.mean(r["score"]["first"] for r in v), 1), round(S.mean(r["score"]["all"] for r in v), 1)) for k, v in by.items()}
    if len(rows) > len(by):
        ov = [len(set(a["first"]) & set(b["first"])) / 8 for v in by.values() for a, b in combinations(v, 2)]
        same = sum(len({tuple(r["first"]) for r in v}) == 1 for v in by.values())
        print(f"   runs agree on the first 8: {S.mean(ov):.0%} of lines; same 8 in the same order in {same} of {len(by)} questions")
        print("   topics:", {k: (sorted({tuple(order[t - 1] for t in r["topics"]) for r in v}), "key", key[k]["topics"]) for k, v in by.items()
                              if any(sorted(order[t - 1] for t in r["topics"]) != sorted(key[k]["topics"]) for r in v)})
        print("   names wrong:", [k for k, v in by.items() if any([list(n) for n in r["names"]] != key[k]["names"] for r in v)])
        print("   log:", Counter(re.sub(r"\d+|'.*'", "#", x) for r in rows for x in r["log"]))
        print("   K01 opened part found:", [x["opened"] for r in by.get("K01", []) for x in r["score"]["rows"] if x["kind"] == "opened"])
        print("   parts opened:", Counter(len(r["opened"]) for r in rows))
print("\nper question (first 8, in 25)")
for k in key:
    print(k, key[k]["question"][:46].ljust(46), len([m for m in key[k]["must"]]), {n: p.get(k) for n, p in per.items()})
c = defaultdict(list)
usd = 0
for f in glob.glob("local_only/picker_calls_d22*.jsonl"):
    raw = open(f, encoding="utf-8", errors="replace").read()
    usd += sum(map(float, re.findall(r'"usd": ([0-9.e-]+)', raw)))
    for line in raw.splitlines():
        try:
            d = json.loads(line)
        except ValueError:
            continue
        c[d["call"]].append(d)
for k, v in sorted(c.items()):
    s = sorted(d["seconds"] for d in v)
    print(k, len(v), "calls | seconds median", s[len(s) // 2], "slowest", s[-1], "| tokens in", round(S.mean(d.get("tokens_in") or 0 for d in v)),
          "out", round(S.mean(d.get("tokens_out") or 0 for d in v)), "| USD each", round(S.mean(d.get("usd") or 0 for d in v), 6),
          "| hosts", dict(Counter(d.get("host") for d in v)), "| errors", sum(bool(d["error"]) for d in v), dict(Counter(d.get("finish") for d in v)))
print("USD in all", round(usd, 4))
