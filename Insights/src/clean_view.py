"""Before mining: clean names and blanks (WP-D21 Step 1, design Part 0).

Reads a view parquet and the deployment's rules (``cleaning.yaml`` and
``name_map.yaml`` in the domain pack) and writes

  * a cleaned copy of the view (same rows, same columns),
  * a names list (one row per name of every mined column, after cleaning),
  * the suggestion list and a run report.

No column name, label or threshold is written in this file: all of them come
from the rules. Code applies the rules; nothing is guessed at run time.
Suggestions for the name map are made, never applied: only entries a person
has validated are applied.

Order of work on a view
  1. name map: validated raw -> clean (or -> blank);
  2. labels listed under a column's ``blank_as`` -> blank;
  3. families: on a row where every family column is blank, the family label
     goes into every family column, and the family's record-only measures are
     set to blank;
  4. column rules for what is still blank: kind 1 fill, kind 2 leave, kind 3
     label;
  5. place names that two codes share get their parent's name in brackets.

The run stops (``CleanStop``) before writing anything when
  1. a used column has blanks, or a "nothing recorded" label, and no rule;
  2. a place code sits under two parents;
  3. the cleaned view's row count or the total of any measure differs from the
     source.

Run from the repository root:
  python Insights/src/clean_view.py --views view1,view2,view3,view4 \
      --out-dir local_only/views_clean \
      --report-dir handoffs/WPD21_clean_mine_describe
then mine with DISCOVER_VIEWS_DIR=local_only/views_clean.
"""
from __future__ import annotations

import argparse
import csv
import difflib
import json
import math
import os
import re
import shutil
import sys
from collections import OrderedDict

import numpy as np
import pandas as pd
import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(HERE)
DEFAULT_PACK = os.path.join(BASE_DIR, "domain_pack_prdw")
DEFAULT_VIEWS_DIR = os.path.join(BASE_DIR, "views_prdw")

WHOLE_TABLE = "(whole table)"


class CleanStop(RuntimeError):
    """A check that stops the run before mining (brief 1.6)."""


# =============================================================================
# Rules
# =============================================================================

def load_yaml(path: str) -> dict:
    with open(path, encoding="utf-8") as fh:
        return yaml.safe_load(fh) or {}


def view_rules(cleaning: dict, view: str) -> dict:
    """The rules one view runs under: the shared settings plus its own block."""
    views = cleaning.get("views") or {}
    if view not in views:
        raise CleanStop(f"no cleaning rules for view {view!r}")
    own = views[view] or {}
    return {
        "suggest": cleaning.get("suggest") or {},
        "code_pattern": cleaning.get("code_pattern"),
        "nothing_recorded_patterns": cleaning.get("nothing_recorded_patterns") or [],
        "file": own.get("file"),
        "engine_config": own.get("engine_config"),
        "describe": own.get("describe"),
        "places": own.get("places") or [],
        "families": own.get("families") or [],
        "columns": own.get("columns") or {},
    }


def is_blank(series: pd.Series) -> pd.Series:
    return series.isna()


def _is_code(value, code_re) -> bool:
    return bool(code_re is not None and code_re.match(str(value)))


def _nothing_recorded(value, patterns) -> bool:
    text = str(value).strip().lower()
    return any(p.search(text) for p in patterns)


# =============================================================================
# 1.1  Name-map suggestions: code suggests, a person validates
# =============================================================================

def suggest_names(df: pd.DataFrame, columns: list, rules: dict) -> list:
    """Rare values that look like a typo, a wrong-column value or junk.

    Returns one dict per suggestion, in column order then value order. Makes
    no change to the data.
    """
    st = rules["suggest"]
    rare_rows = int(st.get("rare_max_rows", 5))
    rare_share = float(st.get("rare_max_share", 0.0))
    alike_min = float(st.get("alike_min", 0.75))
    junk_rows = int(st.get("junk_max_rows", 5))
    junk_len = int(st.get("junk_max_length", 3))
    code_re = re.compile(rules["code_pattern"]) if rules.get("code_pattern") else None

    counts = {}
    for c in columns:
        if c in df.columns and not pd.api.types.is_numeric_dtype(df[c]):
            counts[c] = df[c].dropna().astype(str).value_counts()

    def rare_limit(c):
        return max(rare_rows, rare_share * counts[c].sum())

    common = {}   # lower-case value -> columns where it is common
    for c, vc in counts.items():
        lim = rare_limit(c)
        for v, n in vc.items():
            if n > lim:
                common.setdefault(v.lower(), set()).add(c)

    out = []
    for c, vc in counts.items():
        lim = rare_limit(c)
        commons = [v for v, n in vc.items() if n > lim]
        for v, n in sorted(vc.items(), key=lambda kv: (-kv[1], kv[0])):
            if n > lim or _is_code(v, code_re):
                continue
            hit = None
            # (a) typo of a common value in the same column
            best, best_r = None, 0.0
            for w in commons:
                r = difflib.SequenceMatcher(None, v.lower(), w.lower()).ratio()
                if r > best_r:
                    best, best_r = w, r
            if best is not None and best_r >= alike_min:
                hit = {"rule": "a_typo", "like": best, "alike": round(best_r, 3)}
            # (b) exactly a common value of another column
            if hit is None:
                others = sorted(common.get(v.lower(), set()) - {c})
                if others:
                    hit = {"rule": "b_wrong_column", "like": others[0]}
            # (c) junk: only digits or very short, and very few rows
            if hit is None and n <= junk_rows and (
                    v.strip().isdigit() or len(v.strip()) <= junk_len):
                hit = {"rule": "c_junk"}
            if hit:
                out.append({"column": c, "value": v, "rows": int(n), **hit})
    return out


def validated_entries(name_map: dict, view: str) -> tuple:
    """(validated {column: {raw: clean}}, unvalidated [entries])."""
    ok, pending = {}, []
    for col, entries in ((name_map or {}).get(view) or {}).items():
        for e in entries or []:
            if e.get("validated_by") and e.get("validated_on"):
                ok.setdefault(col, {})[str(e["raw"])] = e.get("clean")
            else:
                pending.append({"column": col, **e})
    return ok, pending


# =============================================================================
# 1.2  Places are known by code
# =============================================================================

def check_places(df: pd.DataFrame, places: list) -> dict:
    """Every code under exactly one parent code, one name per code, and the
    names two codes share. Raises nothing; the caller decides what stops."""
    out = {"levels": [], "multi_parent": [], "multi_name": [], "shared_name": []}
    for i, lv in enumerate(places):
        code, name = lv["code"], lv["name"]
        codes = df[code].astype(str)
        out["levels"].append({"level": lv.get("level", code),
                              "codes": int(codes.nunique()),
                              "names": int(df[name].nunique())})
        names_per_code = df.groupby(codes)[name].nunique()
        for c in sorted(names_per_code[names_per_code > 1].index):
            out["multi_name"].append({"level": lv.get("level"), "code": c,
                                      "names": sorted(df.loc[codes == c, name].astype(str).unique())})
        codes_per_name = df.groupby(df[name].astype(str))[code].nunique()
        for n in sorted(codes_per_name[codes_per_name > 1].index):
            out["shared_name"].append({"level": lv.get("level"), "column": name, "name": n,
                                       "codes": sorted(codes[df[name].astype(str) == n].unique())})
        if i > 0:
            parent = places[i - 1]
            pc = df.groupby(codes)[parent["code"]].nunique()
            for c in sorted(pc[pc > 1].index):
                out["multi_parent"].append({
                    "level": lv.get("level"), "code": c,
                    "parents": sorted(df.loc[codes == c, parent["code"]].astype(str).unique())})
    return out


# =============================================================================
# 1.3 / 1.4  Apply
# =============================================================================

def used_columns_from(engine_cfg=None, describe_cfg: dict | None = None) -> list:
    """The columns the mining settings and the plain-facts settings use."""
    cols = []
    if engine_cfg is not None:
        cols += list(engine_cfg.dimensions) + list(engine_cfg.temporal_dimensions)
        cols += [m.source_column if getattr(m, "source_column", None) else m.name
                 for m in engine_cfg.measures]
    if describe_cfg:
        d = describe_cfg
        cols += [d.get("count_measure")] + list(d.get("main_measures") or [])
        for lad in d.get("ladders") or []:
            cols += list(lad)
        cols += [d.get("time")] + list((d.get("stages") or {}).keys())
        cols += list(d.get("money_chain") or []) + list((d.get("kinds") or {}).keys())
        cols += list(d.get("groupings") or [])
    seen, out = set(), []
    for c in cols:
        if c and c not in seen:
            seen.add(c)
            out.append(c)
    return out


def _numeric_columns(df, columns):
    return [c for c in columns if c in df.columns and pd.api.types.is_numeric_dtype(df[c])]


def clean_view(df: pd.DataFrame, rules: dict, name_map_ok: dict,
               used_columns: list) -> tuple:
    """Apply the rules. Returns (cleaned frame, report dict).

    Raises CleanStop on checks 1 to 3 of brief 1.6.
    """
    src = df
    df = df.copy()
    used = [c for c in used_columns if c in df.columns]
    missing = [c for c in used_columns if c not in df.columns]
    if missing:
        raise CleanStop(f"the settings use columns the view does not have: {missing}")
    col_rules = rules["columns"]
    families = rules["families"]
    patterns = [re.compile(p) for p in rules["nothing_recorded_patterns"]]
    report = OrderedDict(rows_in=int(len(src)), cells_changed=OrderedDict())

    def note(rule, n):
        if n:
            report["cells_changed"][rule] = report["cells_changed"].get(rule, 0) + int(n)

    # -- 1. name map --------------------------------------------------------
    for col, mapping in sorted(name_map_ok.items()):
        if col not in df.columns:
            raise CleanStop(f"the name map names a column the view does not have: {col}")
        s = df[col]
        for raw, clean in mapping.items():
            hit = s.notna() & (s.astype(str) == raw)
            n = int(hit.sum())
            if n == 0:
                report.setdefault("name_map_unused", []).append({"column": col, "raw": raw})
                continue
            df.loc[hit, col] = (np.nan if clean is None else clean)
            note(f"name map: {col}: {raw!r} -> {'blank' if clean is None else repr(clean)}", n)

    # -- 2. "nothing recorded" labels named by a rule -> blank ----------------
    for col, r in col_rules.items():
        for lab in r.get("blank_as") or []:
            hit = df[col].notna() & (df[col].astype(str) == str(lab))
            df.loc[hit, col] = np.nan
            note(f"{col}: {lab!r} counted as blank", hit.sum())

    # -- check 1: every used column with blanks or a nothing-recorded label has a rule
    fam_cols = {c: f for f in families for c in f["columns"]}
    fam_measures = {m: f for f in families for m in f.get("measures_only_with_record") or []}
    fam_blank_rows = {}
    for f in families:
        fam_blank_rows[f["name"]] = df[f["columns"]].isna().all(axis=1)
    no_rule = []
    for c in used:
        s = df[c]
        blanks = s.isna()
        if c in fam_cols and c not in col_rules:
            blanks = blanks & ~fam_blank_rows[fam_cols[c]["name"]]
        if blanks.any() and c not in col_rules:
            no_rule.append({"column": c, "why": "blank", "rows": int(blanks.sum())})
        if not pd.api.types.is_numeric_dtype(s):
            labels = sorted({v for v in s.dropna().astype(str).unique()
                             if _nothing_recorded(v, patterns)})
            if labels:
                no_rule.append({"column": c, "why": "nothing-recorded label",
                                "labels": labels})
    if no_rule:
        report["stop"] = {"check": 1, "columns": no_rule}
        raise CleanStop("used columns with blanks or a nothing-recorded label and "
                        f"no rule: {no_rule}")

    # -- 3. families ------------------------------------------------------------
    for f in families:
        rows = fam_blank_rows[f["name"]]
        report.setdefault("families", []).append(
            {"name": f["name"], "label": f["label"], "rows": int(rows.sum())})
        for c in f["columns"]:
            df.loc[rows, c] = f["label"]
            note(f"family {f['name']!r}: {c} -> {f['label']!r}", rows.sum())
        for m in f.get("measures_only_with_record") or []:
            if m not in df.columns:
                raise CleanStop(f"family {f['name']!r} names a measure the view lacks: {m}")
            hit = rows & df[m].notna()
            if hit.any():
                if not pd.api.types.is_float_dtype(df[m]):
                    df[m] = df[m].astype("float64")
                df.loc[hit, m] = np.nan
            note(f"family {f['name']!r}: {m} set to blank (no record)", hit.sum())

    # -- 4. column rules ----------------------------------------------------------
    for col, r in col_rules.items():
        if col not in df.columns:
            raise CleanStop(f"a rule names a column the view does not have: {col}")
        kind = int(r["kind"])
        blanks = df[col].isna()
        if col in fam_measures:
            blanks = blanks & ~fam_blank_rows[fam_measures[col]["name"]]
        if kind == 1:
            df.loc[blanks, col] = r["fill"]
            note(f"{col}: blank -> {r['fill']!r} (kind 1)", blanks.sum())
        elif kind == 2:
            report.setdefault("kind2_left_blank", OrderedDict())[col] = int(df[col].isna().sum())
        elif kind == 3:
            df.loc[blanks, col] = r["label"]
            note(f"{col}: blank -> {r['label']!r} (kind 3)", blanks.sum())
        else:
            raise CleanStop(f"rule for {col} has an unknown kind {kind}")

    # -- 5. places: check, then name clashes ----------------------------------------
    places = rules["places"]
    if places:
        pc = check_places(df, places)
        report["places"] = pc
        if pc["multi_parent"]:
            report["stop"] = {"check": 2, "multi_parent": pc["multi_parent"]}
            raise CleanStop(f"place codes under two parents: {pc['multi_parent']}")
        for clash in pc["shared_name"]:
            i = [lv.get("level") for lv in places].index(clash["level"])
            lv = places[i]
            hit = df[lv["name"]].astype(str) == clash["name"]
            if i == 0:
                df.loc[hit, lv["name"]] = clash["name"] + " (" + df.loc[hit, lv["code"]].astype(str) + ")"
            else:
                par = places[i - 1]["name"]
                df.loc[hit, lv["name"]] = clash["name"] + " (" + df.loc[hit, par].astype(str) + ")"
            note(f"place name {clash['name']!r} shared by codes {clash['codes']}: parent added", hit.sum())

    # -- check 3: same rows, same measure totals ------------------------------------
    if len(df) != len(src):
        report["stop"] = {"check": 3, "rows": [len(src), len(df)]}
        raise CleanStop(f"row count changed: {len(src)} -> {len(df)}")
    bad = []
    totals = OrderedDict()
    for c in _numeric_columns(src, list(src.columns)):
        a = float(pd.to_numeric(src[c], errors="coerce").fillna(0).sum())
        b = float(pd.to_numeric(df[c], errors="coerce").fillna(0).sum())
        if c in used:
            totals[c] = a
        if not math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-6):
            bad.append({"column": c, "before": a, "after": b})
    if bad:
        report["stop"] = {"check": 3, "totals": bad}
        raise CleanStop(f"measure totals changed: {bad}")
    report["rows_out"] = int(len(df))
    report["measure_totals_unchanged"] = len(totals)
    if list(df.columns) != list(src.columns):
        raise CleanStop("the cleaned view's columns differ from the source")
    return df, report


# =============================================================================
# 1.5  Names list
# =============================================================================

def names_list(df: pd.DataFrame, mined_columns: list, rules: dict,
               ladders: list | None = None) -> list:
    """One row per (column, value) of every mined column, after cleaning."""
    code_re = re.compile(rules["code_pattern"]) if rules.get("code_pattern") else None
    labels = {f["label"] for f in rules["families"]}
    labels |= {r["label"] for r in rules["columns"].values() if int(r["kind"]) == 3}
    place_code = {lv["name"]: lv["code"] for lv in rules["places"]}
    parent_of = {}
    for lad in ladders or []:
        for i in range(1, len(lad)):
            parent_of[lad[i]] = lad[i - 1]
    rows = []
    for c in mined_columns:
        if c not in df.columns:
            continue
        vc = df[c].astype(object).where(df[c].notna(), None).value_counts(dropna=False)
        pcol = parent_of.get(c)
        for v, n in sorted(vc.items(), key=lambda kv: (str(kv[0]),)):
            sub = df[c].astype(str) == str(v)
            if pcol:
                parents = sorted(df.loc[sub, pcol].astype(str).unique())
                parent = " | ".join(parents)
            else:
                parent = WHOLE_TABLE
            code = ""
            if c in place_code:
                code = " | ".join(sorted(df.loc[sub, place_code[c]].astype(str).unique()))
            rows.append(OrderedDict(
                column=c, name=("" if v is None else str(v)), rows=int(n),
                parent_column=pcol or "", parent=parent, code=code,
                not_recorded=str(v) in labels,
                unlabelled_code=_is_code(v, code_re)))
    return rows


def compare_names(current: list, previous: list) -> list:
    old = {(r["column"], r["name"]) for r in previous}
    return [{"column": r["column"], "name": r["name"], "rows": r["rows"]}
            for r in current if (r["column"], r["name"]) not in old]


def read_names_csv(path: str) -> list:
    if not os.path.exists(path):
        return None
    with open(path, encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def write_csv(path: str, rows: list, fields: list | None = None):
    fields = fields or (list(rows[0].keys()) if rows else [])
    with open(path, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields, lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow(r)


# =============================================================================
# One view, end to end
# =============================================================================

def run_one(df: pd.DataFrame, rules: dict, name_map: dict, view: str,
            used_columns: list, mined_columns: list, ladders: list | None,
            previous_names: list | None) -> tuple:
    """Suggest, apply, list. Returns (cleaned frame, report, names, suggestions)."""
    ok, pending = validated_entries(name_map, view)
    sugg = suggest_names(df, [c for c in mined_columns if c in df.columns], rules)
    sugg_keys = {(s["column"], s["value"]) for s in sugg}
    applied = {(c, raw) for c, m in ok.items() for raw in m}
    for s in sugg:
        s["in_name_map"] = (s["column"], s["value"]) in applied
    missed = sorted(applied - sugg_keys)
    cleaned, rep = clean_view(df, rules, ok, used_columns)
    names = names_list(cleaned, mined_columns, rules, ladders)
    rep["suggestions"] = len(sugg)
    rep["suggestions_validated"] = sum(1 for s in sugg if s["in_name_map"])
    rep["suggestions_left_unapplied"] = [s for s in sugg if not s["in_name_map"]]
    rep["validated_not_suggested"] = [{"column": c, "value": v} for c, v in missed]
    rep["name_map_unvalidated"] = pending
    rep["unlabelled_codes"] = [{"column": r["column"], "name": r["name"], "rows": r["rows"]}
                               for r in names if r["unlabelled_code"]]
    rep["new_names"] = (None if previous_names is None
                        else compare_names(names, previous_names))
    rep["names"] = len(names)
    return cleaned, rep, names, sugg


def _engine_config(name: str):
    sys.path.insert(0, HERE)
    import phase4a_engine  # noqa: E402  (registers all four view configs)
    return getattr(phase4a_engine, name)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--views", default="view1")
    ap.add_argument("--pack", default=DEFAULT_PACK)
    ap.add_argument("--views-dir", default=DEFAULT_VIEWS_DIR)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--report-dir", required=True)
    a = ap.parse_args(argv)

    cleaning = load_yaml(os.path.join(a.pack, "cleaning.yaml"))
    name_map = load_yaml(os.path.join(a.pack, "name_map.yaml"))
    os.makedirs(a.out_dir, exist_ok=True)
    os.makedirs(a.report_dir, exist_ok=True)
    status = 0
    for view in [v.strip() for v in a.views.split(",") if v.strip()]:
        rules = view_rules(cleaning, view)
        src_path = os.path.join(a.views_dir, rules["file"])
        df = pd.read_parquet(src_path)
        cfg = _engine_config(rules["engine_config"]) if rules.get("engine_config") else None
        describe = None
        if rules.get("describe"):
            describe = (load_yaml(os.path.join(a.pack, rules["describe"])).get("views") or {}).get(view)
        used = used_columns_from(cfg, describe)
        mined = list(cfg.dimensions) + list(cfg.temporal_dimensions) if cfg else []
        mined = list(OrderedDict.fromkeys(mined))
        ladders = (describe or {}).get("ladders")
        names_path = os.path.join(a.report_dir, f"names_{view}.csv")
        previous = read_names_csv(names_path)
        print(f"[{view}] {src_path}: {len(df):,} rows, {len(used)} used columns")
        try:
            cleaned, rep, names, sugg = run_one(df, rules, name_map, view, used,
                                                mined, ladders, previous)
        except CleanStop as e:
            print(f"[{view}] STOP: {e}")
            with open(os.path.join(a.report_dir, f"clean_{view}_STOP.txt"), "w",
                      encoding="utf-8") as fh:
                fh.write(str(e) + "\n")
            status = 2
            continue
        out_path = os.path.join(a.out_dir, rules["file"])
        if not rules["columns"] and not rules["families"] and not rep["cells_changed"]:
            shutil.copyfile(src_path, out_path)          # no rule, nothing changed
            rep["written"] = "copied unchanged"
        else:
            cleaned.to_parquet(out_path, index=False)
            rep["written"] = "cleaned"
        rep["source"] = os.path.relpath(src_path, os.getcwd())
        rep["output"] = os.path.relpath(out_path, os.getcwd())
        write_csv(names_path, names)
        if sugg:
            write_csv(os.path.join(a.report_dir, f"suggestions_{view}.csv"), sugg,
                      ["column", "value", "rows", "rule", "like", "alike", "in_name_map"])
        with open(os.path.join(a.report_dir, f"clean_{view}_report.json"), "w",
                  encoding="utf-8", newline="\n") as fh:
            json.dump(rep, fh, indent=1, ensure_ascii=False, default=str)
            fh.write("\n")
        print(f"[{view}] {rep['written']}: {sum(rep['cells_changed'].values()):,} cells "
              f"changed; {rep['names']} names; {rep['suggestions']} suggestions "
              f"({rep['suggestions_validated']} validated, "
              f"{len(rep['suggestions_left_unapplied'])} left unapplied); "
              f"validated but not suggested: {rep['validated_not_suggested']}")
    return status


if __name__ == "__main__":
    sys.exit(main())
