"""WP-D21 Step 1.7: the before-mining step on a made-up table.

Other column names, its own rules, no code edit. The table has one typo, one
junk value, one wrong-column value, one column of each blank kind, and a
two-level place ladder where two codes share a name.
"""
import numpy as np
import pandas as pd
import pytest
import yaml

import clean_view as cv

RULES_YAML = r"""
suggest: {rare_max_rows: 3, rare_max_share: 0.01, alike_min: 0.75, junk_max_rows: 3, junk_max_length: 2}
code_pattern: '^K\d+$'
nothing_recorded_patterns: ['^unknown$', '^n/?a$', '^\s*$']
views:
  shop:
    places:
      - {level: region, code: region_id, name: region}
      - {level: town,   code: town_id,   name: town}
    families:
      - name: refund record
        columns: [refund_desk, refund_reason]
        label: No refund filed
        measures_only_with_record: [refund_paid]
    columns:
      approver:      {kind: 3, label: Approver not recorded}
      category:      {kind: 3, blank_as: [Unknown], label: Category not recorded}
      discount:      {kind: 1, fill: 0}
      course_hours:  {kind: 2}
      refund_paid:   {kind: 2}
"""

NAME_MAP_YAML = """
shop:
  approver:
    - {raw: Mangaer,     clean: Manager, validated_by: tester, validated_on: 2026-12-09}
    - {raw: "7",         clean: null,    validated_by: tester, validated_on: 2026-12-09}
    - {raw: Springfield, clean: null,    validated_by: tester, validated_on: 2026-12-09}
    - {raw: Clerkk,      clean: Clerk}
"""


def made_up_table() -> pd.DataFrame:
    rng = np.random.default_rng(7)
    n = 200
    region_id = np.where(np.arange(n) < 100, "R1", "R2")
    # two towns named Springfield, one in each region; a third town in R1
    town_id = np.where(region_id == "R1",
                       np.where(np.arange(n) % 2 == 0, "T1", "T3"), "T2")
    town = np.where(town_id == "T3", "Shelbyville", "Springfield")
    approver = np.array(["Manager"] * 120 + ["Clerk"] * 75 + ["Mangaer", "7",
                        "Springfield", "Clerkk", "Clerk"], dtype=object)
    category = np.array((["Food", "Toys", "Unknown", "K12"] * 50), dtype=object)
    category[3] = None
    discount = rng.integers(0, 50, n).astype(float)
    discount[::5] = np.nan
    course = np.where(np.arange(n) % 10 == 0, 4.0, np.nan)
    refund_desk = np.where(np.arange(n) % 4 == 0, "Desk A", None).astype(object)
    refund_reason = np.where(np.arange(n) % 4 == 0, "Broken", None).astype(object)
    refund_paid = np.where(np.arange(n) % 4 == 0, 10.0, np.nan)
    return pd.DataFrame({
        "region_id": region_id, "region": np.where(region_id == "R1", "North", "South"),
        "town_id": town_id, "town": town, "approver": approver, "category": category,
        "refund_desk": refund_desk, "refund_reason": refund_reason,
        "sales": rng.integers(1, 100, n).astype(float), "discount": discount,
        "course_hours": course, "refund_paid": refund_paid,
    })


USED = ["region", "town", "approver", "category", "refund_desk", "refund_reason",
        "sales", "discount", "course_hours", "refund_paid"]
MINED = ["region", "town", "approver", "category", "refund_desk", "refund_reason"]


def rules():
    return cv.view_rules(yaml.safe_load(RULES_YAML), "shop")


def run(df=None, rules_=None):
    return cv.run_one(made_up_table() if df is None else df, rules_ or rules(),
                      yaml.safe_load(NAME_MAP_YAML), "shop", USED, MINED,
                      [["region", "town"]], None)


def test_suggestions_find_typo_junk_and_wrong_column():
    _, rep, _, sugg = run()
    found = {(s["value"], s["rule"]) for s in sugg}
    assert ("Mangaer", "a_typo") in found
    assert ("7", "c_junk") in found
    assert ("Springfield", "b_wrong_column") in found
    # the unvalidated entry is suggested but not applied
    assert ("Clerkk", "a_typo") in found
    assert [s["value"] for s in rep["suggestions_left_unapplied"]] == ["Clerkk"]
    assert rep["name_map_unvalidated"][0]["raw"] == "Clerkk"
    # codes are never suggested as typos
    assert not any(s["value"].startswith("K") for s in sugg)


def test_blank_kinds_and_name_map_applied():
    df = made_up_table()
    out, rep, names, _ = run(df)
    assert len(out) == len(df) and list(out.columns) == list(df.columns)
    # name map
    assert (out["approver"] == "Manager").sum() == 121
    assert "Clerkk" in set(out["approver"])            # not validated: left as is
    assert (out["approver"] == "Approver not recorded").sum() == 2
    # kind 3 with a nothing-recorded label and a real blank
    assert (out["category"] == "Category not recorded").sum() == 51
    # kind 1
    assert out["discount"].isna().sum() == 0
    assert (out["discount"] == 0).sum() >= 40
    # kind 2 stays blank
    assert out["course_hours"].isna().sum() == df["course_hours"].isna().sum()
    # family label in both columns, record-only measure stays blank there
    fam = df["refund_desk"].isna()
    assert (out.loc[fam, "refund_desk"] == "No refund filed").all()
    assert (out.loc[fam, "refund_reason"] == "No refund filed").all()
    assert out.loc[fam, "refund_paid"].isna().all()
    # totals unchanged
    for c in ("sales", "discount", "course_hours", "refund_paid"):
        assert out[c].fillna(0).sum() == pytest.approx(df[c].fillna(0).sum())


def test_shared_place_name_gets_parent_and_names_list():
    out, rep, names, _ = run()
    assert set(out["town"]) == {"Springfield (North)", "Springfield (South)", "Shelbyville"}
    assert rep["places"]["shared_name"][0]["codes"] == ["T1", "T2"]
    towns = [r for r in names if r["column"] == "town"]
    assert {r["parent"] for r in towns} == {"North", "South"}
    assert {r["code"] for r in towns} == {"T1", "T2", "T3"}
    flags = {r["name"]: r for r in names if r["column"] == "category"}
    assert flags["Category not recorded"]["not_recorded"]
    assert flags["K12"]["unlabelled_code"]


def test_stop_on_blank_with_no_rule():
    df = made_up_table()
    df.loc[0, "sales"] = np.nan
    with pytest.raises(cv.CleanStop, match="no rule"):
        run(df)


def test_stop_on_nothing_recorded_label_with_no_rule():
    df = made_up_table()
    df.loc[0, "refund_reason"] = "N/A"
    with pytest.raises(cv.CleanStop, match="nothing-recorded"):
        run(df)


def test_stop_on_code_under_two_parents():
    df = made_up_table()
    df.loc[0, "region_id"] = "R2"
    with pytest.raises(cv.CleanStop, match="two parents"):
        run(df)


def test_view_without_rules_refuses_blanks():
    r = cv.view_rules({"views": {"bare": {}}}, "bare")
    df = pd.DataFrame({"a": ["x", None], "m": [1.0, 2.0]})
    with pytest.raises(cv.CleanStop):
        cv.run_one(df, r, {}, "bare", ["a", "m"], ["a"], None, None)
    ok = pd.DataFrame({"a": ["x", "y"], "m": [1.0, 2.0]})
    out, rep, _, _ = cv.run_one(ok, r, {}, "bare", ["a", "m"], ["a"], None, None)
    assert rep["cells_changed"] == {}
