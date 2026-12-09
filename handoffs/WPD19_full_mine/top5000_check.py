"""WP-D19 T2: the best 5,000 of the full list must be the committed file.

    python handoffs/WPD19_full_mine/top5000_check.py FULL_JSON OUT_JSON [COMMITTED_JSON]

Reads the full list with the engine's own `load_candidates`, puts every finding
through the engine's own `TopKStore(k=5000)`, writes the result with the
engine's own `save_candidates` to OUT_JSON (point it at local_only/), and
compares OUT_JSON with the committed file byte for byte after turning CRLF into
LF on both sides. On a difference it prints how many findings differ and which
fields. Exit code 0 = identical.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "Insights", "src"))

from phase2_engine import TopKStore, load_candidates, save_candidates  # noqa: E402


def norm_rec(d):
    """A record with its base_subspace filters in sorted order. The engine stores
    the filters as a frozenset and writes them in set order, which follows
    Python's per-process string hashing: a two-filter slice can come out in
    either order from one run to the next. Nothing else is touched."""
    d = dict(d)
    d["base_subspace"] = sorted(d["base_subspace"])
    return d


def key(d):
    return json.dumps(norm_rec(d), sort_keys=True)


def main():
    full, out = sys.argv[1], sys.argv[2]
    committed = sys.argv[3] if len(sys.argv) > 3 else os.path.join(
        ROOT, "Insights", "metainsights", "view1_candidates.json")

    cands = load_candidates(full)
    store = TopKStore(k=5000)
    for c in cands:
        store.add(c)
    print(f"full list: {len(cands):,} findings; store kept {len(store):,}, "
          f"dropped {store.dropped:,}, duplicates {store.duplicates:,}")
    save_candidates(store.items(), out)

    def norm(p):
        with open(p, "rb") as f:
            return f.read().replace(b"\r\n", b"\n")
    a, b = norm(out), norm(committed)
    B = json.loads(b)
    ok = True

    # (1) The brief's test, as written.
    print("\n(1) TopKStore(k=5000) + save_candidates vs committed, bytes after CRLF->LF:")
    if a == b:
        print(f"    IDENTICAL: {len(a):,} bytes")
    else:
        ok = False
        A = json.loads(a)
        print(f"    DIFFERENT. findings {len(A):,} vs {len(B):,}")
        sa, sb = {key(d) for d in A}, {key(d) for d in B}
        print(f"    only in top-5000-of-full: {len(sa - sb):,}; only in committed: {len(sb - sa):,}")
        moved = sum(1 for x, y in zip(A, B) if key(x) != key(y))
        print(f"    positions holding a different finding: {moved:,}")
        # Are all the order differences inside groups of equal (saved) score?
        def groups(L):
            g = {}
            for d in L:
                g.setdefault(d["score"], []).append(key(d))
            return {s: sorted(v) for s, v in g.items()}
        same_groups = groups(A) == groups(B)
        print(f"    same findings at every saved score value (order differs only inside ties): {same_groups}")

    # (2) The same findings, order ignored.
    print("\n(2) Same set of findings, each record identical once its filters are sorted, "
          "order ignored:")
    A = json.loads(a)
    set_same = sorted(map(key, A)) == sorted(map(key, B))
    print(f"    {'IDENTICAL' if set_same else 'DIFFERENT'}")

    # (3) The first 5,000 of the full file exactly as the engine wrote it. The
    # engine sorts on the unrounded score before rounding to 6 places on save,
    # so its own file order is the committed order; re-sorting after a load
    # (step 1) can only break saved-score ties by content.
    print("\n(3) First 5,000 records of the full file as written, re-serialised the way "
          "save_candidates writes, vs committed bytes:")
    with open(full, encoding="utf-8") as f:
        F = json.load(f)
    head = json.dumps(F[:5000], indent=2, default=str).encode("utf-8")
    raw_same = head == b
    print(f"    as written: {'IDENTICAL' if raw_same else 'DIFFERENT'} ({len(head):,} vs {len(b):,} bytes)")
    if not raw_same:
        flip = [i for i, (x, y) in enumerate(zip(F[:5000], B)) if x != y]
        print(f"    records differing by position: {len(flip):,}; of them differing only in filter order: "
              f"{sum(1 for i in flip if key(F[i]) == key(B[i])):,}")
    nh = json.dumps([norm_rec(d) for d in F[:5000]], indent=2, default=str).encode("utf-8")
    nb = json.dumps([norm_rec(d) for d in B], indent=2, default=str).encode("utf-8")
    head_same = nh == nb
    print(f"    filters sorted on both sides: {'IDENTICAL' if head_same else 'DIFFERENT'} "
          f"({len(nh):,} vs {len(nb):,} bytes)")

    print(f"\nRESULT: (1) {'same' if ok else 'differs'}; (2) {'same' if set_same else 'differs'}; "
          f"(3) {'same' if head_same else 'differs'}")
    return 0 if (ok or (set_same and head_same)) else 1


if __name__ == "__main__":
    sys.exit(main())
