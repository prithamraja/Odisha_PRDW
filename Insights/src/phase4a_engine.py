# =============================================================================
# Phase 4a: All Pattern Types on View 1
# =============================================================================
# Extends Phase 2 with 10 new pattern type evaluators (11 total).
# The engine architecture, caching, HDP construction, scoring, and
# orchestrator are unchanged from phase2_engine.py — only the pattern
# evaluator registry, detect_pattern, and run_engine loop are updated.
#
# New pattern types added:
#   Categorical: OUTSTANDING_LAST, TOP_TWO, LAST_TWO, EVENNESS, ATTRIBUTION
#   Temporal:    TREND, OUTLIER, SEASONALITY, CHANGE_POINT, UNIMODALITY
#
# Outputs:
#   metainsights/view1_all_patterns_candidates.json
#   reports/engine_diagnostics_all_patterns.txt
#
# Run from project root:
#   python src/phase4a_engine.py
# =============================================================================

import os
import sys
import math
import json
import time
import heapq
from typing import Optional

import warnings
import numpy as np
import pandas as pd
from scipy import stats

# Suppress benign scipy/numpy warnings from constant or near-constant time series
warnings.filterwarnings("ignore", category=stats.ConstantInputWarning)
warnings.filterwarnings("ignore", message=".*catastrophic cancellation.*")
warnings.filterwarnings("ignore", message=".*invalid value encountered in divide.*")

# ---------------------------------------------------------------------------
# Import all unchanged infrastructure from Phase 2
# ---------------------------------------------------------------------------
# Add src/ to path so the import works regardless of working directory
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from phase2_engine import (
    # Config & data structures
    MeasureConfig, ViewConfig, VIEW1_CONFIG,
    # WP-D11: view4's config is authored in phase2_engine, next to the scale
    # switch and _PROFILE_DIMS that it reads. It is re-exported HERE because
    # this module is the one every downstream registry imports its configs from
    # -- and because phase5c_gamma_reports.discover_views() enumerates the
    # reportable views by scanning THIS module for VIEW<n>_CONFIG. An import is
    # what makes view4 visible to that scan; without it the view would mine and
    # rank and then silently vanish from the gamma editions.
    VIEW4_CONFIG,
    # The seven derived GP profile dimensions, written down once (§12.3) and
    # shared by all four configs, so that a band means the same thing on every
    # view.
    _PROFILE_DIMS,
    # The one scale switch, defined next to VIEW1_CONFIG and imported here so
    # all three views read the same flag (D15 / mapping doc §6)
    DISCOVER_SCALE, _STATEWIDE,
    Subspace, DataScope, Highlight, BasicDataPattern,
    # Data scope utilities
    apply_subspace, generate_subspaces, generate_data_scopes,
    # Impact & priority queue
    ImpactCalculator, build_priority_queue,
    # Query infrastructure
    query_data_scope, QueryCache, PatternCache,
    # Phase 2 evaluator (kept in registry) and the threshold-aware dispatcher
    evaluate_outstanding_1, call_evaluator,
    # HDP construction
    extend_subspace, extend_measure, extend_breakdown,
    _member_label, MetaInsightCandidate, evaluate_hdp,
    # Scoring
    compute_conciseness, compute_impact, score_candidate,
    # Output helper (save_candidates unchanged)
    save_candidates,
    # WP-D2c: determinism (canonical ordering + content hash), the bounded
    # candidate store, and the one prefilter constant the store is bound at
    canonical_sort, candidates_content_hash, TopKStore, RANKING_PREFILTER_CAP,
    # WP-D2c A7: the non-zero-support guard behind the data-quality routing
    temporal_support, temporal_support_ok,
    # WP-D2c A3: the signed money measures the EVENNESS reframing keys on
    SIGNED_MONEY_MEASURES,
    # WP-D21: the switchable views folder (DISCOVER_VIEWS_DIR)
    VIEWS_DIR,
)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


# =============================================================================
# ADDITIONAL VIEW CONFIGS (Views 2, 3)
# =============================================================================
# Domain: Odisha Panchayati Raj & Drinking Water. Built by
# domain_pack_prdw/views/.
#
# THERE ARE FOUR VIEWS AS OF WP-D11, and the fourth arrived exactly the way the
# paragraph that used to stand here said it would. That paragraph read: "Three
# views ship in v1 and there is no view 4-9 -- mapping doc §4.4 rules out an
# equity or journey view on this drop ... If statewide NSAP or beneficiary
# tables arrive, a fourth view is a pack addition, not a redesign." §4.4's
# conclusion still holds on its own terms: there is still no beneficiary-grain
# data, activity_nsap still has zero rows, and no journey view is supportable.
# What arrived instead was `Data/gp_profile.csv` -- GP-grain attributes -- and
# Amendment B §12 makes a GP-COMPOSITION equity lens supportable where a
# beneficiary-grain one is not. It was a pack addition and not a redesign: one
# new source, one new view SQL, seven derived dimensions, and this config block.
#
# VIEW4_CONFIG itself is authored in phase2_engine (next to _PROFILE_DIMS and
# the scale switch it reads) and re-exported above.
#
# The scale switch is imported from phase2_engine, next to VIEW1_CONFIG, so all
# four views read one flag. See the comment there.

# view2 is the only view with a temporal axis, and that is the point of §5. The
# activity tables carry a reporting artifact at FY 2023-24 (costless activities
# begin being recorded, so activity counts jump ~8x); the cashbook does not —
# payments run 156/138/92/93/96/111 million rupees across the same six years.
# So ALL temporal mining happens here, on cash and sanction measures, over the
# full 72-month window.
#
# `fiscal_year` is deliberately in BOTH lists: as a categorical dimension it
# filters ("within 2024-2025, how do the months behave"), and as a temporal
# dimension it is a six-point series the trend and change-point evaluators can
# read. The engine offers it as a breakdown from both lists, so a handful of
# data scopes are enumerated twice per subspace; the pattern cache serves the
# repeat and the HDP dedup set drops the duplicate candidate, so the cost is
# enumeration time on a 1,440-row view and nothing else.
_VIEW2_GEO_DIMS = ["district_name", "block_name"] if _STATEWIDE else [
    "gp_name", "block_name", "district_name",
]

VIEW2_CONFIG = ViewConfig(
    name="Geo-Month Cash Cube",
    parquet_path=os.path.join(VIEWS_DIR, "view2_geo_month_cube.parquet"),

    dimensions=_VIEW2_GEO_DIMS + [
        "fiscal_year",   # 6 values — categorical here, temporal below
    ] + _PROFILE_DIMS,   # WP-D11: +6 sample / +7 statewide (§12.3)

    temporal_dimensions=[
        "month",         # 72 values — '2020-04' .. '2026-03', the full cashbook window
        "quarter",       # 24 values — '2020-Q2' .. '2026-Q1', calendar quarters
        "fiscal_year",   # 6 values  — April-March, derived from the calendar month
    ],

    # All SUM. The cube is zero-filled on a full GP x month cross join, so a
    # month with no transactions is a real zero rather than a missing row —
    # 259 of the 1,440 cells exist only because of that fill, and they are
    # exactly the silent months a finding should be able to see.
    # WP-D2c A4 adds the two intensity measures at the end. Calibration session
    # 1, ruling 4: four of view2's fifteen findings were place rankings that
    # rank places by how many Gram Panchayats they contain -- Ganjam leads on
    # everything because Ganjam holds 4 of the sample's 20 GPs. The operator's
    # instruction was "let's think about a denominator", and the view's own
    # grain IS the denominator: one row per GP per month, so the MEAN of the
    # same rupee column over the same rows is rupees per GP-month, which is
    # size-free by construction.
    #
    # They are ALIASES, not new columns (`column=`): the pack's view SQL is
    # untouched and no number is recomputed anywhere -- payment_amount_mean is
    # payment_amount, averaged instead of totalled. AP's benefit_amount_mean is
    # the precedent. The size-total findings stay minable; the report prefers
    # the intensity phrasing (phase5b, rule 2c).
    measures=[
        MeasureConfig("payment_amount",              "sum"),  # CASHBOOK rupees out
        MeasureConfig("receipt_amount",              "sum"),  # CASHBOOK rupees in
        MeasureConfig("payment_count",               "sum"),  # vouchers out
        MeasureConfig("receipt_count",               "sum"),  # vouchers in
        MeasureConfig("activity_linked_expenditure", "sum"),  # SPENT rupees tied to activities
        MeasureConfig("sanctions_count",             "sum"),  # sanctions, by sanction month
        MeasureConfig("sanctioned_amount",           "sum"),  # SANCTIONED rupees, by month
        MeasureConfig("payment_amount_mean", "avg", column="payment_amount"),
        MeasureConfig("receipt_amount_mean", "avg", column="receipt_amount"),
    ],

    impact_measures=[
        "payment_amount",  # financial exposure
        "payment_count",   # volume signal
    ],

    # Depth 1 at both scales (§6). The cube has only geography and fiscal year
    # to filter on, and a depth-2 subspace over two geography levels is either
    # redundant (a GP determines its block and district) or too thin to clear
    # the impact prune.
    max_subspace_depth=1,
    tau=0.5,
    min_impact=0.01,
    min_hdp_size=3,
    # 0.67 default — see VIEW1_CONFIG. Every measure here is volumetric.
)

# view3 is the institutional comparison table: one row per GP per fiscal year,
# all 20 GPs x all 6 years, INCLUDING the GP-years with nothing recorded. The
# zeros are the point — Chikilli carries 640 activities and zero administrative
# approvals across all six of its rows, and an inner join would have deleted
# the most interesting row in the table.
#
# fiscal_year is temporal-only here, not a filter: with 120 rows a depth-2
# subspace that pinned a year as well as a geography would leave the engine
# nothing to break down.
_VIEW3_GEO_DIMS = ["district_name", "block_name"] if _STATEWIDE else [
    "gp_name", "block_name", "district_name",
]

VIEW3_CONFIG = ViewConfig(
    name="GP Performance",
    parquet_path=os.path.join(VIEWS_DIR, "view3_gp_performance.parquet"),

    dimensions=_VIEW3_GEO_DIMS + _PROFILE_DIMS,  # WP-D11: +6 sample / +7 statewide

    temporal_dimensions=[
        "fiscal_year",   # 6 values — 2020-2021 .. 2025-2026
    ],

    # All SUM, at GP-year grain. n_tech_approvals totals 2,095 rather than the
    # 2,134 technical-approval records: 39 sit on activities with no
    # administrative approval and `v_approval` hangs the technical approval off
    # the administrative one. Carried unchanged so Ask and Discover report the
    # same number (WP-D1 §4).
    measures=[
        MeasureConfig("n_plans",               "sum"),  # GPDP plans (Main + Supplementary)
        MeasureConfig("n_activities",          "sum"),  # activities planned
        MeasureConfig("n_costed",              "sum"),
        MeasureConfig("n_costless",            "sum"),
        MeasureConfig("planned_cost",          "sum"),  # PLANNED rupees
        MeasureConfig("sanctioned_total",      "sum"),  # SANCTIONED rupees
        MeasureConfig("expenditure_total",     "sum"),  # SPENT rupees
        MeasureConfig("overspend_vs_plan",     "sum"),  # SIGNED: spent minus planned
        MeasureConfig("overspend_vs_sanction", "sum"),  # SIGNED: spent minus sanctioned
        MeasureConfig("payment_amount",        "sum"),  # CASHBOOK rupees out
        MeasureConfig("receipt_amount",        "sum"),  # CASHBOOK rupees in
        MeasureConfig("n_admin_approvals",     "sum"),  # sanction records
        MeasureConfig("n_tech_approvals",      "sum"),  # sanction records — 2,095, see above
        MeasureConfig("n_completed",           "sum"),  # 17 sample-wide — near-degenerate
        MeasureConfig("n_ongoing",             "sum"),
        MeasureConfig("n_abandoned",           "sum"),
        MeasureConfig("n_with_evidence",       "sum"),
        MeasureConfig("evidence_uploads",      "sum"),  # geotagged photo uploads

        # WP-D11b (D61 ruling 4): AVERAGED TWINS, the WP-D2c A4 intensity
        # mechanism at this view's grain. WP-D11's top-15 here was band
        # membership: "Mixed leads" on measure after measure because 15 of the
        # 20 Gram Panchayats are Mixed, so a band's TOTAL is mostly its
        # headcount. The view's own row is one Gram Panchayat per fiscal year,
        # so the MEAN of the same column over a group is the typical Gram
        # Panchayat-year -- a band of 15 and a band of 2 are compared by their
        # typical member. Aliases (`column=`), not new columns: the pack and the
        # view SQL are untouched and no number is recomputed. The totals stay
        # minable; the report pairs each with its twin (phase5b, rule 2c).
        MeasureConfig("n_activities_mean",          "avg", column="n_activities"),
        MeasureConfig("planned_cost_mean",          "avg", column="planned_cost"),
        MeasureConfig("sanctioned_total_mean",      "avg", column="sanctioned_total"),
        MeasureConfig("expenditure_total_mean",     "avg", column="expenditure_total"),
        MeasureConfig("overspend_vs_plan_mean",     "avg", column="overspend_vs_plan"),
        MeasureConfig("overspend_vs_sanction_mean", "avg", column="overspend_vs_sanction"),
        MeasureConfig("n_admin_approvals_mean",     "avg", column="n_admin_approvals"),
        MeasureConfig("evidence_uploads_mean",      "avg", column="evidence_uploads"),
        MeasureConfig("payment_amount_mean",        "avg", column="payment_amount"),
        MeasureConfig("receipt_amount_mean",        "avg", column="receipt_amount"),
    ],

    impact_measures=[
        "n_activities",       # volume signal
        "expenditure_total",  # financial exposure (SPENT basis, complete here)
    ],

    # Depth 1 at sample scale on 120 rows; depth 2 statewide (§6), where ~41k
    # rows across 30 districts and 314 blocks make a two-filter subspace both
    # populated enough to clear the impact prune and specific enough to matter.
    max_subspace_depth=2 if _STATEWIDE else 1,
    tau=0.5,
    min_impact=0.01,
    min_hdp_size=3,
    # 0.67 default — see VIEW1_CONFIG. Every measure here is volumetric.
)


# =============================================================================
# NEW PATTERN EVALUATORS
# =============================================================================
# All evaluators share the same interface:
#   evaluate_<type>(distribution: pd.Series) -> Optional[Highlight]
#
# distribution: Series indexed by breakdown values, values are aggregated measures.
# Returns Highlight if pattern detected, else None.
# =============================================================================

# -----------------------------------------------------------------------------
# Categorical pattern types (non-temporal breakdowns only)
# -----------------------------------------------------------------------------

def evaluate_outstanding_last(
    distribution: pd.Series, extremum_ratio: float = 0.67
) -> Optional[Highlight]:
    """
    Outstanding Last: one breakdown value is significantly lower than the rest.

    Criteria:
      1. z-score of the minimum relative to the rest <= -2.0
      2. Minimum is at most extremum_ratio x the second-lowest value
         (0.67 by default; the view config may loosen it — see ViewConfig)

    Highlight: (breakdown_value_with_lowest_aggregate,)
    """
    dist = distribution.dropna()
    if len(dist) < 3 or dist.sum() == 0:
        return None

    min_val   = dist.min()
    min_label = dist.idxmin()
    rest      = dist.drop(min_label)
    rest_mean = rest.mean()
    rest_std  = rest.std()

    if rest_std > 0:
        if (min_val - rest_mean) / rest_std > -2.0:
            return None
    else:
        if min_val >= rest_mean:
            return None

    second_min = rest.min()
    if second_min > 0 and min_val / second_min > extremum_ratio:
        return None

    return Highlight(values=(min_label,))


evaluate_outstanding_last.uses_extremum_ratio = True


def evaluate_top_two(distribution: pd.Series) -> Optional[Highlight]:
    """
    Top-Two: two breakdown values are significantly higher than the rest.

    Criteria:
      1. Both top-2 values exceed mean + 1.5*std of the remaining values
      2. 2nd-highest is at least 1.3x the 3rd-highest

    Highlight: (top1_label, top2_label) — sorted alphabetically so that
    (GS, OBG) always hashes identically regardless of order.
    """
    dist = distribution.dropna()
    if len(dist) < 4 or dist.sum() == 0:
        return None

    sorted_dist = dist.sort_values(ascending=False)
    top1_label, top2_label = sorted_dist.index[0], sorted_dist.index[1]
    top1_val,   top2_val   = sorted_dist.iloc[0],  sorted_dist.iloc[1]

    rest      = dist.drop([top1_label, top2_label])
    rest_mean = rest.mean()
    rest_std  = rest.std()

    if rest_std > 0:
        if (top1_val - rest_mean) / rest_std < 1.5:
            return None
        if (top2_val - rest_mean) / rest_std < 1.5:
            return None
    else:
        if top2_val <= rest_mean:
            return None

    third_val = sorted_dist.iloc[2]
    if third_val > 0 and top2_val / third_val < 1.3:
        return None

    return Highlight(values=tuple(sorted([str(top1_label), str(top2_label)])))


def evaluate_last_two(distribution: pd.Series) -> Optional[Highlight]:
    """
    Last-Two: two breakdown values are significantly lower than the rest.

    Criteria:
      1. Both bottom-2 values are below mean - 1.5*std of the remaining values
      2. 2nd-lowest is at most 0.77x (1/1.3) the 3rd-lowest

    Highlight: (bot1_label, bot2_label) — sorted alphabetically.
    """
    dist = distribution.dropna()
    if len(dist) < 4 or dist.sum() == 0:
        return None

    sorted_dist = dist.sort_values(ascending=True)
    bot1_label, bot2_label = sorted_dist.index[0], sorted_dist.index[1]
    bot1_val,   bot2_val   = sorted_dist.iloc[0],  sorted_dist.iloc[1]

    rest      = dist.drop([bot1_label, bot2_label])
    rest_mean = rest.mean()
    rest_std  = rest.std()

    if rest_std > 0:
        if (bot1_val - rest_mean) / rest_std > -1.5:
            return None
        if (bot2_val - rest_mean) / rest_std > -1.5:
            return None
    else:
        if bot2_val >= rest_mean:
            return None

    third_val = sorted_dist.iloc[2]
    if third_val > 0 and bot2_val / third_val > 0.77:
        return None

    return Highlight(values=tuple(sorted([str(bot1_label), str(bot2_label)])))


def evaluate_evenness(distribution: pd.Series) -> Optional[Highlight]:
    """
    Evenness: all breakdown values are distributed approximately equally.

    Criteria:
      1. Coefficient of variation (std/mean) < 0.15
      2. No single value accounts for more than 2/n of the total
         (where n = number of breakdown values)

    Highlight: ("EVEN",) — constant, since the pattern is the absence of variation.
    """
    dist = distribution.dropna()
    if len(dist) < 3:
        return None

    mean = dist.mean()
    if mean == 0:
        return None

    if dist.std() / mean >= 0.15:
        return None

    n = len(dist)
    if dist.max() / dist.sum() > 2.0 / n:
        return None

    return Highlight(values=("EVEN",))


def evaluate_attribution(distribution: pd.Series) -> Optional[Highlight]:
    """
    Attribution: one breakdown value dominates — accounts for the majority.

    Criteria:
      1. Top value accounts for > 50% of the total
      2. Top value is at least 2x the second-highest

    Highlight: (dominant_breakdown_value,)

    Note: similar to OUTSTANDING_1 but distinguished by the > 50% share criterion
    (OUTSTANDING_1 is z-score based; ATTRIBUTION is share-of-total based).
    """
    dist = distribution.dropna()
    if len(dist) < 3 or dist.sum() == 0:
        return None

    total     = dist.sum()
    max_val   = dist.max()
    max_label = dist.idxmax()

    if max_val / total <= 0.5:
        return None

    second_max = dist.drop(max_label).max()
    if second_max > 0 and max_val / second_max < 2.0:
        return None

    return Highlight(values=(max_label,))


# -----------------------------------------------------------------------------
# Temporal pattern types (temporal breakdowns only)
# -----------------------------------------------------------------------------

def evaluate_trend(distribution: pd.Series) -> Optional[Highlight]:
    """
    Trend: significant monotonic upward or downward trend in the time series.

    Method: Spearman rank correlation against the integer time index.
    Criteria:
      1. |rho| > 0.5
      2. p-value < 0.05

    Note: distribution.sort_index() is called inside query_data_scope so
    temporal order is preserved when the index is a string like "2023-04".

    Highlight: ("INCREASING",) or ("DECREASING",)
    """
    dist = distribution.dropna()
    if len(dist) < 4:
        return None

    values = dist.values.astype(float)
    x      = np.arange(len(values))
    rho, p = stats.spearmanr(x, values)

    # A constant series -- most often an all-zero one -- has no rank
    # correlation at all, and scipy says so with NaN. NaN fails BOTH rejection
    # tests below, because every comparison against NaN is False, so the
    # evaluator was returning DECREASING (rho > 0 is also False) for series
    # that never moved. That is how 17 of view3's 20 Gram Panchayats came to
    # have a "declining completion trend" on a column with 17 events in it
    # (WP-D2c A7). The support guard displaces those candidates; this stops the
    # evaluator asserting a direction it did not measure.
    if np.isnan(rho) or np.isnan(p):
        return None

    if p >= 0.05 or abs(rho) < 0.5:
        return None

    return Highlight(values=("INCREASING" if rho > 0 else "DECREASING",))


def evaluate_outlier(distribution: pd.Series) -> Optional[Highlight]:
    """
    Outlier: one or more time points are statistical outliers (3-sigma rule).

    Criteria:
      1. At least 5 time points
      2. |value - mean| > 3 * std for the outlier(s)
      3. At most 20% of points are outliers (otherwise it's structural, not anomalous)

    Highlight: tuple of ((label, direction), ...) sorted by label for consistency.
    Direction is "ABOVE" or "BELOW".
    """
    dist = distribution.dropna()
    if len(dist) < 5:
        return None

    mean = dist.mean()
    std  = dist.std()
    if std == 0:
        return None

    outliers = []
    for label, value in dist.items():
        z = (value - mean) / std
        if abs(z) > 3.0:
            outliers.append((str(label), "ABOVE" if z > 0 else "BELOW"))

    if not outliers or len(outliers) > 0.2 * len(dist):
        return None

    return Highlight(values=tuple(sorted(outliers)))


def evaluate_seasonality(distribution: pd.Series) -> Optional[Highlight]:
    """
    Seasonality: repeating periodic pattern in the time series.

    Method: autocorrelation at fixed lags (3, 4, 6, 12) corresponding to
    quarterly, tri-annual, semi-annual, and annual cycles for monthly data.

    Criteria:
      1. At least 12 time points
      2. Autocorrelation at any candidate lag > 0.4
      3. Lag must be < n/2 to be statistically meaningful

    Highlight: ("PERIOD_<lag>",) — the strongest seasonal period found.
    """
    dist = distribution.dropna()
    if len(dist) < 12:
        return None

    values = dist.values.astype(float)
    n      = len(values)
    mean   = values.mean()
    std    = values.std()
    if std == 0:
        return None

    normed   = (values - mean) / std
    best_lag = None
    best_acf = 0.0

    for lag in [3, 4, 6, 12]:
        if lag > n // 2:  # allow lag == n//2 (e.g. lag=12 on n=24)
            continue
        acf = np.corrcoef(normed[:n - lag], normed[lag:])[0, 1]
        if np.isnan(acf):
            continue
        if acf > 0.4 and acf > best_acf:
            best_acf = acf
            best_lag = lag

    if best_lag is None:
        return None

    return Highlight(values=(f"PERIOD_{best_lag}",))


def evaluate_change_point(distribution: pd.Series) -> Optional[Highlight]:
    """
    Change Point: significant shift in the mean value at some point.

    Method: exhaustive split search with Welch's t-test at each candidate split.
    Criteria:
      1. At least 6 time points
      2. Both sides of the split have at least 3 points
      3. Best split has p-value < 0.01

    Highlight: (change_point_label,) — the time point where the new regime begins.
    """
    dist = distribution.dropna()
    if len(dist) < 6:
        return None

    values = dist.values.astype(float)
    labels = dist.index.tolist()
    best_p   = 1.0
    best_idx = None

    for split in range(3, len(values) - 2):
        _, p = stats.ttest_ind(values[:split], values[split:], equal_var=False)
        if p < best_p:
            best_p   = p
            best_idx = split

    if best_p >= 0.01 or best_idx is None:
        return None

    return Highlight(values=(str(labels[best_idx]),))


def evaluate_unimodality(distribution: pd.Series) -> Optional[Highlight]:
    """
    Unimodality: time series forms a single peak (inverted-U) or valley (U-shape).

    Method: identify the global extremum, then check that values monotonically
    increase toward it from the left and decrease away on the right (peak),
    or vice versa (valley). 70% tolerance on step direction allows real-world noise.

    Criteria:
      1. At least 5 time points
      2. Extremum is not at the edges (interior only)
      3. >= 70% of left-side steps go in the correct direction
      4. >= 70% of right-side steps go in the correct direction

    Highlight: ("PEAK", extremum_label) or ("VALLEY", extremum_label)
    """
    dist = distribution.dropna()
    if len(dist) < 5:
        return None

    values = dist.values.astype(float)
    labels = dist.index.tolist()
    n      = len(values)

    best_shape = None
    best_label = None
    best_score = 0.0

    for shape, ext_fn, left_dir, right_dir in [
        ("PEAK",   np.argmax, lambda d: d > 0, lambda d: d < 0),
        ("VALLEY", np.argmin, lambda d: d < 0, lambda d: d > 0),
    ]:
        idx = ext_fn(values)
        if not (1 <= idx <= n - 2):
            continue

        left_diffs  = np.diff(values[:idx + 1])
        right_diffs = np.diff(values[idx:])

        left_ok  = (np.sum(left_dir(left_diffs))  / len(left_diffs))  if len(left_diffs)  > 0 else 0
        right_ok = (np.sum(right_dir(right_diffs)) / len(right_diffs)) if len(right_diffs) > 0 else 0

        score = (left_ok + right_ok) / 2
        if left_ok >= 0.7 and right_ok >= 0.7 and score > best_score:
            best_shape = shape
            best_label = str(labels[idx])
            best_score = score

    if best_shape is None:
        return None

    return Highlight(values=(best_shape, best_label))


# =============================================================================
# UPDATED PATTERN REGISTRY
# =============================================================================

PATTERN_EVALUATORS = {
    "OUTSTANDING_1":    evaluate_outstanding_1,     # Phase 2 (unchanged)
    "OUTSTANDING_LAST": evaluate_outstanding_last,
    "TOP_TWO":          evaluate_top_two,
    "LAST_TWO":         evaluate_last_two,
    "EVENNESS":         evaluate_evenness,
    "ATTRIBUTION":      evaluate_attribution,
    "TREND":            evaluate_trend,
    "OUTLIER":          evaluate_outlier,
    "SEASONALITY":      evaluate_seasonality,
    "CHANGE_POINT":     evaluate_change_point,
    "UNIMODALITY":      evaluate_unimodality,
}

# Temporal types: only valid when the breakdown is a temporal dimension
TEMPORAL_ONLY_TYPES = {
    "TREND", "OUTLIER", "SEASONALITY", "CHANGE_POINT", "UNIMODALITY"
}

# Categorical types: only valid when the breakdown is a categorical dimension
CATEGORICAL_ONLY_TYPES = {
    "OUTSTANDING_1", "OUTSTANDING_LAST", "TOP_TWO", "LAST_TWO",
    "EVENNESS", "ATTRIBUTION"
}

# ---------------------------------------------------------------------------
# Patch phase2_engine so evaluate_hdp uses the updated registry and detect_pattern.
# evaluate_hdp in phase2_engine calls its module-local detect_pattern and
# PATTERN_EVALUATORS; without this patch it only knows OUTSTANDING_1.
# ---------------------------------------------------------------------------
import phase2_engine as _p2
_p2.PATTERN_EVALUATORS  = PATTERN_EVALUATORS
_p2.TEMPORAL_ONLY_TYPES = TEMPORAL_ONLY_TYPES


# =============================================================================
# UPDATED DETECT_PATTERN
# =============================================================================

def detect_pattern(
    df: pd.DataFrame,
    data_scope: DataScope,
    pattern_type: str,
    query_cache: QueryCache,
    config: ViewConfig,
) -> BasicDataPattern:
    """
    Detect a specific pattern type in a data scope.

    Returns:
      BasicDataPattern(pattern_type)  if the requested type matches
      BasicDataPattern("OTHER_PATTERN") if a different type matches instead
      BasicDataPattern("NO_PATTERN")   if no type matches

    The OTHER_PATTERN return means an HDP member will be categorised as a
    TYPE_CHANGE exception — more informative than NO_PATTERN.
    """
    is_temporal = data_scope.breakdown in config.temporal_dimensions

    # Eligibility check for the requested type
    if pattern_type in TEMPORAL_ONLY_TYPES and not is_temporal:
        return BasicDataPattern(data_scope, "NO_PATTERN", None)
    if pattern_type in CATEGORICAL_ONLY_TYPES and is_temporal:
        return BasicDataPattern(data_scope, "NO_PATTERN", None)

    # Query (cached)
    distribution = query_cache.get(data_scope)
    if distribution is None:
        distribution = query_data_scope(df, data_scope, config)
        query_cache.put(data_scope, distribution)

    if len(distribution) == 0:
        return BasicDataPattern(data_scope, "NO_PATTERN", None)

    # Try the requested type
    highlight = call_evaluator(PATTERN_EVALUATORS[pattern_type], distribution, config)
    if highlight is not None:
        return BasicDataPattern(data_scope, pattern_type, highlight)

    # Check whether any OTHER eligible type matches (TYPE_CHANGE exception signal)
    for other_type, other_eval in PATTERN_EVALUATORS.items():
        if other_type == pattern_type:
            continue
        if other_type in TEMPORAL_ONLY_TYPES and not is_temporal:
            continue
        if other_type in CATEGORICAL_ONLY_TYPES and is_temporal:
            continue
        if call_evaluator(other_eval, distribution, config) is not None:
            return BasicDataPattern(data_scope, "OTHER_PATTERN", None)

    return BasicDataPattern(data_scope, "NO_PATTERN", None)


# Patch the remaining module-level name so evaluate_hdp picks up our version
_p2.detect_pattern = detect_pattern


# =============================================================================
# UPDATED RUN_ENGINE
# =============================================================================

def run_engine(config: ViewConfig, time_budget_seconds: int = 900) -> tuple:
    """
    Main MetaInsight mining loop with all 11 pattern types.

    Changes from Phase 2:
      - Iterates over all eligible pattern types per data scope
        (categorical types for categorical breakdowns, temporal for temporal)
      - detect_pattern now returns OTHER_PATTERN when a different type matches
      - Diagnostics include per-type candidate count
    """
    print("=" * 70)
    print("PHASE 4a: MetaInsight Engine — All Pattern Types")
    print("=" * 70)
    print(f"Loading {config.parquet_path} ...")
    df = pd.read_parquet(config.parquet_path)
    print(f"  {len(df):,} rows x {len(df.columns)} cols")

    query_cache   = QueryCache()
    pattern_cache = PatternCache()
    impact_calc   = ImpactCalculator(df, config.impact_measures)
    candidates: list = []

    # Partition pattern types by breakdown eligibility
    pattern_types_categorical = [
        pt for pt in PATTERN_EVALUATORS if pt not in TEMPORAL_ONLY_TYPES
    ]
    pattern_types_temporal = [
        pt for pt in PATTERN_EVALUATORS if pt not in CATEGORICAL_ONLY_TYPES
    ]
    print(f"\nPattern types:")
    print(f"  Categorical ({len(pattern_types_categorical)}): {pattern_types_categorical}")
    print(f"  Temporal    ({len(pattern_types_temporal)}):    {pattern_types_temporal}")

    # Subspace enumeration
    print("\nGenerating subspaces ...")
    subspaces = generate_subspaces(config, df)
    d0 = 1
    d1 = sum(1 for s in subspaces if s.depth == 1)
    d2 = sum(1 for s in subspaces if s.depth == 2)
    print(f"  depth-0: {d0}  depth-1: {d1}  depth-2: {d2}  total: {len(subspaces):,}")

    # Priority queue
    print("Building priority queue ...")
    queue = build_priority_queue(subspaces, impact_calc, config.min_impact)
    print(f"  {len(queue):,} subspaces retained after impact pruning (min={config.min_impact})")

    # Mining loop
    start_time        = time.time()
    scopes_evaluated  = 0
    patterns_found    = 0
    hdps_evaluated    = 0
    metainsights_found = 0

    print(f"\nMining (budget: {time_budget_seconds}s) ...")

    while queue and (time.time() - start_time) < time_budget_seconds:
        neg_impact, _, subspace = heapq.heappop(queue)
        data_scopes = generate_data_scopes(subspace, config)

        for ds in data_scopes:
            # Honour time budget inside inner loop (avoids overshoot on large subspaces)
            if (time.time() - start_time) >= time_budget_seconds:
                break

            scopes_evaluated += 1
            is_temporal  = ds.breakdown in config.temporal_dimensions
            active_types = pattern_types_temporal if is_temporal else pattern_types_categorical

            for pattern_type in active_types:
                # Check pattern cache before running evaluator
                cached = pattern_cache.get(ds, pattern_type)
                if cached is not None:
                    pattern = cached
                else:
                    pattern = detect_pattern(df, ds, pattern_type, query_cache, config)
                    pattern_cache.put(ds, pattern_type, pattern)

                if pattern.pattern_type == pattern_type:
                    patterns_found += 1

                    extensions = []
                    extensions.extend(extend_subspace(ds, df, config))
                    extensions.extend(extend_measure(ds, config))
                    extensions.extend(extend_breakdown(ds, config))

                    for ext_strategy, ext_dim, hdp_scopes in extensions:
                        hdps_evaluated += 1
                        # Augmented-query prefetch for subspace-extending HDPs
                        if ext_strategy == "subspace":
                            query_cache.prefetch_subspace_hdp(df, hdp_scopes, ext_dim, config)
                        candidate = evaluate_hdp(
                            hdp_scopes, pattern_type,
                            ext_strategy, ext_dim,
                            df, config, query_cache, pattern_cache,
                        )
                        if candidate is not None:
                            score_candidate(candidate, impact_calc, config)
                            if candidate.score > 0:
                                candidates.append(candidate)
                                metainsights_found += 1

            if scopes_evaluated % 5000 == 0:
                elapsed = time.time() - start_time
                print(f"  {scopes_evaluated:,} scopes | {patterns_found:,} patterns | "
                      f"{metainsights_found:,} MetaInsights | {elapsed:.1f}s elapsed")

    elapsed = time.time() - start_time
    candidates.sort(key=lambda c: c.score, reverse=True)

    print(f"\nMining complete in {elapsed:.1f}s")
    print(f"  Scopes evaluated:      {scopes_evaluated:,}")
    print(f"  Patterns found:        {patterns_found:,}")
    print(f"  HDPs evaluated:        {hdps_evaluated:,}")
    print(f"  MetaInsights found:    {metainsights_found:,}")
    print(f"  Query cache hit rate:  {query_cache.hit_rate:.1%}")
    print(f"  Pattern cache rate:    {pattern_cache.hit_rate:.1%}")
    if candidates:
        print(f"  Top score:             {candidates[0].score:.4f}")

    # Pattern type breakdown
    type_counts: dict = {}
    for c in candidates:
        type_counts[c.pattern_type] = type_counts.get(c.pattern_type, 0) + 1
    print("\n  Candidates by pattern type:")
    for pt, cnt in sorted(type_counts.items(), key=lambda x: -x[1]):
        print(f"    {pt:20s}: {cnt:,}")

    # Verify S*
    tau, r, k = config.tau, 1.0, 3
    tau_r     = tau ** (1.0 / r)
    threshold = (1 - tau) * math.e / tau_r
    s_star    = (
        -tau * math.log2(tau) - r * (1 - tau) * math.log2((1 - tau) / k)
        if k >= threshold else
        -math.log2(tau) + r * (k * tau_r / math.e) * math.log2(math.e / (k * tau_r))
    )
    print(f"\n  S* (tau={tau}, r={r}, k={k}): {s_star:.4f}  (expected ~1.792)")

    diagnostics = {
        "elapsed":          elapsed,
        "scopes_evaluated": scopes_evaluated,
        "patterns_found":   patterns_found,
        "hdps_evaluated":   hdps_evaluated,
        "query_cache":      query_cache,
        "pattern_cache":    pattern_cache,
        "type_counts":      type_counts,
    }
    return candidates, diagnostics


# =============================================================================
# UPDATED SAVE_DIAGNOSTICS (adds pattern type breakdown)
# =============================================================================

def save_diagnostics(candidates: list, diagnostics: dict, output_path: str):
    """Write engine diagnostics report including per-pattern-type counts."""
    qc = diagnostics["query_cache"]
    pc = diagnostics["pattern_cache"]
    tc = diagnostics.get("type_counts", {})

    lines = [
        "=" * 70,
        "METAINSIGHT ENGINE DIAGNOSTICS — ALL PATTERN TYPES",
        "=" * 70,
        f"Time elapsed:     {diagnostics['elapsed']:.1f}s",
        f"Scopes evaluated: {diagnostics['scopes_evaluated']:,}",
        f"Patterns found:   {diagnostics['patterns_found']:,}",
        f"HDPs evaluated:   {diagnostics['hdps_evaluated']:,}",
        f"MetaInsights:     {len(candidates):,}",
        f"Query cache:      {qc.hits:,} hits / {qc.misses:,} misses ({qc.hit_rate:.1%})",
        f"Pattern cache:    {pc.hits:,} hits / {pc.misses:,} misses ({pc.hit_rate:.1%})",
        "",
        "--- Candidates by Pattern Type ---",
    ]
    for pt, cnt in sorted(tc.items(), key=lambda x: -x[1]):
        bar = "#" * (cnt // 200)
        lines.append(f"  {pt:20s}: {cnt:6,}  {bar}")

    zero_types = [pt for pt in PATTERN_EVALUATORS if pt not in tc]
    if zero_types:
        lines.append(f"\n  Zero-candidate types: {zero_types}")

    lines += [
        "",
        "--- Score Distribution ---",
    ]
    if candidates:
        lines += [
            f"  Max:    {candidates[0].score:.4f}",
            f"  Median: {candidates[len(candidates) // 2].score:.4f}",
            f"  Min:    {candidates[-1].score:.4f}",
            f"  Total above 0.1: {sum(1 for c in candidates if c.score >= 0.1):,}",
        ]
    else:
        lines.append("  (no candidates)")

    lines += ["", "--- Top 20 MetaInsights ---"]
    for i, c in enumerate(candidates[:20]):
        lines.append(f"\n  #{i + 1}  score={c.score:.4f}  "
                     f"(conciseness={c.conciseness:.4f}, impact={c.impact:.4f} "
                     f"via {c.impact_measure_used})")
        lines.append(f"    Strategy:    {c.extending_strategy} on '{c.extending_dimension}'")
        lines.append(f"    Pattern:     {c.pattern_type}")
        lines.append(f"    Breakdown:   {c.breakdown}   Measure: {c.measure}")
        lines.append(f"    Base scope:  {c.base_subspace}")
        lines.append(f"    HDP size:    {c.hdp_size}")
        for cs in c.commonness_sets:
            members_str = ", ".join(str(m) for m in cs["members"][:8])
            if len(cs["members"]) > 8:
                members_str += f" ... (+{len(cs['members']) - 8})"
            lines.append(f"    Commonness:  {cs['highlight']}  "
                         f"({cs['count']}/{c.hdp_size} = {cs['proportion']:.0%})")
            lines.append(f"      Members:   {members_str}")
        if c.exceptions:
            lines.append(f"    Exceptions ({len(c.exceptions)}):")
            for exc in c.exceptions[:5]:
                lines.append(f"      - {exc['member_label']}: {exc['category']} "
                             f"(highlight={exc['highlight']})")
            if len(c.exceptions) > 5:
                lines.append(f"      ... and {len(c.exceptions) - 5} more")
        else:
            lines.append("    Exceptions:  none")

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"Diagnostics saved -> {output_path}")


# =============================================================================
# ENTRY POINT
# =============================================================================

if __name__ == "__main__":
    candidates, diagnostics = run_engine(VIEW1_CONFIG, time_budget_seconds=900)

    save_candidates(
        candidates,
        os.path.join(BASE_DIR, "metainsights", "view1_all_patterns_candidates.json"),
    )
    save_diagnostics(
        candidates,
        diagnostics,
        os.path.join(BASE_DIR, "reports", "engine_diagnostics_all_patterns.txt"),
    )
