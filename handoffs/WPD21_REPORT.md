# WP-D21 report: Step 1 (before mining) and Step 3 (plain facts)

**Date:** 2026-12-09. **Built in:** the mirror `C:\dev\odisha-d21` (a `git archive` of `cc69020`), commits `f7db11c` and the Step 3 commit after it. Nothing pushed. Nothing deployed.

**Scope, set by the operator at the start of this session:** Step 1 and Step 3 of the brief only. Step 2 (mining changes and the full re-mine) was **not** built. So the brief's T0 mining baselines, tasks 2.1 to 2.9, and the "one command" entry point (which needs the mining) were not done. Basic-insight tags use today's engine tests unchanged; the operator said that is fine for a prototype.

## In short

1. **Step 1 works.** The cleaning code finds the 11 problem names on its own, all 11 and nothing else. It applies the 11 fixes you validated, turns blanks into named groups such as "No sanction record", and writes a cleaned copy with the same 12,704 rows and the same totals on all 24 measures.
2. **Step 3 works.** It writes 22,520 plain facts for 183 sheets (182 names plus the whole table). All 12 reference figures in the brief come out right.
3. **Same figures as today's place sheets.** 414 figure pairs were compared over 45 places and the whole table. 412 match exactly. The other 2 differ in a way that can be explained: Chikilli GP and Khallikote block have no sanction record at all. The old sheet writes "0 sanctioned"; the plain facts write "no figure".
4. **Not tied to Odisha.** Both steps ran on made-up tables with other column names and no code edit (17 tests, all green).
5. **Live system untouched.** All 26 files under `Insights/metainsights/` have the same hashes as at the start. DiscoverChat gate and tests are the same as at the start (see "Checks at the end").

## Where things are

| What | Where | Committed in the mirror? |
|---|---|---|
| Cleaning code | `Insights/src/clean_view.py` | yes |
| Plain-facts code | `Insights/src/describe_view.py` | yes |
| Odisha checks for the plain facts | `Insights/src/wpd21_check_plain_facts.py` | yes |
| Odisha rules | `Insights/domain_pack_prdw/cleaning.yaml`, `name_map.yaml`, `describe.yaml` | yes |
| Views-folder switch | `Insights/src/phase2_engine.py`, `phase4a_engine.py`: `DISCOVER_VIEWS_DIR` | yes |
| Tests | `Insights/tests/` (new folder) | yes |
| Names list, suggestions, run reports, check results | `handoffs/WPD21_clean_mine_describe/` | yes (small files) |
| Cleaned views | `C:\dev\odisha-d21\local_only\views_clean\` | **no, local only** |
| Plain-fact file (12.6 MB) | `C:\dev\odisha-d21\local_only\view1_plain_facts_d21.json` | **no, local only** |

The mirror's ignore list now has `local_only/` and `*_d21*` (brief rule 1).

---

## Step 1: before mining

### 1.1 The name map: what the code suggested next to what you validated

A value is suggested when it is rare (at most 5 rows, or at most 0.2% of the column) and is (a) at least 75% alike a common value in the same column, (b) exactly a common value of another column, or (c) only digits or at most 3 letters and at most 5 rows. Values that look like `Code 123` are codes, not typos, and are never suggested.

| Column | Value (rows) | Found by | Your validated fix |
|---|---|---|---|
| sanctioned by | SWARPANCH (1) | typo of Sarpanch, 94% alike | Sarpanch |
| sanctioned by | SARAPNCH (1) | typo of Sarpanch, 88% | Sarpanch |
| sanctioned by | sarapacnh (1) | typo of Sarpanch, 82% | Sarpanch |
| sanctioned by | GRAMPANCHAYATKS (1) | typo of Gram Panchayat, 90% | Gram Panchayat |
| sanctioned by | 12 (5), 14 (1), 15 (1), S (1), sar (1) | junk | blank → "Authority not recorded" |
| sanctioned by | KALYANSINGHPUR (2) | wrong column (a GP name) | blank → "Authority not recorded" |
| status | Buildings (13) | wrong column (an asset category) | blank → "Status not recorded" |

- **Suggested beyond the 11: none.** No validated fix was missed by the code.
- **Not flagged, as required:** SC-majority / ST-majority, Solid / Liquid Waste Management, Code 105 / Code 106, "sc" (109 rows) and "st" (218 rows).
- **One threshold was tuned to get this result.** At a 0.5% "rare" share, "Plastic Waste Management" (62 rows) was flagged as a typo of "Solid Waste Management". At 0.2% it is not. And without the code rule, "Code 1526" would be flagged as a typo of "Code 1518". Both are settings in `cleaning.yaml`, not code.
- **Unlabelled codes (flagged, not changed):** Code 101 to 110 (output type), Code 1518 and 1526 (scheme), Code 3880 and 3907 (fund component).

### 1.2 Places

The check passed: 9 district codes, 16 block codes and 20 GP codes. Each has one name, each code sits under exactly one parent, and no two codes share a name. The made-up table test proves the bracket rule works: two towns both named "Springfield" become "Springfield (North)" and "Springfield (South)".

### 1.3 Cells changed, by rule (activities table)

| Rule | Cells |
|---|---|
| Name map (11 values) | 28 |
| "No sanction record" written into the 4 sanction columns | 4 × 10,603 |
| "Authority not recorded" (after the name map) | 11 |
| "Status not recorded" (after the name map) | 13 |
| "Uncategorised" → "Asset type not recorded" | 8,439 |
| "Unmapped theme" → "Theme not mapped" | 986 |
| "Unknown" work type → "Work type not recorded" | 346 |
| Planned cost, tied and untied planned money: blank → 0 (costless works) | 3 × 7,074 |
| Abandoned amount: blank → 0 | 12,265 |
| Approval flags set to blank where there is no sanction record (see below) | 2 × 10,603 |
| Left blank, does not apply (sanctioned amounts 10,603; trainees 11,670; expected beneficiaries 11,941) | 0 |

**How the sanction-only measures are kept out of the "No sanction record" group (brief 1.3, my choice).** The sanctioned amounts are already blank on the 10,603 rows with no sanction record. The two approval flags (`is_admin_approved`, `has_technical_approval`) were 0 on those rows, and the cleaning now sets them to blank as well. Totals do not change. Then any sum that leaves blank cells blank drops "No sanction record" from every split of these five measures by itself. **How many findings this prevents cannot be counted until the mining is re-run (Step 2).**

> **Warning for Step 2:** do not mine the cleaned view with today's engine. Today's engine adds blank cells up as 0. On the cleaned view it would then report "No sanction record has the lowest sanctioned amount" and "the fewest approvals", which is exactly what this rule is meant to stop. Brief task 2.3 (sums that leave blank cells blank) must come first.

### 1.4 The views-folder switch

`DISCOVER_VIEWS_DIR=local_only/views_clean` makes all four view settings read the cleaned copies. Left unset, they read `Insights/views_prdw` as before (checked). Views 2, 3 and 4 have no rules and no blanks, so they are copied unchanged into the same folder. The step refuses a view that has blanks and no rules (tested).

### 1.5 Names list

182 names (`names_view1.csv`). Per column: GP 20, block 16, district 9, sector 30, asset type 28, theme 7, year 6, fund component 9, sanctioned by 6, scheme 6, status 6, output type 8, tied/untied 4, work type 4, activity for 4, GP size 4, social make-up 3, and 2 each for activity type, costless, remoteness, digital readiness, bhawan, CSC. Each row has its parent (from the ladders), its official code for places, and flags for "not recorded" groups and unlabelled codes. This is the first list, so there are no "new names" yet. The next run will list any.

### 1.6 What would have stopped the run

Nothing stopped this run. Tests prove each of the three stops works: (1) a blank or a "nothing recorded" label (such as "N/A") in a used column with no rule; (2) a place code under two parents; (3) a change in row count or in any measure's total.

---

## Step 3: plain facts

### The reference figures (brief 3.4, check 1): 12 of 12

| Name | Fact | Brief | Plain facts |
|---|---|---|---|
| Drinking water | size | 1,381; Rs 17.40 cr planned; Rs 6.71 cr spent | same |
| Drinking water | share of Theme 4 | 87.7% of activities; 95.8% of general spending | 87.7%; 95.8% |
| Drinking water | kind of work | Public Works 99.5% | 99.5% |
| Drinking water | GP, activities | Bandhpali 214, Kalimela 166, Bheden 140 | same |
| Drinking water | GP, planned cost | Kalimela Rs 3.74 cr, Boipariguda Rs 1.65 cr | same |
| Drinking water | stages | 546 ongoing; 2 completed; Rs 1.02 cr abandoned money | same (the Rs 1.02 cr is the abandoned-amount column, held in the share fact) |
| Drinking water | gap against plan | Rs 10.69 cr below; Kalimela Rs 3.13 cr below | same |
| Drinking water | blanks | 841 rows with no sanction record hold Rs 9.35 cr of the gap, 87.5% | same |
| Drinking water | over time, spending | six years; 2024-2025 largest at Rs 1.33 cr | same |
| Water Conservation | mismatch | 12.3% of Theme 4's activities; 69.5% of its expected beneficiaries; 36 rows have a figure | same (36 is Theme 4's rows with a figure; Water Conservation's own is 21) |
| Whole table | size | 12,704; Rs 77.31 cr planned; Rs 28.84 cr sanctioned; Rs 25.35 cr spent | same |
| Whole table | blanks | 10,603 rows (83.5%): Rs 48.4 cr planned, Rs 1.5 cr spent, Rs 46.9 cr of the Rs 52.0 cr gap | same |

### Compared with today's place sheets (check 2)

Pairs compared for every GP (20), block (16), district (9) and the whole table: activities, planned cost, sanctioned, spent, gap against plan, ongoing, completed, abandoned, with photo evidence. That is 9 pairs × 46 = 414.

- **412 match exactly.**
- **2 differ, both explained:** Chikilli GP and Khallikote block (Khallikote has only Chikilli) have 640 activities and none has a sanction record. Today's sheet writes sanctioned = 0. The plain facts write "no figure, 0 of 640 rows have one". Neither side was changed.

### Other checks

- **Parts add up (check 3):** all 10,065 make-up facts add up to the name's total (top 3 + smallest + "not recorded" groups + the rest).
- **Gaps from the chain equal the stored gap columns:** 366 of 366 gap facts. Spent minus planned equals the stored `overspend_vs_plan`, and spent minus sanctioned equals `overspend_vs_sanction`, on every name.
- **Same bytes twice:** two builds on the same input give identical files.
- **Not Odisha-only (check 4):** a made-up hospital-claims table with two stage columns, an average measure (length of stay), no stored gap column and a two-level ladder. The average never gets a share, the stages come out in the declared order, gaps are worked out from the chain with their direction, and small names skip facts 3, 4 and 9. 10 tests, green.

### Sizes (check 5)

| | |
|---|---|
| File | 12.6 MB (`view1` only, single names) |
| Build time | 38 to 47 seconds |
| Facts | 22,520 in 183 sheets |
| Facts per name | middle 137, largest 147, smallest 34 ("Code 1526", 1 row) |

Facts by type: make-up 10,065; gap members 5,915; share 4,004; blanks 1,022; over time 531; gap 366; size 183; stages 177; mismatch 155; members 102.

### Example facts (real)

- **Size, "Near GPs":** 8,923 activities, 14 of 20 GPs, 13 of 16 blocks.
- **Members, Theme 4:** two sectors; Drinking water is top with 1,381 activities (87.7%), Water Conservation is bottom with 194 (12.3%).
- **Make-up with a basic-insight tag, Drinking water by GP, planned cost:** Kalimela Rs 3.74 cr (21.5%), Boipariguda Rs 1.65 cr, Bheden Rs 1.21 cr; smallest Itipur Rs 0.30 cr; 20 GPs. Tagged "top one: Kalimela" and "top two: Kalimela, Boipariguda". This matches the design document, which says Kalimela's planned cost in Drinking water is one of the two Report 2 claims that pass an engine test.

### Basic-insight tags (prototype)

9,878 of the 22,520 facts carry at least one tag. **Read them with care.** 3,871 of the "spread evenly" tags are on splits of a gap, where the values are negative. That is the known negative-number fault (design A2, brief 2.1). Those tags will go once 2.1 is built. "Bottom one" and "bottom two" tags on gaps are also unreliable for the same reason. Tags by fact type: make-up 5,327; gap members 3,911; over time 447; stages 177; members 16.

---

## PM defaults in these two steps, and what each did

| # | Default | Effect here |
|---|---|---|
| 5 | Two extra labels, "Authority not recorded" and "Status not recorded" | 11 and 13 rows become named groups; each has its own sheet |
| 6 | Sanctioned amounts stay blank where there is no sanction record | 10,603 rows have no figure; shares say so ("0 of 640 rows") and are never zero |
| 7 | Only three things stop the run | Nothing stopped |
| 8 | Fact 9 (mismatch) is built | 155 facts (every name with 30+ rows and a parent) |
| 9 | Single names and the whole table only, `view1` only | 183 sheets |
| 10 | Shares on every measure that adds up, each with its base; rank among siblings; top 3 in make-up | 4,004 share facts; 10,065 make-up facts |
| 11 | The cleaned view and the plain-fact file stay local | Both in `local_only/`, ignored by git |
| 12 | The 13 sectors with no theme stay as "Theme not mapped" | 986 rows; one sheet; it is the parent of those 13 sectors |

**Choices I made where the brief left it open. Overrule any of them:**

1. **Size fact holds the money chain too.** The brief says size holds the main measures (activities, planned, spent). I added sanctioned (the middle link of the money chain), or the reference figure "Rs 28.84 cr sanctioned" for the whole table would have had nowhere to sit. The whole table also lists the totals of its other measures in its size fact, because it has no parent and so no share facts.
2. **Gaps get no share of the parent and no mismatch.** They are read by sign in the gap facts only, like averages.
3. **Make-up skips the name's own parents.** Drinking water split by theme is one group (Theme 4), so it is left out.
4. **Gap members are listed for every grouping:** the 3 that add most below and the 3 that add most above. This is a quarter of the file (5,915 facts).
5. **A period with no rows counts as 0** in the over-time facts, because real zeros are stated.
6. **The stage order is your draft and you have not checked it:** UNDER APPROVAL, Activity Approved, WORK ONGOING, WORK COMPLETED, WORK ABANDONED. "Status not recorded" comes last.
7. **The approval flags are set to blank where there is no sanction record** (see 1.3).

## Checks at the end

- `python -m DiscoverChat.gates`: 52/54 at the end, the same as at the start. The two reds are the known model-evidence pair (`judge-model-evidenced`, `classifier-model-evidenced`).
- `python -m pytest DiscoverChat/tests -q`: 341 passed at the end, the same as at the start.
- `python -m pytest Insights/tests -q`: 17 passed.
- Hashes of the 26 files under `Insights/metainsights/`: the same at the end as at the start.
- `git status` in the mirror: clean after the commits; nothing from `local_only/`, no `_d21` file tracked.

## Things that surprised me

1. **A theme name ends with a space:** "Theme 5 - Clean and Green Village ". Left as it is. Today's place sheets trim place names, but nothing trims other names. Worth a rule in `cleaning.yaml` later.
2. **The "rare" threshold matters a lot.** It was the only setting that needed tuning to get exactly the 11 (see 1.1). At full state scale it will need checking again.
3. **The old sheets and the new facts disagree on "nothing" in one place.** For Chikilli and Khallikote the old sheets say 0 sanctioned, and the new facts say no figure. A writer reading both would see two different answers. This needs a ruling before plain facts replace the sheets.
4. **Tags are loose.** 44% of facts carry a tag today. Most of the extra ones are the negative-number fault on gaps.
