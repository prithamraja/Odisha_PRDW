#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""WP-D18 report: records shown before and after, search text in full.

    python handoffs/WPD18_search_text/samples.py <arms_dir> <out.md> ID [ID ...]

"Before" is today's text: the new text with line 1 set back to the engine
sentence and the Highest/Lowest line removed -- and it is PROVED to be today's
by its SHA-256 matching the stored `embed_text_sha256` of the old store.
"""
import gzip
import hashlib
import json
import sys


def main(arms_dir, out, ids):
    rows = {r["id"]: r for r in json.load(gzip.open(arms_dir + "/arm_texts.json.gz", "rt",
                                                     encoding="utf-8"))["rows"]}
    sys.path.insert(0, "Insights/src")
    import phase5d_retrieval_corpus as p5d
    old = {r["finding_id"]: r for r in p5d.read_corpus_json(
        "C:/dev/odisha-d18-store-before/retrieval_corpus.json.gz")["records"]}
    parts = []
    for i in ids:
        r, o = rows[i], old[i]
        lines = r["text_c"].split("\n")
        if lines[-1].startswith("Highest:"):
            lines = lines[:-1]
        before = "\n".join([o["sentence"]] + lines[1:])
        proved = hashlib.sha256(before.encode("utf-8")).hexdigest() == o["embed_text_sha256"]
        f = r["figures"] or {}
        figs = {k: v for k, v in f.items() if k != "what_this_is"}
        parts.append(f"### {i} ({r['pattern_type']})\n\n**Before** (today; hash matches the "
                     f"stored one: {'yes' if proved else 'NO'})\n\n```\n{before}\n```\n\n"
                     f"**After** (arm C)\n\n```\n{r['text_c']}\n```\n\n"
                     f"**Stored `figures`** (not in the text; `what_this_is` omitted here)\n\n"
                     f"```json\n{json.dumps(figs, ensure_ascii=False, indent=1)}\n```\n")
    open(out, "w", encoding="utf-8").write("\n".join(parts))
    print("wrote", out)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3:])
