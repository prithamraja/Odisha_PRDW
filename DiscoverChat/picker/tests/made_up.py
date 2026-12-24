"""WP-D21's made-up claims table, with a settings part for the picker.
Other column names, other words, another money format, two stage columns."""
import numpy as np
import pandas as pd
import yaml

import describe_view as dv
from DiscoverChat.picker import settings
from DiscoverChat.picker.flow import Picker
from DiscoverChat.picker.table import Table

ROLES = """
count_measure: n_claims
main_measures: [n_claims, amount_claimed, stay_days]
ladders:
  - [division, district]
time: year
stages:
  preauth: [Requested, Approved, Rejected]
  claim_status: [Submitted, Paid]
money_chain: [amount_claimed, amount_approved, amount_paid]
kinds: {n_claims: count, amount_claimed: money, amount_approved: money,
        amount_paid: money, stay_days: average, is_paid: yes_no}
min_rows: 30
"""

CLEANING = {"families": [], "columns": {
    "specialty": {"kind": 3, "label": "Specialty not recorded"}}}

PICKER = """
rows: {one: claim, many: claims}
whole: all divisions together
whole_short: all divisions
money: {prefix: "$", steps: [{at: 1000000, word: million, decimals: 2}, {at: 1000, word: thousand, decimals: 1}]}
kinds:
  division: {one: division, many: divisions, say: "{v} division"}
  district: {one: zone, many: zones}
  specialty: {one: specialty, many: specialties}
  year: {one: year, many: years}
  preauth: {one: pre-approval step, many: pre-approval steps}
  claim_status: {one: claim step, many: claim steps}
aliases:
  - {column: specialty, value: Cardio, words: [heart care]}
measure_words: {amount_claimed: claimed money, amount_approved: approved money,
                amount_paid: paid money, stay_days: average stay in days}
subjects:
  - {key: count, name: Number of claims, kind: count}
  - {key: claimed, name: Claimed money, kind: amount, measures: [amount_claimed]}
  - {key: unpaid, name: Unpaid money, kind: gap, measures: [amount_claimed], to: amount_paid,
     noun: the unpaid money, direction: {below: not paid, above: paid on top},
     rate_say: "{p} of claims money is paid", rate_name: share paid}
  - {key: approved, name: Approved money, kind: link, measures: [amount_approved], to: amount_paid,
     out_of: amount_claimed}
  - {key: step, name: Step, kind: stages, column: claim_status}
  - {key: missing, name: Missing records, kind: blanks}
  - {key: paid, name: Claims paid, kind: yes_no, measures: [is_paid]}
  - {key: stay, name: Length of stay, kind: amount, measures: [stay_days]}
small_line: [count, step, claimed]
"""


def frame(n=400) -> pd.DataFrame:
    rng = np.random.default_rng(3)
    div = np.where(np.arange(n) < 250, "East", "West")
    dist = np.where(div == "East", np.where(np.arange(n) % 2 == 0, "E1", "E2"),
                    np.where(np.arange(n) % 3 == 0, "W1", "W2"))
    claimed = rng.integers(1000, 5000, n).astype(float)
    approved = np.where(rng.random(n) < .8, claimed * .9, np.nan)
    paid = np.where(np.isnan(approved), 0.0, approved * .95)
    return pd.DataFrame({
        "division": div, "district": dist,
        "specialty": rng.choice(["Cardio", "Ortho", "Specialty not recorded"], n, p=[.5, .3, .2]),
        "year": rng.choice(["2021", "2022", "2023"], n),
        "preauth": rng.choice(["Requested", "Approved", "Rejected"], n),
        "claim_status": rng.choice(["Submitted", "Paid"], n),
        "n_claims": 1.0, "amount_claimed": claimed, "amount_approved": approved,
        "amount_paid": paid, "stay_days": rng.integers(1, 9, n).astype(float),
        "is_paid": (paid > 0).astype(float)})


TOPICS = """
- {key: money, name: Unpaid and paid, facts: [unpaid, approved, {paid: is_paid}]}
- {key: steps, name: Where claims are, facts: [step, count]}
- {key: overall, name: Overall, general: true, facts: [count, claimed, unpaid]}
"""


def with_topics() -> dict:
    """The same settings with a ``topics`` part of their own."""
    return dict(yaml.safe_load(PICKER), topics=yaml.safe_load(TOPICS))


def picker(df=None, conf=None, figures=False) -> Picker:
    """``figures``: insight lines with their counts and amounts, for the judge and
    the writer, where ``conf`` does not say. Off here, so that a test of which
    lines are fetched reads as short sentences."""
    roles = dv.config_from_settings(
        yaml.safe_load(ROLES), ["division", "district", "specialty", "year"], CLEANING)
    conf = dict(conf or yaml.safe_load(PICKER))
    conf = {"writer_figures": figures, "judge_figures": figures, **conf}
    conf.setdefault("judge", dict(step="pick"))              # the older way, unless a test asks
    st = settings.build(conf, roles, "claims.parquet", "claims")
    return Picker(Table(frame() if df is None else df, st.roles, st.groupings), st, None)
