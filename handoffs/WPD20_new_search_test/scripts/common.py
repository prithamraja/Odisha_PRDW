# -*- coding: utf-8 -*-
"""WP-D20 shared helpers: paths, the activities table, slice rows, plain words.

Test only. Reads the full list of findings (local only) and the activities
table; writes nothing outside local_only/wpd20/. No model is called here.
"""
from __future__ import annotations

import ast
import json
import pickle
import sys
from pathlib import Path

import numpy as np
import pandas as pd

REPO = Path(__file__).resolve().parents[3]
LOCAL = REPO / "local_only"
OUT = LOCAL / "wpd20"
FULL = LOCAL / "view1_full_candidates.json"
TABLE = REPO / "Insights" / "views_prdw" / "view1_activity_lifecycle.parquet"

for p in (str(REPO), str(REPO / "Insights" / "src")):
    if p not in sys.path:
        sys.path.insert(0, p)

PLACES = ("gp_name", "block_name", "district_name")
OVERSPEND = ("overspend_vs_plan", "overspend_vs_sanction")

FAMILY = {}
for _m in ("total_cost", "work_proposed_cost", "fund_sanctioned_total",
           "total_expenditure", "gen_amount", "sc_amount", "st_amount",
           "fund_tied_total", "fund_untied_total", "fund_abandoned_total"):
    FAMILY[_m] = "money"
for _m in ("n_activities", "is_started", "is_ongoing", "is_completed",
           "is_abandoned", "is_under_approval"):
    FAMILY[_m] = "counts and stages"
for _m in ("is_admin_approved", "has_technical_approval",
           "has_progress_evidence", "evidence_uploads"):
    FAMILY[_m] = "approvals and evidence"
for _m in ("beneficiaries_expected", "trainees_total"):
    FAMILY[_m] = "people"
FAMILY["(varies)"] = "across measures"

TOP = ("OUTSTANDING_1", "ATTRIBUTION", "TOP_TWO")
BOTTOM = ("OUTSTANDING_LAST", "LAST_TWO")

# Plain words for a few values that have one in the data itself: output types
# 104/105/106 hold exactly the rows of work types Unknown/Maintenance/
# Upgradation (checked by crosstab). The other output codes are all New/Fresh
# work and have no plain word anywhere in the repo, so they stay as codes.
VALUE_LABEL = {
    ("output_type_label", "Code 104"): "Code 104 (unknown work type)",
    ("output_type_label", "Code 105"): "Code 105 (maintenance works)",
    ("output_type_label", "Code 106"): "Code 106 (upgradation works)",
}


def load_findings() -> list:
    """The full list (116,662), cached as a pickle beside the outputs."""
    cache = OUT / "_full.pkl"
    if cache.exists() and cache.stat().st_mtime > FULL.stat().st_mtime:
        with open(cache, "rb") as fh:
            return pickle.load(fh)
    with open(FULL, encoding="utf-8") as fh:
        c = json.load(fh)
    OUT.mkdir(parents=True, exist_ok=True)
    with open(cache, "wb") as fh:
        pickle.dump(c, fh)
    return c


def load_table() -> pd.DataFrame:
    df = pd.read_parquet(TABLE)
    return df


def highlight(h) -> tuple:
    if h is None:
        return ()
    return tuple(str(v) for v in ast.literal_eval(h))


def base_key(base) -> tuple:
    return tuple(sorted((str(d), str(v)) for d, v in base))


class Slices:
    """Row masks and per-slice look-ups, cached."""

    def __init__(self, df: pd.DataFrame):
        self.df = df
        self.str_cols = {}
        self._mask = {}
        self._present = {}
        self._nonzero = {}
        self._measure_nonzero = {}

    def col(self, d: str) -> np.ndarray:
        if d not in self.str_cols:
            s = self.df[d]
            self.str_cols[d] = np.where(s.isna(), None, s.astype(str)).astype(object)
        return self.str_cols[d]

    def mask(self, key: tuple) -> np.ndarray:
        if key not in self._mask:
            m = np.ones(len(self.df), bool)
            for d, v in key:
                m &= (self.col(d) == v)
            self._mask[key] = m
        return self._mask[key]

    def rows(self, key: tuple) -> int:
        return int(self.mask(key).sum())

    def row_sig(self, key: tuple) -> bytes:
        return np.packbits(self.mask(key)).tobytes()

    def present(self, key: tuple, d: str) -> set:
        """Values of column d that have at least one row in the slice."""
        k = (key, d)
        if k not in self._present:
            vals = self.col(d)[self.mask(key)]
            self._present[k] = {v for v in set(vals.tolist()) if v is not None}
        return self._present[k]

    def nonzero(self, key: tuple, d: str, measure: str) -> set:
        """Values of column d whose rows in the slice have a non-zero total
        of the measure."""
        k = (key, d, measure)
        if k not in self._nonzero:
            m = self.mask(key)
            vals = self.col(d)[m]
            meas = self.df[measure].to_numpy()[m]
            s = pd.Series(np.nan_to_num(meas.astype(float))).groupby(vals).sum()
            self._nonzero[k] = {v for v, t in s.items() if t != 0}
        return self._nonzero[k]

    def measure_nonzero(self, key: tuple, measure: str) -> bool:
        k = (key, measure)
        if k not in self._measure_nonzero:
            vals = self.df[measure].to_numpy()[self.mask(key)].astype(float)
            self._measure_nonzero[k] = bool(np.any(np.nan_to_num(vals) != 0))
        return self._measure_nonzero[k]


_GLOSS = None


def phrase(col: str) -> str:
    """The service's own plain word for a column or measure (glossary)."""
    global _GLOSS
    if _GLOSS is None:
        from DiscoverChat import glossary
        _GLOSS = glossary
    p = _GLOSS._phrase("view1", col)
    return p or col.replace("_", " ")


def value_label(d: str, v: str) -> str:
    return VALUE_LABEL.get((d, v), v)


PLACE_WORD = {"gp_name": "GP", "block_name": "block",
              "district_name": "district"}


def slice_name(key: tuple) -> str:
    if not key:
        return "all work"
    parts = []
    for d, v in key:
        if d in PLACE_WORD:
            parts.append(f"{v} {PLACE_WORD[d]}")
        else:
            parts.append(f"{phrase(d)}: {value_label(d, v)}")
    return " and ".join(parts)


def member_name(dim: str, v: str) -> str:
    if dim == "measure":
        return phrase(v)
    return value_label(dim, v)


def group_word(dim: str) -> str:
    """The compared group, plural."""
    words = {"gp_name": "GPs", "block_name": "blocks",
             "district_name": "districts", "measure": "measures",
             "fiscal_year": "fiscal years"}
    return words.get(dim, phrase(dim) + " groups")


def save_json(path: Path, obj) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=1, default=str),
                    encoding="utf-8")
