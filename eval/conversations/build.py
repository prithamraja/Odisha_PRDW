"""Check the test conversations and write ask_conversations.json.

    python -B build.py [path to the .duckdb file]

For every expected answer it runs the prepared question on the data, so the true
figures are never typed by hand. It fails if a prepared question does not exist or
cannot take a detail, if a place or year comes from nowhere, or if "the highest" is
a tie.
"""
import datetime, io, contextlib, json, logging, re, sys, time
from concurrent.futures import ProcessPoolExecutor
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
ASK = HERE.parents[1] / "Ask"
sys.path[:0] = [str(HERE), str(ASK)]
from conversations import CONVERSATIONS, PARKED, TODAY  # noqa: E402

SLOT = dict(d="district_name", b="block_name", g="gp_name", g2="gp_name_2", y="date_range")
S = {}


def start(db):
    logging.disable(50)
    with contextlib.redirect_stdout(io.StringIO()):
        from db_factory import open_analytical_db
        from query_router.template_catalog import ALL_TEMPLATES, bind
        S.update(a=open_analytical_db(Path(db).resolve()), T=ALL_TEMPLATES, bind=bind)
    S["gp"] = dict(S["a"].execute("select gp_name, gp_lgd_code from gram_panchayat").fetchall())


def plain(v):
    if isinstance(v, Decimal): return float(v)
    if isinstance(v, (datetime.date, datetime.datetime)): return v.isoformat()[:10]
    return v


def run(job):
    """(columns, rows) or an error string for one prepared question."""
    tid, p = job
    loose = tid.startswith("~"); tid = tid.lstrip("~")
    if tid not in S["T"]: return "no such prepared question"
    slots = {s["name"]: s for s in S["T"][tid]["param_slots"]}
    out = {}
    for k, v in p.items():
        k = SLOT.get(k, k)
        if k not in slots:
            if loose and k in ("status", "group_by"): continue
            return f"cannot take {k}"
        if k.startswith("gp_name"): v = S["gp"].get(v) or f"?{v}"
        out[k] = [v] if slots[k].get("list") and not isinstance(v, list) else v
        if isinstance(v, list) and not slots[k].get("list"): return f"takes one {k} at a time"
    try:
        r = S["a"].execute(*S["bind"](tid, out))
        return list(r.description), [[plain(x) for x in row] for row in r.fetchall()]
    except Exception as e:
        return f"{type(e).__name__}: {str(e)[:120]}"


MONEY = re.compile(r"amount|expenditure|cost|balance")


def num(v, col=""):
    if v is None: return "none"
    if isinstance(v, str): return v
    if col.startswith("pct"): return f"{v:g}%"
    if MONEY.search(col): return ("-" if v < 0 else "") + "₹" + num(round(abs(v)))
    if float(v) != int(v): return f"{v:.2f}".rstrip("0").rstrip(".")
    s = str(abs(int(v))); head, tail = s[:-3], s[-3:]
    head = re.sub(r"(?<=\d)(?=(\d\d)+$)", ",", head)
    return ("-" if v < 0 else "") + (head + "," if head else "") + tail


def key(p): return json.dumps(p, sort_keys=True)
def place(p): return tuple((k, x) for k in ("d", "b", "g", "g2") if k in p for x in (p[k] if isinstance(p[k], list) else [p[k]]))


def main():
    t0 = time.time()
    db = sys.argv[1] if len(sys.argv) > 1 else str(ASK / "data" / "panchayat_1.duckdb")
    bad, warn = [], []
    # "@top" is filled from the table it points at, so those jobs run second.
    parts = [(ci, mi, pi, p) for ci, c in enumerate(CONVERSATIONS, 1) for mi, m in enumerate(c["messages"], 1)
             for pi, p in enumerate(m["parts"], 1)]
    with ProcessPoolExecutor(6, initializer=start, initargs=(db,)) as pool:
        res = {}
        def need(only_top):
            js = {(t, key(p["p"])): (t, p["p"]) for *_, p in parts if p["do"] == "answer" for t in p["ids"]
                  if (t, key(p["p"])) not in res and "@top" not in p["p"].values()}
            for k, r in zip(js, pool.map(run, js.values(), chunksize=4)): res[k] = r
        need(False)
        for ci, mi, pi, p in parts:
            if "@top" in p.get("p", {}).values():
                src = next(q for c_, m_, _, q in parts if c_ == ci and q["do"] == "calculate" and m_ < mi)
                tab = next(q for c_, m_, _, q in parts if c_ == ci and str(m_) == src["on"])
                cols, rows = res[(tab["ids"][0], key(tab["p"]))]
                p["p"]["d"] = max(rows, key=lambda r: r[cols.index(src["col"])] or 0)[0]
        need(True)

    out = []
    for ci, c in enumerate(CONVERSATIONS, 1):
        cid = f"C{ci:02d}"; at = {}; last = None; msgs = []
        for mi, m in enumerate(c["messages"], 1):
            text = m["text"].lower(); done = []
            if m["gap_minutes"] > 30: last = None
            for pi, p in enumerate(m["parts"], 1):
                w = f"{cid} message {mi} part {pi}"; e = {k: v for k, v in p.items() if k not in ("p", "show")}
                on = p.get("on")
                if on and on not in at and f"{on}.1" not in at: bad.append(f"{w}: leans on {on}, which does not exist")
                src = at.get(on) or at.get(f"{on}.1") if on else last
                if p["do"] == "answer":
                    q = p["p"]; ok = []
                    for t in p["ids"]:
                        r = res[(t, key(q))]
                        if isinstance(r, str): warn.append(f"{w}: {t} {r}")
                        else: ok.append(t.lstrip("~"))
                    if p["ids"][0] not in ok: bad.append(f"{w}: first choice {p['ids'][0]} fails: {res[(p['ids'][0], key(q))]}"); continue
                    e["ids"] = ok; cols, rows = res[(ok[0], key(q))]
                    col, how = p["show"]; j = cols.index(col) if col in cols else None
                    if col and j is None: bad.append(f"{w}: no column {col} in {cols}"); continue
                    lab = lambda r: " / ".join(str(x) for x in r[:1])
                    if how == "one":
                        if len(rows) > 1: bad.append(f"{w}: expected one row, got {len(rows)}: {rows[:3]}"); continue
                        e["truth"] = num(rows[0][j] or 0, col) if rows else "0"
                    elif how == "sum": e["truth"] = num(sum(r[j] or 0 for r in rows), col) + ""
                    elif how == "rows": e["truth"] = f"{len(rows)} rows" if len(rows) != 1 else "1 row: " + ", ".join(num(x) for x in rows[0] if x is not None)
                    elif how == "first": e["truth"] = f"{len(rows)} rows. First: {rows[0][1]}, {num(rows[0][j], col)}"
                    elif how == "top":
                        e["truth"] = "; ".join(f"{lab(r)}: {num(r[j], col)}" for r in rows[:3]) + (f" … ({len(rows)} rows)" if len(rows) > 3 else "")
                        if len(rows) > 1 and rows[0][j] == rows[1][j]: warn.append(f"{w}: tie at the top: {e['truth']}")
                    elif how == "list": e["truth"] = "; ".join(f"{lab(r)}: {num(r[j], col)}" for r in rows)
                    e["details"] = {SLOT.get(k, k): v for k, v in q.items()}
                    # where did the place and the year come from?
                    pl, yr = place(q), q.get("y"); f = {}
                    if "P" in p["keep"]:
                        f["place"] = "kept"; f["kept"] = [v for _, v in place(src["p"])] if src else []
                        if not src or not set(place(src["p"])) <= set(pl) or not place(src["p"]): bad.append(f"{w}: says the place is kept, but it was {src and place(src['p'])}, now {pl}")
                    elif pl:
                        tab = (src or {}).get("rows") or []
                        for k, v in pl:
                            for one in [v]:
                                named = one.lower()[:5] in text.replace("kordha", "khordha").replace("bhubaneshwar", "bhubaneswar")
                                row = any(str(one) in map(str, r) for a in at.values() for r in a.get("rows", []))
                                if named: f["place"] = "in the message"
                                elif re.search(r"[\u0b00-\u0b7f]", text): f["place"] = "in the message"
                                elif row: f["place"] = "from a row of an earlier table"
                                elif src and place(src["p"]) and v in [x for _, x in place(src["p"])]: f["place"] = "from the older question"
                                else: bad.append(f"{w}: {one} comes from nowhere")
                    if "Y" in p["keep"]:
                        f["year"] = "kept"
                        if not src or src["p"].get("y") != yr: bad.append(f"{w}: says the year is kept, but it was {src and src['p'].get('y')}, now {yr}")
                    elif yr:
                        ys = yr if isinstance(yr, list) else [yr]
                        lit = all(y[:4] in text or y[2:4] + "-" + y[7:] in text for y in ys)
                        rel = re.search(r"last year|last two years|year before|pichle|gata|break|this year", text)
                        if not (lit or rel): bad.append(f"{w}: year {yr} comes from nowhere")
                        f["year"] = "in the message"
                    e["from"] = f
                    at[f"{mi}.{pi}"] = at_ = dict(p=q, rows=rows, cols=cols); done.append(at_)
                elif p["do"] == "calculate":
                    t = at.get(p["on"]) or at[f"{p['on']}.1"]; j = t["cols"].index(p["col"]); rows = [r for r in t["rows"] if r[j] is not None]
                    v = sorted((r[j] for r in rows), reverse=True); op = p["op"]
                    if op == "sum": e["truth"] = num(sum(v), p["col"])
                    elif op == "average": e["truth"] = num(sum(v) / len(v), p["col"])
                    elif op in ("highest", "lowest"):
                        x = v[0] if op == "highest" else v[-1]; hit = [r for r in rows if r[j] == x]
                        if len(hit) > 1: bad.append(f"{w}: {op} is a tie: {hit}")
                        name = hit[0][t["cols"].index("fiscal_year")] if "fiscal_year" in t["cols"] and len({r[0] for r in rows}) == 1 else hit[0][0]
                        e["truth"] = f"{name}: {num(x, p['col'])}"
                    else:
                        o = sorted(rows, key=lambda r: -r[j])
                        if op == "top" and len(o) > p["n"] and o[p["n"] - 1][j] == o[p["n"]][j]: bad.append(f"{w}: tie at the cut")
                        e["truth"] = "; ".join(f"{r[0]}: {num(r[j], p['col'])}" for r in o[:p["n"] or 20])
                    at[f"{mi}.{pi}"] = dict(p=t["p"], rows=t["rows"], cols=t["cols"]); done.append(at[f"{mi}.{pi}"])
                else:
                    if on: at[f"{mi}.{pi}"] = src; done.append(src)
                    else: at[f"{mi}.{pi}"] = dict(p=p.get("p", {}), rows=[], cols=[])
                m.setdefault("_e", []).append(e)
            if done: last = done[-1]
            msgs.append(dict(n=mi, text=m["text"], gap_minutes=m["gap_minutes"], note=m["note"], expect=m.get("_e", [])))
        out.append(dict(id=cid, group=c["group"], title=c["title"], messages=msgs))
    out = [c for c in out if c["id"] not in PARKED]
    print(f"{len(out)} conversations, {sum(len(c['messages']) for c in out)} messages, {sum(len(m['expect']) for c in out for m in c['messages'])} parts, {len(res)} lookups, {time.time()-t0:.0f} s")
    print("\nPROBLEMS", len(bad)); print("\n".join(bad)); print("\nALTERNATIVES DROPPED / TIES", len(warn)); print("\n".join(warn))
    if not bad:
        (HERE / "ask_conversations.json").write_text(json.dumps(dict(today=TODAY, conversations=out), ensure_ascii=False, indent=1), encoding="utf8", newline="\n")
        import page
        page.write(HERE)
        print("\nwritten")
    return bool(bad)


if __name__ == "__main__":
    sys.exit(main())
