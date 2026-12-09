"""WP-D21 Step 3.4 check 4: the plain facts on a made-up table.

Other column names, no code edit: two stage columns, one average measure, no
stored gap column, a two-level ladder, a "not recorded" group.
"""
import json
import math

import numpy as np
import pandas as pd
import pytest
import yaml

import describe_view as dv

SETTINGS = """
count_measure: n_claims
main_measures: [n_claims, amount_claimed, stay_days]
ladders:
  - [division, district]
time: year
stages:
  preauth: [Requested, Approved, Rejected]
  claim_status: [Submitted, Paid]
money_chain: [amount_claimed, amount_approved, amount_paid]
kinds:
  n_claims: count
  amount_claimed: money
  amount_approved: money
  amount_paid: money
  stay_days: average
  is_paid: yes_no
min_rows: 30
"""

CLEANING = {
    "families": [],
    "columns": {"specialty": {"kind": 3, "label": "Specialty not recorded"}},
}


def table() -> pd.DataFrame:
    rng = np.random.default_rng(3)
    n = 400
    div = np.where(np.arange(n) < 250, "East", "West")
    dist = np.where(div == "East", np.where(np.arange(n) % 2 == 0, "E1", "E2"),
                    np.where(np.arange(n) % 3 == 0, "W1", "W2"))
    spec = rng.choice(["Cardio", "Ortho", "Specialty not recorded"], n, p=[.5, .3, .2])
    claimed = rng.integers(1000, 5000, n).astype(float)
    approved = np.where(rng.random(n) < .8, claimed * .9, np.nan)
    paid = np.where(np.isnan(approved), 0.0, approved * .95)
    return pd.DataFrame({
        "division": div, "district": dist, "specialty": spec,
        "year": rng.choice(["2021", "2022", "2023"], n),
        "preauth": rng.choice(["Requested", "Approved", "Rejected"], n),
        "claim_status": rng.choice(["Submitted", "Paid"], n),
        "n_claims": 1.0, "amount_claimed": claimed, "amount_approved": approved,
        "amount_paid": paid, "stay_days": rng.integers(1, 9, n).astype(float),
        "is_paid": (paid > 0).astype(float),
    })


@pytest.fixture(scope="module")
def built():
    cfg = dv.config_from_settings(yaml.safe_load(SETTINGS),
                                  ["division", "district", "specialty", "year"], CLEANING)
    df = table()
    return df, dv.Describer(df, cfg).build()


def facts(doc, col, val, ftype=None):
    s = [s for s in doc["sheets"] if s["name"]["column"] == col and s["name"]["value"] == val][0]
    return [f for f in s["facts"] if ftype is None or f["type"] == ftype]


def test_every_name_and_the_whole_have_a_sheet(built):
    df, doc = built
    assert doc["names"] == 1 + 2 + 4 + 3 + 3
    assert doc["sheets"][0]["name"]["value"] == dv.WHOLE


def test_average_never_gets_a_share(built):
    _, doc = built
    for s in doc["sheets"]:
        for f in s["facts"]:
            if f["type"] == "share":
                assert f["measure"] != "stay_days"
            if f["type"] == "mismatch":
                assert all(d["measure"] != "stay_days" for d in f["figures"]["furthest"])
            if f["type"] == "make_up" and f["measure"] == "stay_days":
                assert "rest" not in f["figures"]
                assert all("share" not in d for d in f["figures"]["top"])


def test_size_share_and_siblings(built):
    df, doc = built
    e1 = df[df.district == "E1"]
    size = facts(doc, "district", "E1", "size")[0]["figures"]
    assert size["rows"] == len(e1)
    assert size["totals"]["stay_days"] == pytest.approx(e1.stay_days.mean(), abs=1e-6)
    sh = [f for f in facts(doc, "district", "E1", "share") if f["measure"] == "n_claims"][0]
    assert sh["figures"]["parent"] == "division = East"
    assert sh["figures"]["share"] == pytest.approx(len(e1) / (df.division == "East").sum(), abs=1e-6)
    assert sh["figures"]["siblings"] == 2
    # a share says what it is out of
    ap = [f for f in facts(doc, "district", "E1", "share") if f["measure"] == "amount_approved"][0]
    assert ap["base"]["parent_rows_with_figure"] == int(df[df.division == "East"].amount_approved.notna().sum())


def test_two_stage_columns_in_declared_order_with_zeros(built):
    _, doc = built
    st = facts(doc, "division", "West", "stages")
    assert sorted(f["split"] for f in st) == ["claim_status", "preauth"]
    pre = [f for f in st if f["split"] == "preauth"][0]["figures"]["stages"]
    assert list(pre) == ["Requested", "Approved", "Rejected"]


def test_gaps_from_the_chain_with_direction(built):
    df, doc = built
    g = [f for f in facts(doc, None, dv.WHOLE, "gap")]
    assert {f["measure"] for f in g} == {"amount_paid - amount_claimed", "amount_paid - amount_approved"}
    pc = [f for f in g if f["measure"] == "amount_paid - amount_claimed"][0]
    want = (df.amount_paid - df.amount_claimed).sum()
    assert pc["figures"]["direction"] == "below"
    assert pc["figures"]["size"] == pytest.approx(abs(want), abs=0.01)
    assert "stored_column" not in pc["figures"]
    # earlier link blank -> row not used
    pa = [f for f in g if f["measure"] == "amount_paid - amount_approved"][0]
    assert pa["base"]["rows_used"] == int(df.amount_approved.notna().sum())


def test_members_one_level_down_and_blanks(built):
    _, doc = built
    mem = facts(doc, "division", "East", "members")
    assert {f["split"] for f in mem} == {"district"}
    bl = facts(doc, "division", "East", "blanks")
    assert len(bl) == 1 and bl[0]["figures"]["label"] == "Specialty not recorded"


def test_parts_add_up(built):
    _, doc = built
    n = 0
    for s in doc["sheets"]:
        for f in s["facts"]:
            if f["type"] == "make_up" and "rest" in f["figures"]:
                fg = f["figures"]
                parts = (sum(d["value"] for d in fg["top"])
                         + (fg["smallest"]["value"] if fg["smallest"] else 0)
                         + sum(d["value"] for d in fg["not_recorded"]) + fg["rest"])
                assert math.isclose(parts, fg["total"], abs_tol=0.01)
                n += 1
    assert n > 0


def test_small_names_skip_facts_3_4_9(built):
    df, doc = built
    small = df.district.value_counts().idxmin()
    assert (df.district == small).sum() < 100
    cfg = dv.config_from_settings(dict(yaml.safe_load(SETTINGS), min_rows=1000),
                                  ["division", "district"], CLEANING)
    d2 = dv.Describer(df, cfg, tag=False).build()
    for s in d2["sheets"]:
        assert not [f for f in s["facts"] if f["type"] in ("make_up", "members", "mismatch")]


def test_same_bytes_twice():
    cfg = dv.config_from_settings(yaml.safe_load(SETTINGS),
                                  ["division", "district", "specialty", "year"], CLEANING)
    a = dv.dumps(dv.Describer(table(), cfg).build())
    b = dv.dumps(dv.Describer(table(), cfg).build())
    assert a == b
    json.loads(a)


def test_unknown_setting_refused():
    with pytest.raises(ValueError):
        dv.config_from_settings(dict(yaml.safe_load(SETTINGS), stage_order=[]), ["division"], None)
