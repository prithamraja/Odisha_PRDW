"""The cleaned table, held as numbers so that a split takes milliseconds.

A group whose cells are all blank has no figure (None), never 0. A gap is a
made measure, ``(earlier, later)``: earlier minus later on the rows that have
both. Averages are means and never get a share.
"""
from __future__ import annotations

import numpy as np
import pandas as pd


class Table:
    def __init__(self, df: pd.DataFrame, roles, groupings):
        self.df = df
        self.n = len(df)
        self.roles = roles
        self.codes, self.values, self.pos = {}, {}, {}
        for c in groupings:
            s = df[c].astype(object).where(df[c].notna(), None)
            vals = sorted({str(v) for v in s if v is not None})
            pos = {v: i for i, v in enumerate(vals)}
            self.values[c] = vals
            self.pos[c] = pos
            self.codes[c] = np.array([pos[str(v)] if v is not None else -1 for v in s])
        self._m = {}
        self.count = roles.count_measure

    # -- measures -----------------------------------------------------------
    def arr(self, m) -> np.ndarray:
        if m not in self._m:
            if isinstance(m, tuple):
                self._m[m] = self.arr(m[0]) - self.arr(m[1])   # blank if either is
            else:
                self._m[m] = self.df[m].to_numpy(dtype=float)
        return self._m[m]

    def is_average(self, m) -> bool:
        return not isinstance(m, tuple) and self.roles.kinds.get(m) == "average"

    # -- slices -------------------------------------------------------------
    def all(self) -> np.ndarray:
        return np.ones(self.n, bool)

    def where(self, filters) -> np.ndarray:
        """filters: [(column, value or list of values)]"""
        m = np.ones(self.n, bool)
        for c, v in filters:
            vs = v if isinstance(v, (list, tuple)) else [v]
            m &= np.isin(self.codes[c], [self.pos[c].get(str(x), -9) for x in vs])
        return m

    def total(self, mask, m):
        a = self.arr(m)[mask]
        a = a[~np.isnan(a)]
        if a.size == 0:
            return None
        return float(a.mean() if self.is_average(m) else a.sum())

    def rows_with(self, mask, m) -> int:
        return int((~np.isnan(self.arr(m)[mask])).sum())

    def split(self, mask, col, m) -> dict:
        """value -> (amount or None, rows, rows with a figure), present only."""
        c = self.codes[col][mask]
        a = self.arr(m)[mask]
        ok = c >= 0
        c, a = c[ok], a[ok]
        k = len(self.values[col])
        fig = ~np.isnan(a)
        rows = np.bincount(c, minlength=k)
        nfig = np.bincount(c[fig], minlength=k)
        tot = np.bincount(c[fig], weights=a[fig], minlength=k)
        if self.is_average(m):
            with np.errstate(invalid="ignore", divide="ignore"):
                tot = tot / nfig
        return {self.values[col][i]: ((float(tot[i]) if nfig[i] else None),
                                      int(rows[i]), int(nfig[i]))
                for i in range(k) if rows[i]}

    def member(self, col, v) -> np.ndarray:
        return self.codes[col] == self.pos[col].get(str(v), -9)


def near_same(a: np.ndarray, b: np.ndarray, at_least: float) -> bool:
    big = max(int(a.sum()), int(b.sum()))
    return big > 0 and int((a & b).sum()) / big >= at_least
