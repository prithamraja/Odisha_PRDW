# WP-D21 brief — before mining, mining, plain facts (Odisha)

**Workstream:** Discover, the batch pipeline in `Insights/`. **Nature: BUILD, plus one full re-mine.** Code, settings and tests change. The live system does not. No model call, no embedding call, no paid call of any kind.
**Authored:** 2026-12-09 by the PM, from the design sessions of 8 and 9 December.
**For:** the operator-controlled implementation agent.
**Comes after:** WP-D19 (full mine, counts only) and WP-D20 (search test). Neither changed engine code.
**Design source:** `handoffs/DISCOVER_CHANGES_FOR_ALL_DEPLOYMENTS.md`, Part 0, Part A and Part E. Read those three parts first. Where this brief and that document differ, this brief wins; the section "PM defaults" at the end lists every such place.

This brief and the design document are **not committed**. Read both in the Drive folder; a `git archive` mirror will not contain them.

## What this package builds

Three steps that run in this order on every data refresh.

| Step | Reads | Writes |
|---|---|---|
| 1. Before mining | a view parquet and the deployment's rules | a cleaned copy of the view, a list of names, a run report |
| 2. Mining | the cleaned view | the full list of findings: faults fixed, tidied, checked |
| 3. Plain facts | the cleaned view and the column roles | one sheet of plain facts per name |

Later packages build cards, the name index and the new search on these outputs. None of that is in this package.

## Why

All measured on Odisha's activities table (`view1`, 12,704 rows); the evidence is in the design document.

1. **Blanks are dropped without a word.** 10,603 activities (83.5%) have no sanction record. They hold Rs 48.4 crore of planned cost and Rs 46.9 crore of the Rs 52.0 crore gap below plan. No finding can say so, because the engine leaves blank cells out of every split.
2. **Negative totals fool six pattern tests.** Spent minus planned is negative almost everywhere, so every split of it is called "spread evenly". About 14,300 findings in the full list are this fault.
3. **Members with no data are reported as the odd one out.** Tied grants, top two sectors, GP by GP, inside "Near GPs": the finding says 14 of 20 with 6 exceptions. Only 14 GPs are Near. The same fault hides the "Far GPs" finding (6 of 6) altogether.
4. **Typos and junk are mined as real groups.** "SARAPNCH", "12" and "KALYANSINGHPUR" appear as sanctioning authorities; "Buildings" appears as a status.
5. **Plain description is never produced.** Totals, shares, largest member, counts by stage. 15 of the 17 claims in a checked report were of this kind and none were mined.

## Rules for the whole package

1. **Local only.** The full lists of findings, the cleaned view and the plain-fact file live only in `C:\dev\odisha-d21\local_only\`. They are never committed, never pushed and never copied into the Drive repo folder (operator's standing instruction, 2026-12-08). Before the first run, add `local_only/` and `*_d21*` to the mirror's ignore list and show the lines in the report.
2. **What may come back to the repo:** code, settings, tests, the report, and the folder `handoffs/WPD21_clean_mine_describe/` with small files only (run logs, counts, the suggestion list, the names list). The report may quote at most 40 sample findings.
3. **The live system does not change.** No file under `Insights/metainsights/` is rewritten. No change to `DiscoverChat/`, `Ask/` or the front end. No store rebuild.
4. **Run from the mirror**, never from the Drive folder.
5. **No Odisha column name in step code.** Every column name, label and threshold sits in settings. Each step is proved on a small made-up table with different column names, with no code edit.
6. **One engine change at a time**, each with its own proof (Step 2).
7. **Commit per task** (code, settings, tests, report), as earlier packages did. Not pushed, not deployed.
8. **Do not settle open questions.** Where this brief says "PM default", build it as written and list it in the report so the operator can overrule it. Anything else unclear is a STOP, not a guess.
9. **Do not write into `C:\dev\odisha-d19`.** Read only. Another session may be running WP-D20 there; check memory and cores are free before the long run.

## T0 — set up and baseline

1. Fresh mirror: export the committed tree (`git archive HEAD`) to `C:\dev\odisha-d21`. Copy the four view parquets from `C:\dev\odisha-d19\Insights\views_prdw\`.
2. Baseline before any change: `python -m DiscoverChat.gates` (52/54 today; the two reds are the known D69 pair) and `python -m pytest DiscoverChat/tests -q` (341 green today). Record both.
3. Baseline mining of the three small views with unchanged code, written to `local_only\` with a suffix:
   `python Insights/src/phase4b_engine.py --views view2,view3,view4 --top-k 5000000 --suffix _d21_base` then move the outputs out of `Insights/metainsights/`.
4. Baseline subset of `view1` with unchanged code: the same command with `--views view1 --workers 6 --cache-max-entries 60000 --dedup-max-entries 600000 --subspace-limit N --suffix _d21_base_subset`. Choose N so the run takes about 15 minutes; report N and the time.
5. Record the hash of every file under `Insights/metainsights/`. They must be the same at the end.

Compare findings files as **sets** (`canonical_key()` and the score), never byte for byte: scores are rounded on save and filter order is not fixed.

---

## Step 1 — Before mining

A new step that reads a view parquet and the deployment's rules and writes a cleaned copy. Rules are settings in the domain pack (`Insights/domain_pack_prdw/`), next to the view definitions. Suggested files: `cleaning.yaml` (blank rules, column families, place ladders) and `name_map.yaml` (validated entries). Code applies them; nothing is guessed at run time.

Scope: `view1` only. Views 2, 3 and 4 have no blank cell and no "not recorded" label in any column (checked 2026-12-09), so they need no rules yet. The step must still refuse a view that has blanks and no rules.

### 1.1 Name map: code suggests, a person validates

- A suggestion is a rare value that is (a) at least 75% alike a common value in the same column (typo), (b) exactly a common value of another column, ignoring case (wrong column), or (c) only digits or very short, and at most 5 rows (junk).
- **Expected on `view1`, 11 values. The operator validated all 11 on 2026-12-09.** Enter them in the name map as validated (by: operator, on: 2026-12-09) and apply them.

| Column | Value (rows) | Validated fix |
|---|---|---|
| `sanction_authority` | SWARPANCH (1), sarapacnh (1), SARAPNCH (1) | → Sarpanch |
| `sanction_authority` | GRAMPANCHAYATKS (1) | → Gram Panchayat |
| `sanction_authority` | 12 (5), 14 (1), 15 (1), S (1), sar (1) | → blank (junk) |
| `sanction_authority` | KALYANSINGHPUR (2) | → blank (a GP name) |
| `status_label` | Buildings (13) | → blank (an asset category) |

- **Must not be flagged:** SC-majority / ST-majority; Solid / Liquid Waste Management; Code 105 / Code 106; "sc" (109 rows) and "st" (218 rows) in `activity_for_label`.
- Only entries marked as validated by a person are applied. An unvalidated value stays as it is in the data and is listed in the run report. Once validated, an entry applies on every later run.
- A value sent to blank then follows its column's blank rule (1.3).
- Codes with no label (`Code 101` to `Code 110`, `Code 1518`, `Code 1526`, `Code 3880`, `Code 3907`) stay as they are and are flagged "unlabelled" in the names list. Do not invent labels.

**No stop here.** The 11 values above are already validated, so the package runs through.
- The suggestion code must still find these 11 on its own. If it misses one, apply the fix anyway (it is validated) and say which rule missed it.
- If it suggests anything beyond the 11, do not apply it. The value stays as it is in the data and goes in the report for the operator.

### 1.2 Places are known by code

- The view carries `gp_lgd_code`, `block_code`, `district_code` beside the names. Check: every GP code sits under exactly one block code, every block code under one district code, and each code has one name.
- If two codes share a name in one column, the mined label gets its parent in brackets so the two stay apart. List every such case.
- Expected in the sample: 20 / 16 / 9 codes, the same number of names, no clash.

### 1.3 What a blank means: one rule per column

Three kinds (design document 0.3): **1** the blank means a value, fill it; **2** the field does not apply, leave the cell blank for that column only, never zero; **3** the gap is information, make it a named group that is mined like any other.

Odisha `view1`:

| Column(s) | How the blank shows today | Rows | Kind and rule |
|---|---|---|---|
| `tied_untied`, `sanction_authority`, `sanctioned_scheme_name`, `fund_component_name` (one family) | null | 10,603 | 3: "No sanction record" in all four |
| `sanction_authority`, blank after the name map on a row that has a sanction record | junk and wrong-column values | 11 | 3: "Authority not recorded" (PM default) |
| `asset_category_label` | "Uncategorised" | 8,439 | 3: "Asset type not recorded" (operator confirmed) |
| `theme` | "Unmapped theme" | 986 | 3: "Theme not mapped" |
| `work_type_label` | "Unknown" | 346 | 3: "Work type not recorded" |
| `status_label`, blank after the name map | "Buildings" | 13 | 3: "Status not recorded" (PM default) |
| `total_cost`, `fund_tied_total`, `fund_untied_total` | null on costless works | 7,074 | 1: zero |
| `fund_abandoned_total` | null | 12,265 | 1: zero |
| `work_proposed_cost`, `fund_sanctioned_total`, `overspend_vs_sanction` | null where there is no sanction record | 10,603 | 2: stays blank (PM default: a measure cannot be a group; the rows are already in "No sanction record") |
| `trainees_total` | null | 11,670 | 2: applies to trainings only |
| `beneficiaries_expected` | null | 11,941 | 2: applies to community service only |

- A family label applies when every column of the family is blank on the row. A single family column that is blank on a row where the family is present uses its own rule.
- A family also lists the measures that exist only where the family has a record (here the sanctioned amounts and the flags `is_admin_approved`, `has_technical_approval`). The family's blank group must not appear in a split of those measures, or the mining will report "No sanction record has the lowest sanctioned amount", which is true by construction. Choose the mechanism; report how many such findings it prevents.
- Rules are needed for every column the view's mining settings or plain-facts settings use. Other columns are left alone.

### 1.4 Apply and write

- Output: the cleaned view in `local_only\`, with the same 12,704 rows and the same columns.
- The mining and the plain facts must be able to read it without a settings edit: add a switch (flag or environment variable) for the views folder; the default stays as today.

### 1.5 Names list

One row per name (column and value) of every mined column, after cleaning: plain label, number of rows, parent (from the ladders in 3.1), the official code for places, and flags for "not recorded" groups and unlabelled codes. About 200 rows. It goes in `handoffs/WPD21_clean_mine_describe/`; a later run compares against it to list new values.

### 1.6 The run checks itself

Stops before mining (PM default):
1. a used column has blanks, or a "nothing recorded" label, and no rule;
2. a place code sits under two parents;
3. the cleaned view's row count differs from the source, or the total of any measure differs.

Listed in the report, no stop: unvalidated suggestions, unlabelled codes, values not in the last names list.

### 1.7 Proof it is not Odisha-only

Run the step on a small made-up table with other column names and its own rules (one typo, one junk value, one wrong-column value, one column of each blank kind, one two-level ladder with a code clash). No code edit.

---

## Step 2 — Mining

Engine files: `Insights/src/phase2_engine.py`, `phase4a_engine.py`, `phase4b_engine.py`. Tasks 2.1 to 2.5 are engine changes. After **each** of 2.1, 2.2 and 2.3:

- re-mine views 2, 3 and 4 and the `view1` subset from T0 (still on the uncleaned view), each with a new suffix;
- compare with the previous step as sets;
- put every difference in one of the expected buckets named in the task. **A difference outside the buckets is a STOP.**

Add unit tests under `Insights/tests/` (new folder).

### 2.1 Negative numbers (design document A2)

The fault is in six tests: `evaluate_outstanding_1` (`phase2_engine.py:1041`), and `evaluate_outstanding_last`, `evaluate_top_two`, `evaluate_last_two`, `evaluate_evenness`, `evaluate_attribution` (`phase4a_engine.py:293-467`). Decide by the numbers in the split, not by a list of measures.

| Test | Today | Change |
|---|---|---|
| "Spread evenly" | `std / mean < 0.15` passes whenever the mean is negative | mixed signs: never even. All zero or below: test the sizes (absolute values). All zero or above: unchanged |
| "Holds most of it" | fires on mixed signs, with shares over 100% | not tested when any value is negative |
| "Top one" | the gap check `max / second < 1 / ratio` is skipped when `second <= 0` | fail when `max - second < (1/ratio - 1) * abs(second)` |
| "Bottom one" | `min / second > ratio` skipped when `second <= 0` | fail when `second - min < (1 - ratio) * abs(second)` |
| "Top two" | `top2 / third < 1.3` skipped when `third <= 0` | fail when `top2 - third < 0.3 * abs(third)` |
| "Bottom two" | `bot2 / third > 0.77` skipped when `third <= 0` | fail when `third - bot2 < 0.23 * abs(third)` |

- The guards `dist.sum() == 0` mean "nothing recorded". With mixed signs a sum can cancel to zero, so test "every value is zero".
- **Proof of no change where nothing is negative:** a property test. Keep the six old functions as reference copies in the test file; on at least 10,000 random splits with no negative value (sizes 2 to 40, with zeros and ties), old and new must agree exactly.
- **Made-up cases:** (-99, -100, -100, -100, -100) has no "top one"; (-500, -3, -40) is not even; (-100, -101, -99) is even; (60, -10, 5) has no "holds most of it".
- **Expected buckets:** findings on a measure that has negative values (`overspend_vs_plan`, `overspend_vs_sanction`, and their `_mean` twins in views 3 and 4), and findings that compare across measures. View 2 has no negative value: it must come out identical.
- When a view has a measure with negative values, print a line naming it at load.

### 2.2 Compare only what is in the slice (design document A3, wider form)

- `extend_subspace` (`phase2_engine.py:1144`) lists the members to compare from the whole table (`df[dim].dropna().unique()`, lines 1179 and 1195). Take them from the rows that match the scope's other filters instead, in both strategies. Cache per slice and column; report the change in scopes per second.
- **Expected bucket:** findings where a compared member had no rows in the slice. Nothing else may change.

### 2.3 Blank-aware sums, and "nothing recorded" members (design document A3 first form, A6, A10)

1. **Sums.** `query_data_scope` (`phase2_engine.py:824`) and `QueryCache.prefetch_subspace_hdp` (line 901) sum with pandas defaults, so a group whose cells are all blank becomes 0. Sum so that such a group stays blank (`min_count=1`). The tests already drop blank groups. Both places must change together.
2. **A member with nothing recorded.** One member of a compared group is one slice or one measure. If its split, after blank groups are dropped, is empty or all zero, the member has nothing recorded. Such a member (PM default):
   - is not counted in the group size (`hdp_size`), the "more than half" rule or `min_hdp_size`;
   - is not an exception;
   - is listed on the finding in a new field, `no_data_members`.
3. `evaluate_hdp`'s early exit (`phase2_engine.py:1376-1391`) divides by the full group size. It must count members with data only, or it will discard groups that pass under the new counting. Add a test for a group that passes only once such members are set aside.
4. Carry the new field through `to_dict`, `load_candidates` and `canonical_key`. A file without the field must still load.
5. **Expected bucket:** findings that had such a member. On view 2, all-zero series move from exceptions to `no_data_members`; report the counts.

### 2.4 Size floor by count (design document A4)

- New optional view setting: for single slices of listed columns, keep the slice when it has at least N rows, whatever its share. Two-filter slices keep the 1% rule (`min_impact`). A view without the setting behaves as today.
- Odisha `view1` (PM default): `gp_name`, `block_name`, `sanctioned_scheme_name`, `focus_area_name`, `fund_component_name`; N = 30.
- Where: `build_priority_queue` (`phase2_engine.py:799`).
- Checked on the sample: this adds 4 sectors. The other 8 sectors, 3 schemes and 5 fund components under the 1% floor have fewer than 30 activities and stay out.

### 2.5 "Holds most of it" on two groups (design document A8)

- New optional view setting for the minimum number of groups in `evaluate_attribution`, default 3. Odisha `view1`: 2. The two thresholds stay (more than half the total; at least twice the next group). No other test changes its minimum.
- Operator agreed this on 2026-12-09 and deferred only the re-mine; this package is that re-mine (PM default).

### 2.6 The full re-mine

```bash
python Insights/src/phase4b_engine.py \
    --views view2,view3,view4,view1 \
    --workers 6 \
    --cache-max-entries 60000 \
    --dedup-max-entries 600000 \
    --top-k 5000000 \
    --suffix _d21
```

plus the Step 1 switch so `view1` is read from the cleaned copy.

- `--top-k 5000000` lifts the cut of 5,000 (design document A1). Do not change `RANKING_PREFILTER_CAP`.
- The two cache flags are not optional. Depth, the list of columns and the 1% floor for two-filter slices stay as committed.
- Before the run, repeat WP-D2c's two-rule audit for circular measure-and-split pairs on the cleaned view (`handoffs/WPD2c_REPORT.md` §1). Add a pair to `excluded_pairs` only if it meets rule (a) or (b); list the additions.
- The last full run took 2 h 18 min on 6 workers and about 4 GB (uncleaned view, old code). This one will take longer; how much is not measured. Close other programs first.
- Move every `_d21` output to `local_only\` when it finishes.

**STOP and report, changing nothing, if:** total memory passes 12 GB or the machine swaps; the run ends at its time budget; the load line for `view1` is not 12,704 rows. Do not lower the depth, drop a column or put a cap back to make it fit.

Expected and not a fault: "No sanction record" is the largest group by count of activities in almost every slice. Leave it; grouping comes in a later package.

### 2.7 Tidy the list (design document A5), code only

A new step after the mine. It writes a tidied list in the same format plus an `aliases` field, and its counts.

1. **Disguised repeats.** Build the "implies" table (for each pair of columns, for each name of the first: do all its rows carry one value of the second?). A two-filter finding where one filter implies the other is the one-filter finding again: drop the copy if the one-filter finding exists, otherwise keep it rewritten with one filter.
2. **Same-row slices.** Findings that are the same in pattern, split, measure, compared group, rule, followers and exceptions, and whose slices hold exactly the same rows, become one finding. The lead name has the fewest filters, is not a code or a "not recorded" label when a plain name exists, and prefers the smaller place. Every other name is kept in `aliases`.
3. Same rows but a different result: keep both and count them.

Do **not** stop the miner from visiting such slices. A two-filter slice is also a member of compared groups, and skipping it can lose findings.

Reference for the method only: `C:\dev\odisha-d19\DiscoverChat\experiments\wpd20\t1_clean.py` (step 4) and `common.py`. Its steps 1 to 3 remove faults after the fact; with the engine fixed they should find nothing to remove, and check 2.8 proves it.

### 2.8 A check after every mining run that fails the run

A separate script that recomputes from the view and does not call the engine's own tests. It fails when any finding has:

1. a follower or an exception with no rows in the finding's slice;
2. an exception with nothing recorded for the finding's measure, or, across measures, a measure with nothing recorded in the slice;
3. "spread evenly" on a split with mixed signs, or one that fails on sizes;
4. "holds most of it" on a split with a negative value;
5. counts that do not add up (followers plus exceptions is not the group size; the rule holds for half or fewer).

Run it twice: on the new list (must be zero on every line) and on the old list, `C:\dev\odisha-d19\local_only\view1_full_candidates.json` against the uncleaned view (must find the known faults in their thousands). Show both beside `C:\dev\odisha-d19\local_only\wpd20\clean_counts.json`.

### 2.9 What the new list must show

Checked on the activities table on 2026-12-09.

| # | Expected |
|---|---|
| 1 | Tied grants (`fund_tied_total`) by sector, across GPs, top two = Drinking water and Sanitation. Inside Near GPs: **14 of 14** (old list: 14 of 20, 6 fake exceptions) |
| 2 | The same inside Far GPs: a finding now exists, **6 of 6** (old list: none) |
| 3 | Chikilli GP (640 activities, no sanction record) is never an exception on a sanction measure; it is in `no_data_members` |
| 4 | "No sanction record" (10,603 rows) is a slice with findings of its own, and a group inside other slices |
| 5 | No "spread evenly" finding on `overspend_vs_plan` or `overspend_vs_sanction` unless it passes on sizes (old list: about 14,300) |
| 6 | Inside Theme 4 (two sectors), "holds most of it" across measures names Drinking water. Expected exception: expected beneficiaries, where Water Conservation holds 69.5%. Not mined before; report what comes out |
| 7 | No finding names SARAPNCH, 12, KALYANSINGHPUR or status "Buildings" |

A miss on lines 1 to 5 or 7 is a STOP.

---

## Step 3 — Plain facts

A new "describe" step (design document Part E). It reads the cleaned view and a settings block of column roles, and writes one sheet of plain facts for every name in the names list, plus the whole table. It does not replace `phase5g_profile_sheets.py` in this package and does not touch its store. Scope: `view1`, single names only (PM default).

### 3.1 Column roles (settings, beside the view's mining settings)

Draft for Odisha `view1`. **The operator has not checked the stage order; flag it in the report.**

```python
describe = DescribeConfig(
    count_measure = "n_activities",
    main_measures = ["n_activities", "total_cost", "total_expenditure"],
    ladders       = [["district_name", "block_name", "gp_name"],
                     ["theme", "focus_area_name"]],
    time          = "fiscal_year",
    stages        = {"status_label": ["UNDER APPROVAL", "Activity Approved",
                                      "WORK ONGOING", "WORK COMPLETED",
                                      "WORK ABANDONED"]},
    money_chain   = ["total_cost", "fund_sanctioned_total", "total_expenditure"],
    kinds         = {"n_activities": "count", "total_cost": "money",
                     "trainees_total": "people", "beneficiaries_expected": "people",
                     "overspend_vs_plan": "gap", "overspend_vs_sanction": "gap",
                     "is_completed": "yes_no", ...},   # complete for all 24 measures
    min_rows      = 30,
)
```

Ladders give every name a parent and siblings. Drinking water's parent is Theme 4; its siblings are the other sectors. A name on no ladder has the whole table as parent and the other values of its column as siblings.

### 3.2 The recipe: nine fact types, run on every name

| # | Fact type | Works out |
|---|---|---|
| 1 | Size | rows, each main measure's total, and how many members of each ladder level are present (14 of 20 GPs) |
| 2 | Share and standing | share of the parent on every measure that adds up, and rank among siblings on each main measure |
| 3 | Make-up | for each other column, on each main measure: the top 3 groups and the smallest, with values and shares, and the number of groups |
| 4 | Largest and smallest member | one level down the name's own ladder: top and bottom on each main measure |
| 5 | Over time | by the time column: each period's value, the largest, first against last |
| 6 | Stages | counts and main-measure totals by stage, in the declared order; a "not recorded" stage last |
| 7 | Gaps | from the money chain, last link minus each earlier link, on rows where the earlier link is recorded: the total and the members that add most to it, by sign |
| 8 | Blanks | for each "not recorded" group (Step 1, kind 3): rows, share of the name, and its share of each main measure and of each gap |
| 9 | Mismatch | the measures where the name's share of the parent is furthest from its share of the count (PM default: built; the operator has not ruled) |

Rules:
- This is description. No "stands out" test and no minimum number of groups. A split into two groups is fine.
- **Every share says what it is out of**: numerator, denominator, and how many rows of the parent have a figure for that measure. Example: Water Conservation has 69.5% of Theme 4's expected beneficiaries, and only 36 of Theme 4's 1,575 activities have that figure.
- Gaps carry their direction as a field ("below", "above"), with the size as a positive number. Never "spread evenly".
- Gaps are worked out from the chain, not read from a stored gap column. On Odisha, check they equal `overspend_vs_plan` and `overspend_vs_sanction`.
- Facts 3, 4 and 9 need at least `min_rows` rows in the name's slice. The others are always worked out.
- A fact type with no matching role is skipped (no ladder below the name: no fact 4).
- A measure marked as an average never gets a share (facts 2 and 9 skip it). `view1` has none; the made-up table must have one.
- Real zeros are stated ("0 completed"), unlike in the mining.

### 3.3 Stored shape

Each fact: a stable id, the name, slice, split, measure, fact type, figures, and the base (rows used). A fact whose split also passes one of the engine's existing tests (after 2.1) carries the names of those tests; that makes it a "basic insight". Write no new test. Two builds on the same input give the same bytes.

### 3.4 Checks

1. **Reference figures.** The file must hold these (checked on the activities table, 2026-12-09):

| Name | Fact | Figure |
|---|---|---|
| Drinking water | size | 1,381 activities; Rs 17.40 crore planned; Rs 6.71 crore spent |
| Drinking water | share of Theme 4 | 87.7% of activities; 95.8% of general spending (`gen_amount`) |
| Drinking water | make-up, kind of work | Public Works 99.5% |
| Drinking water | make-up, GP, activities | Bandhpali 214, Kalimela 166, Bheden 140 |
| Drinking water | make-up, GP, planned cost | Kalimela Rs 3.74 crore, Boipariguda Rs 1.65 crore |
| Drinking water | stages | 546 ongoing; 2 completed; Rs 1.02 crore of abandoned money |
| Drinking water | gap against plan | Rs 10.69 crore below; Kalimela Rs 3.13 crore below |
| Drinking water | blanks | 841 rows with no sanction record hold Rs 9.35 crore of the gap, 87.5% |
| Drinking water | over time, spending | six years; 2024-2025 largest at Rs 1.33 crore |
| Water Conservation | mismatch | 12.3% of Theme 4's activities; 69.5% of its expected beneficiaries (36 rows have a figure) |
| Whole table | size | 12,704 activities; Rs 77.31 crore planned; Rs 28.84 crore sanctioned; Rs 25.35 crore spent |
| Whole table | blanks | 10,603 rows with no sanction record (83.5%): Rs 48.4 crore planned, Rs 1.5 crore spent, Rs 46.9 crore of the Rs 52.0 crore gap |

2. **Same figures as today's place sheets.** For all 45 places and the whole, compare every figure that both this file and the committed profile sheets hold (activities, planned cost, sanctioned, spent, gap against plan, ongoing, completed, abandoned, with evidence). Read the sheets through `DiscoverChat/profile_store.py`. List the pairs compared. Explain every mismatch; do not adjust either side to match.
3. **Parts add up.** For every make-up fact, the groups (with any "not recorded" group) sum to the name's total.
4. **Not Odisha-only.** Run on a made-up table with other column names: two stage columns, one average measure, no stored gap column, a ladder of two levels. No code edit.
5. **Sizes.** File size, build time, facts per name (middle and largest). Report them; do not trim.

---

## One command

After the three steps pass, add one entry point that runs them in order for a view (clean, mine, tidy, check, describe) and stops at the first failed check. Run it once end to end for `view1` with `--subspace-limit` to prove the chain; the full outputs from 2.6 stand.

## Gate — green as one set

1. T0 baselines recorded. Every difference after 2.1, 2.2 and 2.3 sits in an expected bucket.
2. Unit tests green, including the property test (2.1), the early-exit test (2.3) and the made-up-table runs (1.7, 3.4).
3. Full re-mine drained with time to spare; check 2.8 is zero on every line for the new list and non-zero on the old; lines 1 to 5 and 7 of 2.9 met.
4. Step 3 checks 1 to 4 pass.
5. `python -m DiscoverChat.gates` and `python -m pytest DiscoverChat/tests -q` give the T0 results. If a gate line or test fails because it holds the old engine behaviour, report it; do not edit it.
6. Every file under `Insights/metainsights/` has its T0 hash. `git status` shows nothing from `local_only/` and no `_d21` file. Nothing pushed.

## Report — `handoffs/WPD21_REPORT.md`

Write it for the operator in plain English, with the plain words from the design document's "Words used" table and one real example per result.

- Step 1: the suggestion list beside the 11 validated fixes, and any extra suggestion left unapplied; cells changed per rule; the place check; the names list (count by column); what would have stopped the run.
- Step 2: for each of 2.1 to 2.3, the buckets and their counts; the 2.6 command as run, workers, time, memory, findings by pattern; the old list beside the new (116,662 before); tidy counts; check 2.8 on both lists; the 2.9 table with results; for 2.5, how many new findings there are and how many say only "Public Works holds most of it".
- Step 3: the reference table with results; the comparison with today's sheets; sizes.
- Every PM default below, with what it did to the numbers, so the operator can overrule it.
- Anything that surprised you. Do not recommend cards, search or prompt changes.

## Not this package

- Cards, fact lines, the name index, search, or any change to DiscoverChat (design document Parts B, C, D).
- Rebuilding the live findings store, the breakdown store (`phase5f_decompose.py`), the profile sheets, or the Discover page's top 20. The 1,166 faulty records in the live store stay until the rebuild.
- Words and phrases for search ("remote GPs", "panchayat").
- Mining GP against the GPs of its own block (state scale).
- Plain facts for two-name slices, or for views 2, 3 and 4.
- Labels for codes; checks for data problems (repeated spending rows, totals that do not add up).
- The shared engine in `Decision_Aid_Master` and the older copies. The same changes go there in a later package.
- Any model call, embedding, push or deploy.

## PM defaults (the operator may overrule any of them)

| # | Default | Where |
|---|---|---|
| 1 | A member with nothing recorded is set aside and listed, not counted and not an exception. Covers Chikilli-type places and empty measures | 2.3 |
| 2 | Floor of 30 rows for single slices of GP, block, scheme, sector, fund component | 2.4 |
| 3 | Two-group "holds most of it" is in this re-mine | 2.5 |
| 4 | "Holds most of it" is not tested when any value is negative; "spread evenly" on all-negative values is judged on sizes | 2.1 |
| 5 | Two extra labels: "Authority not recorded" (11 rows), "Status not recorded" (13 rows) | 1.3 |
| 6 | Sanctioned amounts stay blank where there is no sanction record; they are not a group and not zero | 1.3 |
| 7 | Only three things stop the run before mining | 1.6 |
| 8 | Fact 9 (mismatch) is built | 3.2 |
| 9 | Plain facts for single names and the whole table only, `view1` only | Step 3 |
| 10 | Shares on every measure that adds up, each with its base; rank among siblings; top 3 groups in make-up | 3.2 |
| 11 | The cleaned view and the plain-fact file are kept local, like the findings | Rules |
| 12 | The 13 sectors with no theme stay as "Theme not mapped"; no lookup is added | 1.3 |
| 13 | Odisha's copy of the engine only | Not this package |
