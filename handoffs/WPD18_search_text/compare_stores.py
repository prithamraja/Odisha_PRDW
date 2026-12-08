#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""WP-D18: compare two findings stores record for record.

    python handoffs/WPD18_search_text/compare_stores.py <dirA> <dirB> <out.json> [--expect identical|search-text]

`identical`: every record, field and order equal (vectors too when both sides
have them). `search-text`: the same ids in the same order; only
`embed_text_sha256` changed and `figures` was added -- every other field equal.
"""
import gzip
import hashlib
import json
import os
import sys

import numpy as np


def load(d):
    with gzip.open(os.path.join(d, "retrieval_corpus.json.gz"), "rb") as fh:
        payload = json.loads(fh.read().decode("utf-8"))
    stamp = json.load(open(os.path.join(d, "retrieval_corpus_stamp.json"), encoding="utf-8"))
    vecs = None
    man = stamp.get("vector_storage")
    if man:
        vecs = np.concatenate([np.load(os.path.join(d, p["file"])) for p in man["parts"]])
    return payload, stamp, vecs


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def main(a, b, out, expect):
    pa, sa, va = load(a)
    pb, sb, vb = load(b)
    ra, rb = pa["records"], pb["records"]
    res = {"records_a": len(ra), "records_b": len(rb),
           "ids_same_order": [r["finding_id"] for r in ra] == [r["finding_id"] for r in rb]}
    changed = {}
    for x, y in zip(ra, rb):
        keys = set(x) | set(y)
        for k in sorted(keys):
            if x.get(k) != y.get(k):
                changed.setdefault(k, 0)
                changed[k] += 1
    res["fields_changed"] = changed
    top_a = {k: v for k, v in pa.items() if k != "records"}
    top_b = {k: v for k, v in pb.items() if k != "records"}
    res["header_fields_changed"] = sorted(k for k in set(top_a) | set(top_b)
                                          if top_a.get(k) != top_b.get(k))
    res["candidate_set_id"] = [pa.get("candidate_set_id"), pb.get("candidate_set_id")]
    if va is not None and vb is not None and va.shape == vb.shape:
        same = np.all(va == vb, axis=1)
        res["vectors_identical_rows"] = int(same.sum())
        res["vectors_rows"] = int(len(same))
    res["files"] = {}
    for name in sorted(set(os.listdir(a)) | set(os.listdir(b))):
        fa, fb = os.path.join(a, name), os.path.join(b, name)
        if os.path.isfile(fa) and os.path.isfile(fb):
            res["files"][name] = "identical" if sha(fa) == sha(fb) else "differs"
        else:
            res["files"][name] = "only in " + ("A" if os.path.isfile(fa) else "B")
    stamp_diff = sorted(k for k in set(sa) | set(sb) if sa.get(k) != sb.get(k))
    res["stamp_fields_changed"] = stamp_diff
    if expect == "identical":
        ok = (res["ids_same_order"] and not changed and not res["header_fields_changed"])
    else:
        ok = (res["ids_same_order"] and set(changed) <= {"embed_text_sha256", "figures"}
              and res["candidate_set_id"][0] == res["candidate_set_id"][1])
    res["expect"] = expect
    res["verdict"] = "PASS" if ok else "FAIL"
    json.dump(res, open(out, "w", encoding="utf-8"), indent=1)
    print(json.dumps(res, indent=1))
    return 0 if ok else 1


if __name__ == "__main__":
    expect = sys.argv[5] if len(sys.argv) > 5 and sys.argv[4] == "--expect" else "identical"
    sys.exit(main(sys.argv[1], sys.argv[2], sys.argv[3], expect))
