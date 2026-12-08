#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""WP-D18 T1: the three arms of the search text, built and embedded OFFLINE.

    python handoffs/WPD18_search_text/arms.py texts   <arms_dir>
    python handoffs/WPD18_search_text/arms.py balance
    python handoffs/WPD18_search_text/arms.py embed   <arms_dir> --pilot 20
    python handoffs/WPD18_search_text/arms.py embed   <arms_dir> --floor USD

  A (today)  the stored text and the stored vectors -- nothing embedded
  B          readable sentence on line 1, no Highest/Lowest line
  C          readable sentence on line 1, Highest/Lowest line

`texts` builds B and C with the NEW builder's own functions (C is exactly what
`build_records` would embed; B is the same call without figures) and never
writes the store. `embed` embeds every distinct B/C text that is not already a
stored text, into <arms_dir>/arm_vectors.npz (sha256, vectors fp32, pin),
checkpointed after every chunk, with the OpenRouter balance checked against a
stop-floor before each chunk. Same model, dims and pin as the store.
"""
import gzip
import json
import os
import sys
import time
import urllib.request

import numpy as np

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(REPO, "Insights", "src"))

import phase5d_retrieval_corpus as p5d          # noqa: E402

CHUNK = 640          # ten embedding calls of 64 between balance checks


def sha(text):
    import hashlib
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def cmd_texts(arms_dir):
    os.makedirs(arms_dir, exist_ok=True)
    store = p5d.read_corpus_json(p5d.CORPUS_PATH)["records"]
    validator, why = p5d.open_ask_validator()
    if validator is None:
        raise SystemExit("STOP: " + why)
    t0 = time.time()
    records, counts, _stamp = p5d.build_records(validator)
    took = time.time() - t0
    assert [r["finding_id"] for r in records] == [r["finding_id"] for r in store]
    rows = []
    for new, old in zip(records, store):
        c = p5d.candidate_from_record(old)
        text_b = p5d.build_embed_text(c, old["view"], None)
        text_c = new["_embed_text"]
        # The audit path must give the same bytes from the stored record.
        rec = {k: v for k, v in new.items() if not k.startswith("_")}
        assert p5d.regenerate_embed_text(rec) == text_c, new["finding_id"]
        assert p5d.build_embed_text(c, old["view"], new["figures"]) == text_c
        rows.append({
            "id": old["finding_id"], "pattern_type": old["pattern_type"],
            "sha_a": old["embed_text_sha256"],
            "text_b": text_b, "sha_b": sha(text_b),
            "text_c": text_c, "sha_c": sha(text_c),
            "readable_failure": new["_readable_failure"],
            "figures": new["figures"],
        })
    out = os.path.join(arms_dir, "arm_texts.json.gz")
    with gzip.open(out, "wt", encoding="utf-8") as fh:
        json.dump({"build_seconds": round(took, 1), "rows": rows}, fh, ensure_ascii=False)
    stored = {r["sha_a"] for r in rows}
    need = {r["sha_b"]: r["text_b"] for r in rows if r["sha_b"] not in stored}
    need.update({r["sha_c"]: r["text_c"] for r in rows if r["sha_c"] not in stored})
    toks = sum(len(t) for t in need.values()) / 4
    print(json.dumps({
        "records": len(rows), "build_seconds": round(took, 1),
        "b_equals_a": sum(r["sha_b"] == r["sha_a"] for r in rows),
        "c_equals_b": sum(r["sha_c"] == r["sha_b"] for r in rows),
        "readable_failures": sum(1 for r in rows if r["readable_failure"]),
        "with_figures": sum(1 for r in rows if r["figures"]),
        "distinct_texts_to_embed": len(need),
        "approx_tokens_chars_over_4": int(toks),
    }, indent=1))


def balance():
    p5d._load_env()
    key = os.getenv(p5d.EMBED_API_KEY_VAR)
    req = urllib.request.Request("https://openrouter.ai/api/v1/credits",
                                 headers={"Authorization": "Bearer " + key})
    data = json.loads(urllib.request.urlopen(req, timeout=30).read())["data"]
    return round(float(data["total_credits"]) - float(data["total_usage"]), 6), data


def load_done(path):
    if not os.path.exists(path):
        return {}
    d = np.load(path, allow_pickle=False)
    return {str(s): v for s, v in zip(d["sha256"], d["vectors"])}


def save_done(path, done):
    keys = sorted(done)
    tmp = path + ".tmp.npz"
    np.savez(tmp, sha256=np.array(keys), vectors=np.stack([done[k] for k in keys]).astype(np.float32),
             semantic_pin=np.array(json.dumps(p5d.semantic_pin())))
    os.replace(tmp, path)


def cmd_embed(arms_dir, pilot=None, floor=None):
    with gzip.open(os.path.join(arms_dir, "arm_texts.json.gz"), "rt", encoding="utf-8") as fh:
        rows = json.load(fh)["rows"]
    stored = {r["sha_a"] for r in rows}
    need = {}
    for r in rows:
        for k in ("b", "c"):
            if r["sha_" + k] not in stored:
                need.setdefault(r["sha_" + k], r["text_" + k])
    path = os.path.join(arms_dir, "arm_vectors.npz")
    done = load_done(path)
    todo = [(s, t) for s, t in sorted(need.items()) if s not in done]
    if pilot:
        todo = todo[:pilot]
    log = os.path.join(arms_dir, "embed_log.jsonl")
    start_bal, _ = balance()
    print(f"balance before: ${start_bal}; to embed now: {len(todo)} (already done {len(done)}, need {len(need)})")
    if floor is not None and start_bal <= floor:
        raise SystemExit(f"STOP: balance ${start_bal} is at or under the floor ${floor}")
    emb = p5d.Embedder()
    for i in range(0, len(todo), CHUNK):
        if floor is not None:
            bal, _ = balance()
            if bal <= floor:
                print(f"STOP: balance ${bal} at or under the floor ${floor}; {len(done)} saved")
                break
        chunk = todo[i:i + CHUNK]
        vecs = emb.documents([t for _, t in chunk])
        for (s, _), v in zip(chunk, vecs):
            done[s] = v
        save_done(path, done)
        print(f"  {min(i + CHUNK, len(todo))}/{len(todo)} embedded, calls {emb.calls}, waits {emb.rate_limit_waits}", flush=True)
    end_bal, _ = balance()
    entry = {"at": time.strftime("%Y-%m-%dT%H:%M:%S"), "pilot": pilot, "texts": len(todo),
             "chars": sum(len(t) for _, t in todo), "calls": emb.calls,
             "balance_before": start_bal, "balance_after": end_bal,
             "spent": round(start_bal - end_bal, 6), "done_total": len(done), "need_total": len(need)}
    with open(log, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(entry) + "\n")
    print(json.dumps(entry, indent=1))


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "texts":
        cmd_texts(sys.argv[2])
    elif cmd == "balance":
        print(balance()[0])
    elif cmd == "embed":
        args = sys.argv[3:]
        pilot = int(args[args.index("--pilot") + 1]) if "--pilot" in args else None
        floor = float(args[args.index("--floor") + 1]) if "--floor" in args else None
        cmd_embed(sys.argv[2], pilot, floor)
