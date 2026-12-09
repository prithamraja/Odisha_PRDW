"""Read the PM substitution trial's outputs and print the comparison tables."""
import json, re, statistics as st, sys, os, collections, gzip
from pathlib import Path

OUT = Path(r"C:\dev\odisha-sub-trial")
MIRROR = r"C:\dev\odisha-d15d-pm"
NAMES = {"sol": "gpt-6.2-sol", "gemma": "Gemma 4 31B", "dspro-none": "DeepSeek V4 Pro (off)",
         "dsflash-low": "DS V4.1 Flash (low)", "dsflash-none": "DS V4.1 Flash (off)",
         "kimi-low": "Kimi K3.1 Pro (low)", "glm-low": "GLM 5.3 (low)",
         "muse-low": "Muse Spark Open (low)", "inkling-low": "Inkling (low)",
         "inkling-none": "Inkling (off)",
         "gemma-q8-high": "Gemma 8-bit (high)", "gemma-q8-none": "Gemma 8-bit (off)"}
ORDER = ["sol", "gemma", "dspro-none", "dsflash-low", "dsflash-none", "kimi-low", "glm-low",
         "muse-low", "inkling-low", "inkling-none", "gemma-q8-high", "gemma-q8-none"]


def router(role, label):
    p = OUT / role / label / "router_calls.jsonl"
    ok, err = [], []
    if p.exists():
        for line in open(p, encoding="utf-8"):
            r = json.loads(line)
            (err if "error" in r else ok).append(r)
    return ok, err


def med(xs):
    xs = [x for x in xs if x is not None]
    return st.median(xs) if xs else float("nan")


print("=" * 100)
print("PICKING STEP (the judge): the project's own 61-question test, same candidate lists for every model")
print("=" * 100)
base = None
judge = {}
for label in ORDER:
    p = OUT / "judge" / label / "judge_arm_results.json"
    if p.exists():
        judge[label] = json.load(open(p, encoding="utf-8"))
if "sol" in judge:
    base = {q["id"]: set(q["kept"]) for q in judge["sol"]["questions"]}
hdr = f"{'model':22} {'place hit':>9} {'place prec':>10} {'measure prec':>12} {'false ans':>9} {'kept/q':>6} {'fallbk':>6} {'invented':>8} {'agree w/ sol':>12} {'extra/q':>7} {'sec':>6} {'cents/q':>8}"
print(hdr)
for label, d in judge.items():
    m = d["metrics"]
    rows = d["questions"]
    ok, err = router("judge", label)
    cost = sum(r.get("cost") or 0 for r in ok)
    agree = extra = float("nan")
    if base and label != "sol":
        shares, extras = [], []
        for q in rows:
            s, k = base[q["id"]], set(q["kept"])
            if s:
                shares.append(len(s & k) / len(s))
            extras.append(len(k - s))
        agree, extra = st.mean(shares), st.mean(extras)
    none_rows = [q for q in rows if q["kind"] == "none"]
    falsely = [q["text"][:40] for q in none_rows if q["kept"]]
    print(f"{NAMES[label]:22} {m['geo_hit_rate']:9.1%} {m['geo_place_named_precision']:10.1%} {m['measure_precision']:12.1%} "
          f"{m['none_false_answer_rate']:9.1%} {st.mean(len(q['kept']) for q in rows):6.1f} {m['judge_fallbacks']:6} {m['hallucinated_ids']:8} "
          f"{agree:12.1%} {extra:7.1f} {med([q['seconds'] for q in rows]):6.1f} {100 * cost / len(rows):8.2f}"
          f"  none-kept {sum(1 for q in rows if not q['kept'])}"
          + (f"   FALSELY ANSWERED: {falsely}" if falsely else "") + (f"   transport errors retried: {len(err)}" if err else ""))
if judge:
    any_d = next(iter(judge.values()))
    print("\nother metrics keys:", sorted(any_d["metrics"].keys()))

print()
print("=" * 100)
print("WRITING STEP: the 50 held questions, through the service's own checks")
print("=" * 100)
writer = {}
sol_path = Path(MIRROR) / "handoffs" / "WPD17_cautions" / "live" / "after.json"
writer["sol"] = json.load(open(sol_path, encoding="utf-8"))
for label in ORDER[1:]:
    p = OUT / "writer" / label / f"{label}.json"
    if p.exists():
        writer[label] = json.load(open(p, encoding="utf-8"))
MD = re.compile(r"(^|\n)\s*(#{1,6} |[-*] |\d+\. |\|)|\*\*")
TAG = re.compile(r"\[[^\]\s]+\]")
print(f"{'model':22} {'kept':>5} {'lost':>5} {'1st try':>7} {'wrong nos':>9} {'sec':>6} {'words':>6} {'w/sent':>6} {'cited':>6} {'markdown':>8} {'in tok':>7} {'out tok':>7} {'reason tok':>10} {'cents/q':>8}   lost on")
for label, d in writer.items():
    s = d["summary"]
    rs = d["results"]
    kept = [r for r in rs if not r["lost"]]
    wrong = sum(len(r["wrong_numbers_shown"]) for r in rs)
    ins = st.mean(sum(c["prompt_tokens"] or 0 for c in r["checks"]) for r in rs)
    outs = st.mean(sum(c["completion_tokens"] or 0 for c in r["checks"]) for r in rs)
    reas = st.mean(sum(c.get("reasoning_tokens") or 0 for c in r["checks"]) for r in rs)
    md = sum(1 for r in kept if MD.search(TAG.sub("", r["shown_text"])))
    if label == "sol":
        cost = (ins * 2 + outs * 10) / 1e6 * len(rs)
    else:
        ok, err = router("writer", label)
        cost = sum(r.get("cost") or 0 for r in ok)
    o = s["of_the_kept_answers"]
    print(f"{NAMES[label]:22} {s['kept']:5} {s['lost']:5} {s['passed_first_try']:7} {wrong:9} {s['middle_seconds']:6.1f} "
          f"{o['middle_words']:6} {o['middle_words_per_sentence']:6.1f} {o['middle_findings_used']:6} {md:8} {ins:7.0f} {outs:7.0f} {reas:10.0f} {100 * cost / len(rs):8.2f}   {json.dumps(s['lost_on'])}")

print("\nwhy first drafts were refused (all attempts), by model:")
for label, d in writer.items():
    c = collections.Counter()
    for r in d["results"]:
        for a in r["checks"]:
            for f in a.get("failed_on") or []:
                c[f] += 1
    print(f"  {NAMES[label]:22} {dict(c)}")
